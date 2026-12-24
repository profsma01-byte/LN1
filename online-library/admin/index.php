<?php
/**
 * BookHaven - Admin dashboard: KPIs, charts, pending work, activity feed.
 */
require __DIR__ . '/../includes/bootstrap.php';
require_admin();

$PAGE_TITLE = 'Admin dashboard — ' . setting('site_name', 'BookHaven');
$BH_ACTIVE = 'dashboard';

/* ------------------------------------------------------------------ KPIs -- */
$kpi = [
    'users'        => (int) db_scalar('SELECT COUNT(*) FROM ' . table('users')),
    'users_month'  => (int) db_scalar('SELECT COUNT(*) FROM ' . table('users') . ' WHERE created_at >= DATE_FORMAT(NOW(), "%Y-%m-01")'),
    'books'        => (int) db_scalar("SELECT COUNT(*) FROM " . table('books') . " WHERE status = 'available'"),
    'books_req'    => (int) db_scalar("SELECT COUNT(*) FROM " . table('books') . " WHERE status = 'requested'"),
    'searches_today' => (int) db_scalar('SELECT COUNT(*) FROM ' . table('search_history') . ' WHERE created_at >= CURDATE()'),
    'topups_pending' => (int) db_scalar("SELECT COUNT(*) FROM " . table('topup_requests') . " WHERE status = 'pending'"),
    'reqs_pending' => (int) db_scalar("SELECT COUNT(*) FROM " . table('book_requests') . " WHERE status = 'pending'"),
    'revenue_month' => (float) db_scalar(
        "SELECT COALESCE(SUM(amount),0) FROM " . table('topup_requests') .
        " WHERE status = 'approved' AND reviewed_at >= DATE_FORMAT(NOW(), '%Y-%m-01')"
    ) + (float) db_scalar(
        "SELECT COALESCE(SUM(amount_paid),0) FROM " . table('subscriptions') .
        " WHERE amount_paid > 0 AND created_at >= DATE_FORMAT(NOW(), '%Y-%m-01')"
    ),
    'wallet_total' => (float) db_scalar('SELECT COALESCE(SUM(balance),0) FROM ' . table('wallets')),
    'active_subs'  => (int) db_scalar(
        "SELECT COUNT(*) FROM " . table('subscriptions') .
        " WHERE status = 'active' AND (expires_at IS NULL OR expires_at > NOW())"
    ),
];

/* ---------------------------------------------------------------- charts -- */
/** @return array<int, array{label: string, value: int}> */
function admin_daily_series(string $table, string $column, int $days = 14): array
{
    $rows = db_all(
        "SELECT DATE_FORMAT($column, '%Y-%m-%d') AS d, COUNT(*) AS c
         FROM $table
         WHERE $column >= DATE_SUB(CURDATE(), INTERVAL " . ($days - 1) . " DAY)
         GROUP BY d ORDER BY d"
    );
    $map = [];
    foreach ($rows as $r) {
        $map[$r['d']] = (int) $r['c'];
    }
    $out = [];
    for ($i = $days - 1; $i >= 0; $i--) {
        $day = date('Y-m-d', strtotime("-$i days"));
        $out[] = ['label' => date('d', strtotime($day)), 'value' => $map[$day] ?? 0];
    }
    return $out;
}

function admin_bars(array $series): string
{
    $max = 1;
    foreach ($series as $s) {
        $max = max($max, $s['value']);
    }
    $html = '<div class="bh-bars">';
    foreach ($series as $s) {
        $h = max(4, (int) round($s['value'] / $max * 100));
        $html .= '<div class="bar" style="height:' . $h . '%" data-tip="' . e($s['value'] . ' on ' . $s['label']) . '"></div>';
    }
    $html .= '</div><div class="bh-bars-x">';
    foreach ($series as $i => $s) {
        $html .= '<span>' . ($i % 2 === 0 ? e($s['label']) : '') . '</span>';
    }
    $html .= '</div>';
    return $html;
}

$seriesUsers = admin_daily_series(table('users'), 'created_at');
$seriesSearches = admin_daily_series(table('search_history'), 'created_at');

/* ------------------------------------------------------------- widgets --- */
$activity = db_all(
    'SELECT * FROM ' . table('activity_logs') . ' ORDER BY id DESC LIMIT 12'
);
$pendingTopups = db_all(
    'SELECT t.*, u.name AS user_name, u.email
     FROM ' . table('topup_requests') . ' t
     JOIN ' . table('users') . ' u ON u.id = t.user_id
     WHERE t.status = \'pending\' ORDER BY t.id ASC LIMIT 5'
);
$topBooks = db_all(
    "SELECT title, genre, search_count, borrow_count FROM " . table('books') . "
     WHERE status = 'available' ORDER BY borrow_count DESC, search_count DESC LIMIT 6"
);
$recentUsers = db_all(
    'SELECT id, name, email, created_at, status FROM ' . table('users') . ' ORDER BY id DESC LIMIT 6'
);

require __DIR__ . '/partials/chrome_top.php';
?>

