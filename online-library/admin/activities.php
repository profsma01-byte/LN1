<?php
/**
 * BookHaven - Admin: full activity log (every action, filterable).
 */
require __DIR__ . '/../includes/bootstrap.php';
require_admin();

$PAGE_TITLE = 'Activity log — Admin · ' . setting('site_name', 'BookHaven');
$BH_ACTIVE = 'activities';

$actionFilter = get('action');
$userFilter = get('user');
$dateFrom = get('from');
$dateTo = get('to');
$page = max(1, (int) get('page', '1'));
$perPage = 25;

$where = '1=1';
$params = [];
if ($actionFilter !== '') {
    $where .= ' AND a.action = ?';
    $params[] = $actionFilter;
}
if ($userFilter !== '') {
    $where .= ' AND (a.actor_name LIKE ? OR a.user_id = ?)';
    $params[] = '%' . $userFilter . '%';
    $params[] = (int) $userFilter;
}
if ($dateFrom !== '' && preg_match('/^\d{4}-\d{2}-\d{2}$/', $dateFrom)) {
    $where .= ' AND a.created_at >= ?';
    $params[] = $dateFrom . ' 00:00:00';
}
if ($dateTo !== '' && preg_match('/^\d{4}-\d{2}-\d{2}$/', $dateTo)) {
    $where .= ' AND a.created_at <= ?';
    $params[] = $dateTo . ' 23:59:59';
}

$total = (int) db_scalar('SELECT COUNT(*) FROM ' . table('activity_logs') . ' a WHERE ' . $where, $params);
$pages = max(1, (int) ceil($total / $perPage));
$page = min($page, $pages);
$logs = db_all(
    'SELECT a.*, u.email AS user_email, u.status AS user_status
     FROM ' . table('activity_logs') . ' a
     LEFT JOIN ' . table('users') . ' u ON u.id = a.user_id
     WHERE ' . $where . '
     ORDER BY a.id DESC
     LIMIT ' . $perPage . ' OFFSET ' . (($page - 1) * $perPage),
    $params
);
$actionList = array_column(
    db_all('SELECT DISTINCT action FROM ' . table('activity_logs') . ' ORDER BY action'),
    'action'
);

require __DIR__ . '/partials/chrome_top.php';
?>

<div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-4">
  <div>
    <h1 class="h3 bh-page-title mb-1">Activity log</h1>
    <p class="bh-muted mb-0"><?= number_format($total) ?> event<?= $total === 1 ? '' : 's' ?> · sign-ins, searches, requests, money moves and admin actions</p>
  </div>
</div>

<div class="bh-card bh-card-static p-3 mb-3">
  <form class="row g-2" method="get">
    <div class="col-sm-3">
      <select class="form-select" name="action">
        <option value="">All actions</option>
        <?php foreach ($actionList as $a): ?>
          <option value="<?= e($a) ?>" <?= $actionFilter === $a ? 'selected' : '' ?>><?= e(str_replace('_', ' ', $a)) ?></option>
        <?php endforeach; ?>
      </select>
    </div>
    <div class="col-sm-3">
      <input class="form-control" name="user" value="<?= e($userFilter) ?>" placeholder="User name or #id">
    </div>
    <div class="col-sm-2">
      <input class="form-control" type="date" name="from" value="<?= e($dateFrom) ?>" title="From date">
    </div>
    <div class="col-sm-2">
      <input class="form-control" type="date" name="to" value="<?= e($dateTo) ?>" title="To date">
    </div>
    <div class="col-sm-2 d-grid">
      <button class="btn btn-primary"><i class="bi bi-funnel me-1"></i>Apply</button>
    </div>
  </form>
</div>

<div class="bh-card bh-card-static overflow-hidden">
  <div class="table-responsive">
    <table class="table table-hover align-middle mb-0 table-bh">
      <thead class="table-light">
        <tr>
          <th>When</th><th>Actor</th><th>Action</th><th class="d-none d-lg-table-cell">Details</th><th class="d-none d-xl-table-cell">IP</th>
        </tr>
      </thead>
      <tbody>
        <?php foreach ($logs as $l): ?>
          <tr>
            <td class="small text-nowrap"><?= e(dt($l['created_at'])) ?></td>
            <td>
              <?php if ($l['user_id']): ?>
                <a class="fw-semibold small" href="<?= e(url('admin/user_view.php?id=' . (int) $l['user_id'])) ?>"><?= e($l['actor_name']) ?></a>
              <?php else: ?>
                <span class="small"><?= e($l['actor_name'] ?? 'guest') ?></span>
              <?php endif; ?>
              <?php if ($l['role']): ?><span class="badge text-bg-dark ms-1" style="font-size:.6rem"><?= e($l['role']) ?></span><?php endif; ?>
            </td>
            <td><span class="badge text-bg-<?= e([
                'login' => 'success', 'register' => 'info', 'logout' => 'secondary',
                'topup_approve' => 'success', 'topup_reject' => 'danger', 'topup_request' => 'warning',
                'book_request' => 'info', 'request_approve' => 'success', 'request_reject' => 'danger',
                'user_ban' => 'danger', 'subscribe' => 'primary', 'install' => 'dark',
            ][$l['action']] ?? 'light') ?>"><?= e(str_replace('_', ' ', $l['action'])) ?></span></td>
            <td class="d-none d-lg-table-cell small bh-muted"><?= e(str_limit((string) $l['details'], 90)) ?></td>
            <td class="d-none d-xl-table-cell small bh-muted"><?= e($l['ip'] ?? '') ?></td>
          </tr>
        <?php endforeach; ?>
        <?php if (!$logs): ?>
          <tr><td colspan="5" class="text-center py-4 bh-muted">No events match your filters.</td></tr>
        <?php endif; ?>
      </tbody>
    </table>
  </div>
</div>

<?php if ($pages > 1): ?>
  <div class="mt-3">
    <?= paginate_html($page, $pages, 'action=' . e($actionFilter) . '&user=' . rawurlencode($userFilter) . '&from=' . e($dateFrom) . '&to=' . e($dateTo) . '&page=%page%') ?>
  </div>
<?php endif; ?>

<?php require __DIR__ . '/partials/chrome_bottom.php'; ?>
