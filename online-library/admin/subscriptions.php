<?php
/**
 * BookHaven - Admin: subscription oversight & manual actions.
 */
require __DIR__ . '/../includes/bootstrap.php';
require_admin();

$PAGE_TITLE = 'Subscriptions — Admin · ' . setting('site_name', 'BookHaven');
$BH_ACTIVE = 'subscriptions';

if (is_post()) {
    verify_csrf();
    $action = post('action');
    $subId = (int) post('subscription_id');
    $sub = db_one(
        'SELECT s.*, u.name AS user_name, u.email AS user_email, p.name AS plan_name
         FROM ' . table('subscriptions') . ' s
         JOIN ' . table('users') . ' u ON u.id = s.user_id
         JOIN ' . table('plans') . ' p ON p.id = s.plan_id
         WHERE s.id = ? LIMIT 1',
        [$subId]
    );

    if (!$sub) {
        flash('warning', 'Subscription not found.');
        redirect('admin/subscriptions.php');
    }

    if ($action === 'cancel' && $sub['status'] === 'active') {
        db_exec("UPDATE " . table('subscriptions') . " SET status = 'cancelled' WHERE id = ?", [$subId]);
        downgrade_to_default_plan((int) $sub['user_id']);
        notify((int) $sub['user_id'], 'Subscription cancelled',
            'Your ' . $sub['plan_name'] . ' subscription was cancelled by an administrator. You have been moved to the default plan.',
            url('user/plans.php'));
        log_activity('subscription_cancel', 'subscription', $subId, $sub['user_email'] . ' / ' . $sub['plan_name']);
        flash('warning', 'Subscription cancelled and user moved to the default plan.');
    }

    if ($action === 'extend' && $sub['status'] === 'active') {
        $days = max(1, (int) post('days', '30'));
        if ($sub['expires_at']) {
            db_exec(
                'UPDATE ' . table('subscriptions') . ' SET expires_at = DATE_ADD(expires_at, INTERVAL ? DAY) WHERE id = ?',
                [$days, $subId]
            );
        } else {
            // Lifetime subs stay lifetime; nothing to extend.
            $days = 0;
        }
        if ($days > 0) {
            notify((int) $sub['user_id'], 'Subscription extended',
                'Your ' . $sub['plan_name'] . ' plan was extended by ' . $days . ' days. Enjoy!', url('user/plans.php'));
            log_activity('subscription_extend', 'subscription', $subId, '+' . $days . ' days for ' . $sub['user_email']);
            flash('success', 'Extended by ' . $days . ' days.');
        } else {
            flash('info', 'This is a lifetime subscription — nothing to extend.');
        }
    }

    redirect('admin/subscriptions.php');
}