<div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-4">
  <div>
    <h1 class="h3 bh-page-title mb-1">Dashboard</h1>
    <p class="bh-muted mb-0">Full oversight of users, activity, revenue and the catalog</p>
  </div>
  <div class="d-flex gap-2">
    <a href="<?= e(url('admin/topups.php')) ?>" class="btn btn-warning btn-sm">
      <i class="bi bi-cash-coin me-1"></i>Top-ups <?= $kpi['topups_pending'] ? '(' . $kpi['topups_pending'] . ')' : '' ?></a>
    <a href="<?= e(url('admin/requests.php')) ?>" class="btn btn-primary btn-sm">
      <i class="bi bi-file-earmark-plus me-1"></i>Requests <?= $kpi['reqs_pending'] ? '(' . $kpi['reqs_pending'] . ')' : '' ?></a>
  </div>
</div>

<!-- KPI ROW -->
<div class="row g-3 mb-4">
  <div class="col-6 col-xl-3">
    <div class="bh-card bh-kpi p-3 h-100">
      <div class="d-flex justify-content-between">
        <div>
          <div class="small bh-muted fw-semibold">Total users</div>
          <div class="fs-4 fw-bold"><?= number_format($kpi['users']) ?></div>
          <div class="tiny text-success" style="font-size:.75rem">+<?= $kpi['users_month'] ?> this month</div>
        </div>
        <span class="kpi-ic bg-primary-subtle text-primary"><i class="bi bi-people"></i></span>
      </div>
    </div>
  </div>
  <div class="col-6 col-xl-3">
    <div class="bh-card bh-kpi p-3 h-100">
      <div class="d-flex justify-content-between">
        <div>
          <div class="small bh-muted fw-semibold">Revenue (month)</div>
          <div class="fs-4 fw-bold"><?= e(money($kpi['revenue_month'])) ?></div>
          <div class="tiny bh-muted" style="font-size:.75rem">top-ups + subscriptions</div>
        </div>
        <span class="kpi-ic bg-success-subtle text-success"><i class="bi bi-graph-up-arrow"></i></span>
      </div>
    </div>
  </div>
  <div class="col-6 col-xl-3">
    <div class="bh-card bh-kpi p-3 h-100">
      <div class="d-flex justify-content-between">
        <div>
          <div class="small bh-muted fw-semibold">Pending approvals</div>
          <div class="fs-4 fw-bold"><?= $kpi['topups_pending'] + $kpi['reqs_pending'] ?></div>
          <div class="tiny bh-muted" style="font-size:.75rem"><?= $kpi['topups_pending'] ?> top-ups · <?= $kpi['reqs_pending'] ?> requests</div>
        </div>
        <span class="kpi-ic bg-warning-subtle text-warning"><i class="bi bi-hourglass-split"></i></span>
      </div>
    </div>
  </div>
  <div class="col-6 col-xl-3">
    <div class="bh-card bh-kpi p-3 h-100">
      <div class="d-flex justify-content-between">
        <div>
          <div class="small bh-muted fw-semibold">Active subscribers</div>
          <div class="fs-4 fw-bold"><?= number_format($kpi['active_subs']) ?></div>
          <div class="tiny bh-muted" style="font-size:.75rem">wallet float <?= e(money($kpi['wallet_total'])) ?></div>
        </div>
        <span class="kpi-ic bg-danger-subtle text-danger"><i class="bi bi-gem"></i></span>
      </div>
    </div>
  </div>
</div>

<!-- CHARTS -->
<div class="row g-3 mb-4">
  <div class="col-lg-6">
    <div class="bh-card bh-card-static p-4 h-100">
      <div class="d-flex justify-content-between align-items-center mb-3">
        <h2 class="h6 fw-bold mb-0">New registrations · last 14 days</h2>
        <span class="badge text-bg-light"><?= array_sum(array_column($seriesUsers, 'value')) ?> total</span>
      </div>
      <?= admin_bars($seriesUsers) ?>
    </div>
  </div>
  <div class="col-lg-6">
    <div class="bh-card bh-card-static p-4 h-100">
      <div class="d-flex justify-content-between align-items-center mb-3">
        <h2 class="h6 fw-bold mb-0">Searches · last 14 days</h2>
        <span class="badge text-bg-light"><?= array_sum(array_column($seriesSearches, 'value')) ?> total</span>
      </div>
      <?= admin_bars($seriesSearches) ?>
    </div>
  </div>
</div>

