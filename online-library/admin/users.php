<?php
/**
 * BookHaven - Admin: manage users (search, ban, promote, quick actions).
 */
require __DIR__ . '/../includes/bootstrap.php';
require_admin();

$PAGE_TITLE = 'Users — Admin · ' . setting('site_name', 'BookHaven');
$BH_ACTIVE = 'users';

// Quick actions.
if (is_post()) {
    verify_csrf();
    $action = post('action');
    $targetId = (int) post('user_id');
    $target = $targetId > 0 ? db_one('SELECT * FROM ' . table('users') . ' WHERE id = ?', [$targetId]) : null;

    if (!$target) {
        flash('warning', 'User not found.');
    } elseif ($action === 'toggle_ban') {
        if ((int) $target['id'] === (int) current_user()['id']) {
            flash('danger', 'You cannot suspend your own account.');
        } else {
            $newStatus = $target['status'] === 'active' ? 'banned' : 'active';
            db_exec('UPDATE ' . table('users') . ' SET status = ? WHERE id = ?', [$newStatus, $targetId]);
            log_activity($newStatus === 'banned' ? 'user_ban' : 'user_unban', 'user', $targetId, $target['email']);
            notify($targetId,
                $newStatus === 'banned' ? 'Account suspended' : 'Account reactivated',
                $newStatus === 'banned' ? 'Your account has been suspended. Contact support for details.'
                    : 'Your account is active again. Welcome back!');
            flash($newStatus === 'banned' ? 'warning' : 'success',
                $target['name'] . ($newStatus === 'banned' ? ' has been suspended.' : ' has been reactivated.'));
        }
    } elseif ($action === 'toggle_role') {
        if ((int) $target['id'] === (int) current_user()['id']) {
            flash('danger', 'You cannot change your own role.');
        } else {
            $newRole = $target['role'] === 'admin' ? 'user' : 'admin';
            db_exec('UPDATE ' . table('users') . ' SET role = ? WHERE id = ?', [$newRole, $targetId]);
            log_activity('user_role', 'user', $targetId, $target['email'] . ' -> ' . $newRole);
            flash('success', $target['name'] . ' is now ' . ($newRole === 'admin' ? 'an administrator' : 'a regular user') . '.');
        }
    } elseif ($action === 'set_password') {
        $newPass = post('new_password');
        if (strlen($newPass) < 8) {
            flash('danger', 'Password must be at least 8 characters.');
        } else {
            $hash = password_hash($newPass, PASSWORD_DEFAULT);
            db_exec('UPDATE ' . table('users') . ' SET password = ?, reset_token = NULL WHERE id = ?', [$hash, $targetId]);
            db_exec('DELETE FROM ' . table('login_attempts') . ' WHERE email = ?', [$target['email']]);
            log_activity('admin_password_reset', 'user', $targetId, 'Password reset for ' . $target['email']);
            flash('success', 'Password updated for ' . $target['name'] . ' (temp password shown in the form).');
        }
    }
    redirect('admin/users.php?' . http_build_query(array_filter([
        'q' => get('q'), 'status' => get('status'), 'page' => get('page'),
    ])));
}

// List with filters.
$q = get('q');
$statusFilter = get('status');
$page = max(1, (int) get('page', '1'));
$perPage = 15;

$where = '1=1';
$params = [];
if ($q !== '') {
    $where .= ' AND (u.name LIKE ? OR u.email LIKE ? OR u.phone LIKE ?)';
    $like = '%' . $q . '%';
    $params[] = $like;
    $params[] = $like;
    $params[] = $like;
}
if (in_array($statusFilter, ['active', 'banned'], true)) {
    $where .= ' AND u.status = ?';
    $params[] = $statusFilter;
}

$total = (int) db_scalar('SELECT COUNT(*) FROM ' . table('users') . ' u WHERE ' . $where, $params);
$pages = max(1, (int) ceil($total / $perPage));
$page = min($page, $pages);

$users = db_all(
    'SELECT u.*, p.name AS plan_name,
            (SELECT balance FROM ' . table('wallets') . ' w WHERE w.user_id = u.id) AS balance,
            (SELECT COUNT(*) FROM ' . table('book_requests') . ' r WHERE r.user_id = u.id) AS requests_count
     FROM ' . table('users') . ' u
     LEFT JOIN ' . table('plans') . ' p ON p.id = u.plan_id
     WHERE ' . $where . '
     ORDER BY u.id DESC
     LIMIT ' . $perPage . ' OFFSET ' . (($page - 1) * $perPage),
    $params
);

require __DIR__ . '/partials/chrome_top.php';
?>

<div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-4">
  <div>
    <h1 class="h3 bh-page-title mb-1">Users</h1>
    <p class="bh-muted mb-0"><?= number_format($total) ?> account<?= $total === 1 ? '' : 's' ?> · manage access, roles and security</p>
  </div>
</div>