$statusFilter = get('status');
$page = max(1, (int) get('page', '1'));
$perPage = 15;
$where = '1=1';
$params = [];
if (in_array($statusFilter, ['active', 'expired', 'cancelled'], true)) {
    $where = 's.status = ?';
    $params[] = $statusFilter;
}
$total = (int) db_scalar('SELECT COUNT(*) FROM ' . table('subscriptions') . ' s WHERE ' . $where, $params);
$pages = max(1, (int) ceil($total / $perPage));
$page = min($page, $pages);
$subs = db_all(
    'SELECT s.*, u.name AS user_name, u.email AS user_email, p.name AS plan_name, p.price
     FROM ' . table('subscriptions') . ' s
     JOIN ' . table('users') . ' u ON u.id = s.user_id
     JOIN ' . table('plans') . ' p ON p.id = s.plan_id
     WHERE ' . $where . '
     ORDER BY (s.status = \'active\') DESC, s.id DESC
     LIMIT ' . $perPage . ' OFFSET ' . (($page - 1) * $perPage),
    $params
);

$stats = [
    'active' => (int) db_scalar("SELECT COUNT(*) FROM " . table('subscriptions') . " WHERE status='active' AND (expires_at IS NULL OR expires_at > NOW())"),
    'expiring' => (int) db_scalar("SELECT COUNT(*) FROM " . table('subscriptions') . " WHERE status='active' AND expires_at BETWEEN NOW() AND DATE_ADD(NOW(), INTERVAL 7 DAY)"),
    'mrr' => (float) db_scalar(
        "SELECT COALESCE(SUM(p.price),0) FROM " . table('subscriptions') . " s
         JOIN " . table('plans') . " p ON p.id = s.plan_id
         WHERE s.status='active' AND (s.expires_at IS NULL OR s.expires_at > NOW()) AND s.starts_at >= DATE_SUB(NOW(), INTERVAL 90 DAY)"
    ),
];

require __DIR__ . '/partials/chrome_top.php';
?>

<div class="mb-4">
  <h1 class="h3 bh-page-title mb-1">Subscriptions</h1>
  <p class="bh-muted mb-0">Every plan purchase across the platform</p>
</div>

<div class="row g-3 mb-4">
  <div class="col-md-4"><div class="bh-card bh-card-static p-3 text-center">
    <div class="fs-4 fw-bold text-primary"><?= number_format($stats['active']) ?></div>
    <div class="small bh-muted">Active now</div></div></div>
  <div class="col-md-4"><div class="bh-card bh-card-static p-3 text-center">
    <div class="fs-4 fw-bold text-warning"><?= number_format($stats['expiring']) ?></div>
    <div class="small bh-muted">Expiring in 7 days</div></div></div>
  <div class="col-md-4"><div class="bh-card bh-card-static p-3 text-center">
    <div class="fs-4 fw-bold text-success"><?= e(money($stats['mrr'])) ?></div>
    <div class="small bh-muted">Paid in last 90 days</div></div></div>
</div>

<ul class="nav nav-pills mb-3">
  <?php foreach (['' => 'All', 'active' => 'Active', 'expired' => 'Expired', 'cancelled' => 'Cancelled'] as $key => $label): ?>
    <li class="nav-item">
      <a class="nav-link <?= ($statusFilter ?? '') === $key ? 'active' : '' ?>" href="?status=<?= e($key) ?>"><?= e($label) ?></a>
    </li>
  <?php endforeach; ?>
</ul>

<div class="bh-card bh-card-static overflow-hidden">
  <div class="table-responsive">
    <table class="table table-hover align-middle mb-0 table-bh">
      <thead class="table-light">
        <tr>
          <th>User</th><th>Plan</th><th class="d-none d-md-table-cell">Period</th><th>Paid</th><th>Status</th><th class="text-end">Actions</th>
        </tr>
      </thead>
      <tbody>
        <?php foreach ($subs as $s): ?>
          <tr>
            <td>
              <a class="fw-semibold" href="<?= e(url('admin/user_view.php?id=' . (int) $s['user_id'])) ?>"><?= e($s['user_name']) ?></a>
              <div class="small bh-muted"><?= e($s['user_email']) ?></div>
            </td>
            <td class="small fw-semibold"><?= e($s['plan_name']) ?></td>
            <td class="d-none d-md-table-cell small">
              <?= e(dt($s['starts_at'], false)) ?> →
              <?= $s['expires_at'] ? e(dt($s['expires_at'], false)) : '∞' ?>
              <?php if ($s['status'] === 'active' && $s['expires_at']): ?>
                <div class="bh-muted"><?= e(time_ago($s['expires_at']) === 'just now' ? 'now' : 'expires in ' . max(0, (int) ceil((strtotime($s['expires_at']) - time()) / 86400)) . 'd') ?></div>
              <?php endif; ?>
            </td>
            <td class="small"><?= e(money($s['amount_paid'])) ?></td>
            <td><?= status_badge($s['status']) ?></td>
            <td class="text-end">
              <?php if ($s['status'] === 'active'): ?>
                <div class="btn-group btn-group-sm">
                  <form method="post" class="d-inline">
                    <?= csrf_field() ?>
                    <input type="hidden" name="action" value="extend">
                    <input type="hidden" name="subscription_id" value="<?= (int) $s['id'] ?>">
                    <input type="hidden" name="days" value="30">
                    <button class="btn btn-outline-success" title="Extend 30 days"><i class="bi bi-plus-clock"></i>30d</button>
                  </form>
                  <form method="post" class="d-inline" data-confirm="Cancel <?= e($s['user_name']) ?>'s subscription? They return to the default plan.">
                    <?= csrf_field() ?>
                    <input type="hidden" name="action" value="cancel">
                    <input type="hidden" name="subscription_id" value="<?= (int) $s['id'] ?>">
                    <button class="btn btn-outline-danger" title="Cancel"><i class="bi bi-x-lg"></i></button>
                  </form>
                </div>
              <?php else: ?>
                <span class="small bh-muted">—</span>
              <?php endif; ?>
            </td>
          </tr>
        <?php endforeach; ?>
        <?php if (!$subs): ?>
          <tr><td colspan="6" class="text-center py-4 bh-muted">No subscriptions found.</td></tr>
        <?php endif; ?>
      </tbody>
    </table>
  </div>
</div>

<?php if ($pages > 1): ?>
  <div class="mt-3"><?= paginate_html($page, $pages, 'status=' . e($statusFilter ?? '') . '&page=%page%') ?></div>
<?php endif; ?>

<?php require __DIR__ . '/partials/chrome_bottom.php'; ?>
