<?php
/**
 * BookHaven - Admin: single user detail (wallet credit/debit, password, stats).
 */
require __DIR__ . '/../includes/bootstrap.php';
require_admin();

$targetId = (int) get('id', '0');
$u = $targetId > 0 ? db_one('SELECT * FROM ' . table('users') . ' WHERE id = ?', [$targetId]) : null;
if (!$u) {
    flash('warning', 'User not found.');
    redirect('admin/users.php');
}

$PAGE_TITLE = $u['name'] . ' — Admin · ' . setting('site_name', 'BookHaven');
$BH_ACTIVE = 'users';
$tid = (int) $u['id'];

// Wallet adjustment (credit / debit with note).
if (is_post() && post('action') === 'adjust_wallet') {
    verify_csrf();
    $amount = (float) str_replace([',', ' '], '', post('amount'));
    $dir = post('direction') === 'debit' ? 'debit' : 'credit';
    $note = post('note');
    if (abs($amount) < 0.01) {
        flash('danger', 'Enter an amount greater than zero.');
    } elseif ($note === '') {
        flash('danger', 'A note is required for wallet adjustments (audit trail).');
    } elseif ($dir === 'debit' && $amount > (float) db_scalar('SELECT balance FROM ' . table('wallets') . ' WHERE user_id = ?', [$tid])) {
        flash('danger', 'Cannot debit more than the current balance.');
    } else {
        $wallet = db_one('SELECT balance FROM ' . table('wallets') . ' WHERE user_id = ?', [$tid]);
        $balance = $wallet ? (float) $wallet['balance'] : 0.0;
        $signed = $dir === 'credit' ? abs($amount) : -abs($amount);
        $newBalance = round($balance + $signed, 2);
        db_exec(
            'INSERT INTO ' . table('wallets') . ' (user_id, balance) VALUES (?,?)
             ON DUPLICATE KEY UPDATE balance = VALUES(balance)',
            [$tid, $newBalance]
        );
        $adminId = (int) current_user()['id'];
        $type = $dir === 'credit' ? 'credit' : 'debit';
        db_insert(
            'INSERT INTO ' . table('transactions') . ' (user_id, type, amount, balance_after, status, note, admin_id)
             VALUES (?,?,?,?,\'completed\',?,?)',
            [$tid, $type, $signed, $newBalance, 'Admin adjustment: ' . $note, $adminId]
        );
        notify($tid, 'Wallet ' . $dir . 'ed',
            ($dir === 'credit' ? '+' : '−') . money(abs($signed)) . ' — ' . $note, url('user/wallet.php'));
        log_activity('admin_wallet_' . $dir, 'user', $tid, money($signed) . ' — ' . $note);
        flash('success', 'Wallet updated. New balance: ' . money($newBalance));
    }
    redirect('admin/user_view.php?id=' . $tid);
}

// Suspend / reactivate.
if (is_post() && post('action') === 'toggle_ban') {
    verify_csrf();
    if ($tid === (int) current_user()['id']) {
        flash('danger', 'You cannot suspend your own account.');
    } else {
        $newStatus = $u['status'] === 'active' ? 'banned' : 'active';
        db_exec('UPDATE ' . table('users') . ' SET status = ? WHERE id = ?', [$newStatus, $tid]);
        log_activity($newStatus === 'banned' ? 'user_ban' : 'user_unban', 'user', $tid, $u['email']);
        notify($tid,
            $newStatus === 'banned' ? 'Account suspended' : 'Account reactivated',
            $newStatus === 'banned' ? 'Your account has been suspended. Contact support for details.'
                : 'Your account is active again. Welcome back!');
        flash($newStatus === 'banned' ? 'warning' : 'success',
            $u['name'] . ($newStatus === 'banned' ? ' has been suspended.' : ' has been reactivated.'));
    }
    redirect('admin/user_view.php?id=' . $tid);
}

// Reset password.
if (is_post() && post('action') === 'reset_password') {
    verify_csrf();
    $newPass = post('new_password');
    if (strlen($newPass) < 8) {
        flash('danger', 'Password must be at least 8 characters.');
    } else {
        $hash = password_hash($newPass, PASSWORD_DEFAULT);
        db_exec('UPDATE ' . table('users') . ' SET password = ?, reset_token = NULL WHERE id = ?', [$hash, $tid]);
        db_exec('DELETE FROM ' . table('login_attempts') . ' WHERE email = ?', [$u['email']]);
        log_activity('admin_password_reset', 'user', $tid, 'Password reset for ' . $u['email']);
        flash('success', 'Password reset for ' . $u['name'] . '. Share it securely: ' . $newPass);
    }
    redirect('admin/user_view.php?id=' . $tid);
}

/* ------------------------------------------------------------ aggregates - */
$balance = (float) db_scalar('SELECT balance FROM ' . table('wallets') . ' WHERE user_id = ?', [$tid]);
$sub = active_subscription($tid);
$stats = [
    'searches' => (int) db_scalar('SELECT COUNT(*) FROM ' . table('search_history') . ' WHERE user_id = ?', [$tid]),
    'borrows'  => (int) db_scalar('SELECT COUNT(*) FROM ' . table('borrows') . ' WHERE user_id = ?', [$tid]),
    'requests' => (int) db_scalar('SELECT COUNT(*) FROM ' . table('book_requests') . ' WHERE user_id = ?', [$tid]),
    'topups'   => (float) db_scalar("SELECT COALESCE(SUM(amount),0) FROM " . table('topup_requests') . " WHERE user_id = ? AND status = 'approved'", [$tid]),
];
$transactions = db_all(
    'SELECT * FROM ' . table('transactions') . ' WHERE user_id = ? ORDER BY id DESC LIMIT 8',
    [$tid]
);
$topups = db_all(
    'SELECT * FROM ' . table('topup_requests') . ' WHERE user_id = ? ORDER BY id DESC LIMIT 5',
    [$tid]
);
$requests = db_all(
    'SELECT r.*, b.title AS book_title FROM ' . table('book_requests') . ' r
     LEFT JOIN ' . table('books') . ' b ON b.id = r.book_id
     WHERE r.user_id = ? ORDER BY r.id DESC LIMIT 5',
    [$tid]
);
$activities = db_all(
    'SELECT * FROM ' . table('activity_logs') . ' WHERE user_id = ? ORDER BY id DESC LIMIT 10',
    [$tid]
);
$subscriptions = db_all(
    'SELECT s.*, p.name AS plan_name FROM ' . table('subscriptions') . ' s
     JOIN ' . table('plans') . ' p ON p.id = s.plan_id
     WHERE s.user_id = ? ORDER BY s.id DESC LIMIT 6',
    [$tid]
);

require __DIR__ . '/partials/chrome_top.php';
?>

<nav aria-label="breadcrumb" class="mb-3">
  <ol class="breadcrumb small mb-0">
    <li class="breadcrumb-item"><a href="<?= e(url('admin/users.php')) ?>">Users</a></li>
    <li class="breadcrumb-item active"><?= e($u['name']) ?></li>
  </ol>
</nav>

<div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-4">
  <div class="d-flex align-items-center gap-3">
    <span class="bh-avatar" style="width:56px;height:56px;font-size:1.1rem"><?= e(initials($u['name'])) ?></span>
    <div>
      <h1 class="h3 bh-page-title mb-0"><?= e($u['name']) ?></h1>
      <div class="small bh-muted">
        <?= e($u['email']) ?> · <?= status_badge($u['status']) ?>
        <?php if ($u['role'] === 'admin'): ?><span class="badge text-bg-dark">admin</span><?php endif; ?>
        · joined <?= e(dt($u['created_at'], false)) ?>
      </div>
    </div>
  </div>
  <div class="d-flex gap-2">
    <?php if ((int) $u['id'] !== (int) current_user()['id']): ?>
      <form method="post" data-confirm="Suspend <?= e($u['name']) ?>?">
        <?= csrf_field() ?>
        <input type="hidden" name="action" value="toggle_ban">
        <input type="hidden" name="user_id" value="<?= $tid ?>">
        <button class="btn btn-sm btn-outline-danger"><?= $u['status'] === 'active' ? 'Suspend' : 'Reactivate' ?></button>
      </form>
    <?php endif; ?>
    <a class="btn btn-sm btn-outline-secondary" href="<?= e(url('user/search.php')) ?>" target="_blank">Impersonate view</a>
  </div>
</div>

<div class="row g-3 mb-4">
  <div class="col-6 col-lg-3"><div class="bh-card bh-card-static p-3 text-center">
    <div class="fs-5 fw-bold text-primary"><?= e(money($balance)) ?></div><div class="small bh-muted">Wallet balance</div></div></div>
  <div class="col-6 col-lg-3"><div class="bh-card bh-card-static p-3 text-center">
    <div class="fs-5 fw-bold"><?= e($u['plan_name'] ?? 'Free') ?></div><div class="small bh-muted">Current plan</div></div></div>
  <div class="col-6 col-lg-3"><div class="bh-card bh-card-static p-3 text-center">
    <div class="fs-5 fw-bold"><?= number_format($stats['searches']) ?></div><div class="small bh-muted">Total searches</div></div></div>
  <div class="col-6 col-lg-3"><div class="bh-card bh-card-static p-3 text-center">
    <div class="fs-5 fw-bold"><?= number_format($stats['borrows']) ?></div><div class="small bh-muted">Books borrowed</div></div></div>
</div>

<div class="row g-3">
  <div class="col-lg-7">
    <!-- Wallet adjust -->
    <div class="bh-card bh-card-static p-4 mb-3">
      <h2 class="h6 fw-bold mb-3"><i class="bi bi-wallet2 me-1"></i>Adjust wallet</h2>
      <form method="post" class="row g-2">
        <?= csrf_field() ?>
        <input type="hidden" name="action" value="adjust_wallet">
        <div class="col-4">
          <select class="form-select" name="direction">
            <option value="credit">Credit (+)</option>
            <option value="debit">Debit (−)</option>
          </select>
        </div>
        <div class="col-4">
          <input class="form-control" name="amount" inputmode="decimal" placeholder="Amount" required>
        </div>
        <div class="col-4">
          <input class="form-control" name="note" placeholder="Reason (required)" required maxlength="200">
        </div>
        <div class="col-12">
          <button class="btn btn-primary btn-sm"><i class="bi bi-check2 me-1"></i>Apply adjustment</button>
          <span class="small bh-muted ms-2">Logged to the audit trail &amp; notified to the user</span>
        </div>
      </form>
    </div>

    <!-- Transactions -->
    <div class="bh-card bh-card-static p-4 mb-3">
      <h2 class="h6 fw-bold mb-3">Recent transactions</h2>
      <?php if ($transactions): ?>
        <?php foreach ($transactions as $tx): ?>
          <div class="d-flex justify-content-between border-bottom py-2 small">
            <div><span class="badge text-bg-<?= $tx['amount'] < 0 ? 'danger' : 'success' ?>"><?= e($tx['type']) ?></span>
              <?= e(str_limit((string) $tx['note'], 60)) ?></div>
            <div class="text-end">
              <strong><?= ($tx['amount'] < 0 ? '−' : '+') . e(money(abs((float) $tx['amount']))) ?></strong>
              <div class="bh-muted" style="font-size:.72rem"><?= e(dt($tx['created_at'])) ?></div>
            </div>
          </div>
        <?php endforeach; ?>
      <?php else: ?>
        <div class="small bh-muted">No transactions.</div>
      <?php endif; ?>
    </div>

    <!-- Subscriptions -->
    <div class="bh-card bh-card-static p-4">
      <h2 class="h6 fw-bold mb-3">Subscription history</h2>
      <?php if ($subscriptions): ?>
        <div class="table-responsive">
          <table class="table table-sm table-bh mb-0">
            <thead><tr><th>Plan</th><th>Period</th><th>Paid</th><th>Status</th></tr></thead>
            <tbody>
              <?php foreach ($subscriptions as $s): ?>
                <tr>
                  <td><?= e($s['plan_name']) ?></td>
                  <td class="small"><?= e(dt($s['starts_at'], false)) ?> → <?= $s['expires_at'] ? e(dt($s['expires_at'], false)) : '∞' ?></td>
                  <td class="small"><?= e(money($s['amount_paid'])) ?></td>
                  <td><?= status_badge($s['status']) ?></td>
                </tr>
              <?php endforeach; ?>
            </tbody>
          </table>
        </div>
        <?php if ($sub): ?>
          <div class="small bh-muted mt-2">Active now: <strong><?= e($sub['plan_name']) ?></strong>
            <?= $sub['expires_at'] ? 'until ' . e(dt($sub['expires_at'])) : '(lifetime)' ?></div>
        <?php endif; ?>
      <?php else: ?>
        <div class="small bh-muted">No subscriptions.</div>
      <?php endif; ?>
    </div>
  </div>

  <div class="col-lg-5">
    <!-- Password reset -->
    <div class="bh-card bh-card-static p-4 mb-3">
      <h2 class="h6 fw-bold mb-3"><i class="bi bi-key me-1"></i>Reset password</h2>
      <form method="post" class="d-flex gap-2">
        <?= csrf_field() ?>
        <input type="hidden" name="action" value="reset_password">
        <input class="form-control form-control-sm" name="new_password" minlength="8" placeholder="New password (min 8)" required>
        <button class="btn btn-outline-primary btn-sm text-nowrap">Reset</button>
      </form>
    </div>

    <!-- Stats -->
    <div class="bh-card bh-card-static p-4 mb-3">
      <h2 class="h6 fw-bold mb-3">Engagement</h2>
      <div class="row g-2 text-center small">
        <div class="col-4"><div class="fw-bold fs-5"><?= e(money($stats['topups'])) ?></div>topped up</div>
        <div class="col-4"><div class="fw-bold fs-5"><?= (int) $stats['requests'] ?></div>requests</div>
        <div class="col-4"><div class="fw-bold fs-5"><?= count($topups) ?></div>recent top-ups</div>
      </div>
      <?php if ($topups): ?>
        <hr class="my-3">
        <?php foreach ($topups as $t): ?>
          <div class="d-flex justify-content-between small border-bottom py-1">
            <span><?= e(money($t['amount'])) ?> · <?= e($t['transfer_reference']) ?></span>
            <?= status_badge($t['status']) ?>
          </div>
        <?php endforeach; ?>
      <?php endif; ?>
    </div>

    <!-- Requests -->
    <div class="bh-card bh-card-static p-4 mb-3">
      <h2 class="h6 fw-bold mb-3">Book requests</h2>
      <?php if ($requests): ?>
        <?php foreach ($requests as $r): ?>
          <div class="d-flex justify-content-between small border-bottom py-2 gap-2">
            <div class="text-truncate"><?= e($r['book_title'] ?? $r['title_guess'] ?? $r['query_text']) ?></div>
            <?= status_badge($r['status']) ?>
          </div>
        <?php endforeach; ?>
      <?php else: ?>
        <div class="small bh-muted">None yet.</div>
      <?php endif; ?>
    </div>

    <!-- Activity -->
    <div class="bh-card bh-card-static p-4">
      <h2 class="h6 fw-bold mb-3">Recent activity</h2>
      <?php if ($activities): ?>
        <?php foreach ($activities as $a): ?>
          <div class="d-flex justify-content-between small border-bottom py-1 gap-2">
            <span class="text-truncate"><?= e(str_replace('_', ' ', $a['action'])) ?><?php if ($a['details']): ?> — <?= e(str_limit($a['details'], 50)) ?><?php endif; ?></span>
            <span class="bh-muted text-nowrap" style="font-size:.72rem"><?= e(time_ago($a['created_at'])) ?></span>
          </div>
        <?php endforeach; ?>
      <?php else: ?>
        <div class="small bh-muted">No activity.</div>
      <?php endif; ?>
    </div>
  </div>
</div>

<?php require __DIR__ . '/partials/chrome_bottom.php'; ?>