<div class="bh-card bh-card-static p-3 mb-3">
  <form class="row g-2" method="get">
    <div class="col-sm-6 col-lg-5">
      <input class="form-control" name="q" value="<?= e($q) ?>" placeholder="Search name, email or phone…">
    </div>
    <div class="col-sm-4 col-lg-3">
      <select class="form-select" name="status">
        <option value="">All statuses</option>
        <option value="active" <?= $statusFilter === 'active' ? 'selected' : '' ?>>Active</option>
        <option value="banned" <?= $statusFilter === 'banned' ? 'selected' : '' ?>>Banned</option>
      </select>
    </div>
    <div class="col-sm-2 col-lg-2 d-grid">
      <button class="btn btn-primary"><i class="bi bi-funnel me-1"></i>Filter</button>
    </div>
  </form>
</div>

<div class="bh-card bh-card-static overflow-hidden">
  <div class="table-responsive">
    <table class="table table-hover align-middle mb-0 table-bh">
      <thead class="table-light">
        <tr>
          <th>User</th>
          <th class="d-none d-md-table-cell">Plan</th>
          <th class="d-none d-lg-table-cell">Wallet</th>
          <th>Role</th>
          <th>Status</th>
          <th class="d-none d-xl-table-cell">Joined</th>
          <th class="text-end">Actions</th>
        </tr>
      </thead>
      <tbody>
        <?php foreach ($users as $u): ?>
          <tr>
            <td>
              <div class="d-flex align-items-center gap-2">
                <span class="bh-avatar" style="width:34px;height:34px;font-size:.72rem"><?= e(initials($u['name'])) ?></span>
                <div class="text-truncate">
                  <a class="fw-semibold d-block text-truncate" href="<?= e(url('admin/user_view.php?id=' . (int) $u['id'])) ?>"><?= e($u['name']) ?></a>
                  <span class="small bh-muted"><?= e($u['email']) ?></span>
                </div>
              </div>
            </td>
            <td class="d-none d-md-table-cell small"><?= e($u['plan_name'] ?? '—') ?></td>
            <td class="d-none d-lg-table-cell small fw-semibold"><?= e(money($u['balance'] ?? 0)) ?></td>
            <td>
              <?php if ($u['role'] === 'admin'): ?>
                <span class="badge text-bg-dark">admin</span>
              <?php else: ?>
                <span class="badge text-bg-light border">user</span>
              <?php endif; ?>
            </td>
            <td><?= status_badge($u['status']) ?></td>
            <td class="d-none d-xl-table-cell small bh-muted"><?= e(dt($u['created_at'], false)) ?></td>
            <td class="text-end">
              <div class="btn-group btn-group-sm">
                <a class="btn btn-outline-primary" href="<?= e(url('admin/user_view.php?id=' . (int) $u['id'])) ?>" title="View">
                  <i class="bi bi-eye"></i></a>
                <?php if ((int) $u['id'] !== (int) current_user()['id']): ?>
                  <form method="post" class="d-inline" data-confirm="<?= $u['status'] === 'active' ? 'Suspend' : 'Reactivate' ?> <?= e($u['name']) ?>?">
                    <?= csrf_field() ?>
                    <input type="hidden" name="action" value="toggle_ban">
                    <input type="hidden" name="user_id" value="<?= (int) $u['id'] ?>">
                    <button class="btn btn-outline-<?= $u['status'] === 'active' ? 'danger' : 'success' ?>" title="<?= $u['status'] === 'active' ? 'Suspend' : 'Reactivate' ?>">
                      <i class="bi <?= $u['status'] === 'active' ? 'bi-slash-circle' : 'bi-check-circle' ?>"></i>
                    </button>
                  </form>
                  <form method="post" class="d-inline" data-confirm="Change role of <?= e($u['name']) ?>?">
                    <?= csrf_field() ?>
                    <input type="hidden" name="action" value="toggle_role">
                    <input type="hidden" name="user_id" value="<?= (int) $u['id'] ?>">
                    <button class="btn btn-outline-secondary" title="Make <?= $u['role'] === 'admin' ? 'regular user' : 'administrator' ?>">
                      <i class="bi <?= $u['role'] === 'admin' ? 'bi-person' : 'bi-shield-check' ?>"></i>
                    </button>
                  </form>
                <?php endif; ?>
              </div>
            </td>
          </tr>
        <?php endforeach; ?>
        <?php if (!$users): ?>
          <tr><td colspan="7" class="text-center py-4 bh-muted">No users match your filters.</td></tr>
        <?php endif; ?>
      </tbody>
    </table>
  </div>
</div>

<?php if ($pages > 1): ?>
  <div class="mt-3"><?= paginate_html($page, $pages, 'q=' . rawurlencode($q) . '&status=' . e($statusFilter) . '&page=%page%') ?></div>
<?php endif; ?>

<?php require __DIR__ . '/partials/chrome_bottom.php'; ?>