<div class="row g-3 mb-4">
  <!-- Pending top-ups -->
  <div class="col-lg-6">
    <div class="bh-card bh-card-static p-4 h-100">
      <div class="d-flex justify-content-between align-items-center mb-3">
        <h2 class="h6 fw-bold mb-0"><i class="bi bi-cash-coin text-success me-1"></i>Top-ups awaiting verification</h2>
        <a href="<?= e(url('admin/topups.php')) ?>" class="small">Open queue</a>
      </div>
      <?php if ($pendingTopups): ?>
        <?php foreach ($pendingTopups as $t): ?>
          <div class="d-flex justify-content-between align-items-center border-bottom py-2 gap-2">
            <div class="small">
              <strong><?= e($t['user_name']) ?></strong> · <?= e(money($t['amount'])) ?><br>
              <span class="bh-muted"><?= e($t['bank_name']) ?> · ref <?= e($t['transfer_reference']) ?></span>
            </div>
            <a class="btn btn-sm btn-success" href="<?= e(url('admin/topups.php?focus=' . (int) $t['id'])) ?>">Verify</a>
          </div>
        <?php endforeach; ?>
      <?php else: ?>
        <div class="small bh-muted py-3 text-center">All clear — no pending top-ups 🎉</div>
      <?php endif; ?>
    </div>
  </div>

  <!-- Top books -->
  <div class="col-lg-6">
    <div class="bh-card bh-card-static p-4 h-100">
      <div class="d-flex justify-content-between align-items-center mb-3">
        <h2 class="h6 fw-bold mb-0"><i class="bi bi-fire text-danger me-1"></i>Most read books</h2>
        <a href="<?= e(url('admin/books.php')) ?>" class="small">Catalog</a>
      </div>
      <?php foreach ($topBooks as $i => $b): ?>
        <div class="d-flex justify-content-between align-items-center border-bottom py-2 gap-2 small">
          <div class="text-truncate">
            <span class="fw-semibold"><?= $i + 1 ?>. <?= e($b['title']) ?></span>
            <span class="bh-muted"> · <?= e($b['genre']) ?></span>
          </div>
          <span class="badge text-bg-light text-nowrap"><?= (int) $b['borrow_count'] ?> reads · <?= (int) $b['search_count'] ?> searches</span>
        </div>
      <?php endforeach; ?>
      <?php if (!$topBooks): ?><div class="small bh-muted py-3 text-center">No books yet.</div><?php endif; ?>
    </div>
  </div>
</div>

<div class="row g-3">
  <!-- Activity feed -->
  <div class="col-lg-7">
    <div class="bh-card bh-card-static p-4">
      <div class="d-flex justify-content-between align-items-center mb-3">
        <h2 class="h6 fw-bold mb-0"><i class="bi bi-activity text-primary me-1"></i>Live activity</h2>
        <a href="<?= e(url('admin/activities.php')) ?>" class="small">Full log</a>
      </div>
      <?php foreach ($activity as $a): ?>
        <div class="d-flex gap-3 border-bottom py-2">
          <span class="bh-avatar" style="width:32px;height:32px;font-size:.7rem;background:#e2e8f0;color:#334155">
            <i class="bi <?= e([
                'login' => 'bi-box-arrow-in-right', 'register' => 'bi-person-plus', 'search' => 'bi-search',
                'book_request' => 'bi-file-earmark-plus', 'topup_request' => 'bi-cash', 'subscribe' => 'bi-gem',
                'borrow' => 'bi-book', 'install' => 'bi-tools', 'settings' => 'bi-sliders',
            ][$a['action']] ?? 'bi-dot') ?>"></i>
          </span>
          <div class="flex-grow-1 small">
            <strong><?= e($a['actor_name'] ?? 'guest') ?></strong>
            <span class="bh-muted">· <?= e(str_replace('_', ' ', $a['action'])) ?></span>
            <?php if ($a['details']): ?><div class="bh-muted" style="font-size:.78rem"><?= e(str_limit($a['details'], 110)) ?></div><?php endif; ?>
          </div>
          <div class="bh-muted text-end" style="font-size:.72rem;white-space:nowrap"><?= e(time_ago($a['created_at'])) ?></div>
        </div>
      <?php endforeach; ?>
      <?php if (!$activity): ?><div class="small bh-muted text-center py-3">No activity recorded yet.</div><?php endif; ?>
    </div>
  </div>

  <!-- Recent users -->
  <div class="col-lg-5">
    <div class="bh-card bh-card-static p-4">
      <div class="d-flex justify-content-between align-items-center mb-3">
        <h2 class="h6 fw-bold mb-0">Newest members</h2>
        <a href="<?= e(url('admin/users.php')) ?>" class="small">Manage</a>
      </div>
      <?php foreach ($recentUsers as $u): ?>
        <div class="d-flex justify-content-between align-items-center border-bottom py-2 gap-2">
          <div class="small text-truncate">
            <a href="<?= e(url('admin/user_view.php?id=' . (int) $u['id'])) ?>" class="fw-semibold"><?= e($u['name']) ?></a>
            <div class="bh-muted text-truncate" style="font-size:.78rem"><?= e($u['email']) ?></div>
          </div>
          <div class="text-end">
            <?= $u['status'] === 'active' ? '<span class="badge text-bg-success">active</span>' : status_badge($u['status']) ?>
            <div class="bh-muted" style="font-size:.72rem"><?= e(dt($u['created_at'], false)) ?></div>
          </div>
        </div>
      <?php endforeach; ?>
      <?php if (!$recentUsers): ?><div class="small bh-muted text-center py-3">No users yet.</div><?php endif; ?>
    </div>
  </div>
</div>

<?php require __DIR__ . '/partials/chrome_bottom.php'; ?>
