<?php
/**
 * BookHaven - Admin: authenticate & approve local bank-transfer top-ups.
 */
require __DIR__ . '/../includes/bootstrap.php';
require_admin();

$PAGE_TITLE = 'Top-ups — Admin · ' . setting('site_name', 'BookHaven');
$BH_ACTIVE = 'topups';

if (is_post()) {
    verify_csrf();
    $action = post('action');
    $requestId = (int) post('request_id');
    $req = db_one(
        'SELECT t.*, u.name AS user_name, u.email AS user_email
         FROM ' . table('topup_requests') . ' t
         JOIN ' . table('users') . ' u ON u.id = t.user_id
         WHERE t.id = ? LIMIT 1',
        [$requestId]
    );

    if (!$req) {
        flash('warning', 'Top-up request not found.');
        redirect('admin/topups.php');
    }
    if ($req['status'] !== 'pending') {
        flash('info', 'This top-up was already processed.');
        redirect('admin/topups.php');
    }

    $adminId = (int) current_user()['id'];
    $note = post('admin_note');

    if ($action === 'approve') {
        // Atomic credit: lock wallet, credit, write ledger, mark request.
        $db = db();
        mysqli_query($db, 'START TRANSACTION');
        try {
            $wallet = db_one('SELECT balance FROM ' . table('wallets') . ' WHERE user_id = ? FOR UPDATE', [(int) $req['user_id']]);
            $balance = $wallet ? (float) $wallet['balance'] : 0.0;
            $newBalance = round($balance + (float) $req['amount'], 2);
            db_exec(
                'INSERT INTO ' . table('wallets') . ' (user_id, balance) VALUES (?,?)
                 ON DUPLICATE KEY UPDATE balance = VALUES(balance)',
                [(int) $req['user_id'], $newBalance]
            );
            db_insert(
                'INSERT INTO ' . table('transactions') . ' (user_id, type, amount, balance_after, status, reference, note, admin_id)
                 VALUES (?,?,?,?,\'completed\',?,?,?)',
                [
                    (int) $req['user_id'], 'topup', (float) $req['amount'], $newBalance,
                    $req['transfer_reference'], 'Bank transfer verified', $adminId,
                ]
            );
            db_exec(
                "UPDATE " . table('topup_requests') . "
                 SET status = 'approved', admin_note = ?, reviewed_by = ?, reviewed_at = NOW() WHERE id = ?",
                [$note !== '' ? mb_substr($note, 0, 250) : 'Verified', $adminId, $requestId]
            );
            mysqli_query($db, 'COMMIT');
        } catch (Throwable $ex) {
            mysqli_query($db, 'ROLLBACK');
            flash('danger', 'Approval failed — no changes were made.');
            redirect('admin/topups.php');
        }

        notify((int) $req['user_id'], 'Wallet credited ✅',
            money($req['amount']) . ' top-up approved (ref: ' . $req['transfer_reference'] . '). New balance: ' . money($newBalance) . '.',
            url('user/wallet.php'));
        log_activity('topup_approve', 'topup_request', $requestId,
            'Approved ' . money($req['amount']) . ' for ' . $req['user_email']);
        flash('success', money($req['amount']) . ' credited to ' . $req['user_name'] . '’s wallet.');
    }

    if ($action === 'reject') {
        if ($note === '') {
            flash('danger', 'A reason is required when rejecting a top-up.');
            redirect('admin/topups.php');
        }
        db_exec(
            "UPDATE " . table('topup_requests') . "
             SET status = 'rejected', admin_note = ?, reviewed_by = ?, reviewed_at = NOW() WHERE id = ?",
            [mb_substr($note, 0, 250), $adminId, $requestId]
        );
        notify((int) $req['user_id'], 'Top-up not verified',
            'Your ' . money($req['amount']) . ' top-up (ref: ' . $req['transfer_reference'] . ') could not be verified. Reason: ' . $note .
            ' — contact support if you believe this is wrong.', url('user/wallet.php'));
        log_activity('topup_reject', 'topup_request', $requestId,
            'Rejected ' . money($req['amount']) . ' for ' . $req['user_email']);
        flash('warning', 'Top-up rejected and the member notified.');
    }

    redirect('admin/topups.php' . (get('tab') === 'all' ? '?tab=all' : ''));
}

// Queue with tabs.
$tab = get('tab', 'pending');
if (!in_array($tab, ['pending', 'approved', 'rejected', 'all'], true)) {
    $tab = 'pending';
}
$page = max(1, (int) get('page', '1'));
$perPage = 12;
$where = $tab === 'all' ? '1=1' : 't.status = ?';
$params = $tab === 'all' ? [] : [$tab];
$total = (int) db_scalar('SELECT COUNT(*) FROM ' . table('topup_requests') . ' t WHERE ' . $where, $params);
$pages = max(1, (int) ceil($total / $perPage));
$page = min($page, $pages);
$topups = db_all(
    'SELECT t.*, u.name AS user_name, u.email AS user_email, u.id AS uid
     FROM ' . table('topup_requests') . ' t
     JOIN ' . table('users') . ' u ON u.id = t.user_id
     WHERE ' . $where . '
     ORDER BY (t.status = \'pending\') DESC, t.id DESC
     LIMIT ' . $perPage . ' OFFSET ' . (($page - 1) * $perPage),
    $params
);
$counts = [
    'pending' => (int) db_scalar("SELECT COUNT(*) FROM " . table('topup_requests') . " WHERE status = 'pending'"),
    'approved' => (int) db_scalar("SELECT COUNT(*) FROM " . table('topup_requests') . " WHERE status = 'approved'"),
    'rejected' => (int) db_scalar("SELECT COUNT(*) FROM " . table('topup_requests') . " WHERE status = 'rejected'"),
];
$sumApproved = (float) db_scalar("SELECT COALESCE(SUM(amount),0) FROM " . table('topup_requests') . " WHERE status = 'approved'");

require __DIR__ . '/partials/chrome_top.php';
?>

<div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-4">
  <div>
    <h1 class="h3 bh-page-title mb-1">Bank-transfer top-ups</h1>
    <p class="bh-muted mb-0">Authenticate each transfer against your bank statement, then credit the wallet</p>
  </div>
  <div class="bh-card bh-card-static px-3 py-2 small">
    Verified volume: <strong><?= e(money($sumApproved)) ?></strong>
  </div>
</div>

<ul class="nav nav-pills mb-3">
  <?php foreach (['pending' => 'Pending', 'approved' => 'Approved', 'rejected' => 'Rejected', 'all' => 'All'] as $key => $label): ?>
    <li class="nav-item">
      <a class="nav-link <?= $tab === $key ? 'active' : '' ?>" href="?tab=<?= $key ?>">
        <?= e($label) ?> <span class="badge text-bg-<?= $key === 'pending' ? 'warning' : 'light border' ?> ms-1"><?= $counts[$key] ?></span>
      </a>
    </li>
  <?php endforeach; ?>
</ul>

<?php if (!$topups): ?>
  <div class="bh-empty">
    <i class="bi bi-cash-coin"></i>
    <h2 class="h5 fw-bold mb-2">Nothing in this queue</h2>
    <p class="mb-0">Member top-up requests will show up here with full transfer details and proof.</p>
  </div>
<?php else: ?>
  <?php foreach ($topups as $t): ?>
    <div class="bh-card bh-card-static p-4 mb-3 <?= $t['status'] === 'pending' ? 'border-start border-warning border-4' : '' ?>"
         id="topup-<?= (int) $t['id'] ?>">
      <div class="row g-3 align-items-center">
        <div class="col-lg-5">
          <div class="d-flex align-items-center gap-3">
            <div class="fs-4 fw-bold text-success"><?= e(money($t['amount'])) ?></div>
            <div>
              <a class="fw-semibold d-block" href="<?= e(url('admin/user_view.php?id=' . (int) $t['uid'])) ?>"><?= e($t['user_name']) ?></a>
              <span class="small bh-muted"><?= e($t['user_email']) ?></span>
            </div>
          </div>
        </div>
        <div class="col-lg-4 small">
          <div><span class="bh-muted">From:</span> <strong><?= e($t['bank_name']) ?></strong>
            <?= $t['sender_account'] ? '· ' . e($t['sender_account']) : '' ?></div>
          <div><span class="bh-muted">Reference:</span> <strong><?= e($t['transfer_reference']) ?></strong></div>
          <div class="bh-muted">Submitted <?= e(time_ago($t['created_at'])) ?></div>
        </div>
        <div class="col-lg-3 text-lg-end">
          <div class="mb-2"><?= status_badge($t['status']) ?>
            <?php if ($t['proof_file']): ?>
              <a class="btn btn-sm btn-outline-secondary ms-1" href="<?= e(url('uploads/topups/' . $t['proof_file'])) ?>" target="_blank" rel="noopener">
                <i class="bi bi-paperclip me-1"></i>Proof
              </a>
            <?php endif; ?>
          </div>
          <?php if ($t['status'] === 'pending'): ?>
            <form method="post" class="mt-2">
              <?= csrf_field() ?>
              <input type="hidden" name="request_id" value="<?= (int) $t['id'] ?>">
              <div class="input-group input-group-sm mb-2">
                <input class="form-control" name="admin_note" placeholder="Note / reject reason" maxlength="250">
              </div>
              <div class="btn-group">
                <button class="btn btn-success btn-sm fw-semibold" name="action" value="approve"
                        data-confirm="Confirm you received <?= e(money($t['amount'])) ?> from <?= e($t['user_name']) ?> (ref <?= e($t['transfer_reference']) ?>)?">
                  <i class="bi bi-check2-circle me-1"></i>Verify &amp; credit
                </button>
                <button class="btn btn-outline-danger btn-sm" name="action" value="reject"
                        data-confirm="Reject this top-up and notify the member?">
                  Reject
                </button>
              </div>
            </form>
          <?php else: ?>
            <div class="small bh-muted">
              <?= e($t['admin_note'] ?: '—') ?><br>
              <?= $t['reviewed_at'] ? 'by #' . (int) $t['reviewed_by'] . ' · ' . e(dt($t['reviewed_at'])) : '' ?>
            </div>
          <?php endif; ?>
        </div>
      </div>
    </div>
  <?php endforeach; ?>

  <?php if ($pages > 1): ?>
    <div class="mt-3"><?= paginate_html($page, $pages, 'tab=' . e($tab) . '&page=%page%') ?></div>
  <?php endif; ?>
<?php endif; ?>

<div class="alert alert-light border small mt-3">
  <i class="bi bi-shield-check me-1 text-success"></i>
  <strong>How verification works:</strong> the member transfers to your bank account (shown in Settings), submits the
  reference and optional screenshot here. You confirm the credit on your bank app, then press
  <em>Verify &amp; credit</em> — the wallet is credited atomically with a ledger entry and the member is notified.
</div>

<?php require __DIR__ . '/partials/chrome_bottom.php'; ?>
