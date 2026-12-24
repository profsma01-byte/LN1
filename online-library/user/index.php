<?php
/**
 * BookHaven - Member dashboard.
 */
require __DIR__ . '/../includes/bootstrap.php';
require_login();

$user = current_user();
$uid = (int) $user['id'];
$PAGE_TITLE = 'Dashboard — ' . setting('site_name', 'BookHaven');
$BH_ACTIVE = 'dashboard';

$balance = (float) db_scalar('SELECT balance FROM ' . table('wallets') . ' WHERE user_id = ?', [$uid]);
$sub = active_subscription($uid);
$plan = $user;
$searchLimit = (int) $plan['max_searches_day'];
$searchesUsed = searches_used_today($uid);
$borrowLimit = (int) $plan['max_borrows_month'];
$borrowsUsed = borrows_used_month($uid);

$recommendations = ai_recommendations($uid, 6);
$recentSearches = db_all(
    'SELECT * FROM ' . table('search_history') . ' WHERE user_id = ? ORDER BY id DESC LIMIT 5',
    [$uid]
);
$notifications = db_all(
    'SELECT * FROM ' . table('notifications') . ' WHERE user_id = ? ORDER BY id DESC LIMIT 4',
    [$uid]
);
$myRequests = (int) db_scalar(
    "SELECT COUNT(*) FROM " . table('book_requests') . " WHERE user_id = ? AND status = 'pending'",
    [$uid]
);
$unreadNotifs = (int) db_scalar(
    'SELECT COUNT(*) FROM ' . table('notifications') . ' WHERE user_id = ? AND is_read = 0',
    [$uid]
);

require __DIR__ . '/partials/layout_top.php';
?>

<div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-4">
  <div>
    <h1 class="h3 bh-page-title mb-1">Hello, <?= e(explode(' ', $user['name'])[0]) ?> 👋</h1>
    <p class="bh-muted mb-0">
      You are on the <strong><?= e($plan['plan_name'] ?? 'Free Reader') ?></strong> plan
      <?php if ($sub && $sub['expires_at']): ?>
        · expires <strong><?= e(dt($sub['expires_at'])) ?></strong>
      <?php elseif ($sub): ?>
        · lifetime access
      <?php endif; ?>
    </p>
  </div>
  <div class="d-flex gap-2">
    <a href="<?= e(url('user/search.php')) ?>" class="btn btn-primary"><i class="bi bi-search me-1"></i>Search</a>
    <a href="<?= e(url('user/wallet.php')) ?>" class="btn btn-outline-primary"><i class="bi bi-plus-circle me-1"></i>Top up</a>
  </div>
</div>

<?php if ($myRequests > 0): ?>
  <div class="alert alert-info d-flex align-items-center justify-content-between gap-2">
    <span><i class="bi bi-info-circle me-1"></i>
      You have <strong><?= $myRequests ?></strong> book request<?= $myRequests > 1 ? 's' : '' ?> being processed by our librarians.
    </span>
    <a href="<?= e(url('user/my_requests.php')) ?>" class="btn btn-sm btn-outline-info">View</a>
  </div>
<?php endif; ?>

<!-- KPI cards -->
<div class="row g-3 mb-4">
  <div class="col-sm-6 col-xl-3">
    <div class="bh-card bh-card-static p-3 h-100">
      <div class="d-flex justify-content-between align-items-start">
        <div>
          <div class="small bh-muted fw-semibold">Wallet balance</div>
          <div class="fs-4 fw-bold"><?= e(money($balance)) ?></div>
        </div>
        <span class="kpi-ic bg-success-subtle text-success"><i class="bi bi-wallet2"></i></span>
      </div>
      <a href="<?= e(url('user/wallet.php')) ?>" class="small d-inline-block mt-2">Top up <i class="bi bi-arrow-right"></i></a>
    </div>
  </div>
  <div class="col-sm-6 col-xl-3">
    <div class="bh-card bh-card-static p-3 h-100">
      <div class="d-flex justify-content-between align-items-start">
        <div>
          <div class="small bh-muted fw-semibold">Searches today</div>
          <div class="fs-4 fw-bold"><?= $searchLimit > 0 ? $searchesUsed . ' / ' . $searchLimit : $searchesUsed . ' <span class="fs-6 fw-normal bh-muted">unlimited</span>' ?></div>
        </div>
        <span class="kpi-ic bg-primary-subtle text-primary"><i class="bi bi-search"></i></span>
      </div>
      <div class="progress mt-3" style="height:6px">
        <?php $pct = $searchLimit > 0 ? min(100, (int) ($searchesUsed / $searchLimit * 100)) : 15; ?>
        <div class="progress-bar" style="width:<?= $pct ?>%"></div>
      </div>
    </div>
  </div>
  <div class="col-sm-6 col-xl-3">
    <div class="bh-card bh-card-static p-3 h-100">
      <div class="d-flex justify-content-between align-items-start">
        <div>
          <div class="small bh-muted fw-semibold">Borrows this month</div>
          <div class="fs-4 fw-bold"><?= $borrowLimit > 0 ? $borrowsUsed . ' / ' . $borrowLimit : $borrowsUsed . ' <span class="fs-6 fw-normal bh-muted">unlimited</span>' ?></div>
        </div>
        <span class="kpi-ic bg-warning-subtle text-warning"><i class="bi bi-book"></i></span>
      </div>
      <div class="progress mt-3" style="height:6px">
        <?php $pct = $borrowLimit > 0 ? min(100, (int) ($borrowsUsed / $borrowLimit * 100)) : 15; ?>
        <div class="progress-bar bg-warning" style="width:<?= $pct ?>%"></div>
      </div>
    </div>
  </div>
  <div class="col-sm-6 col-xl-3">
    <div class="bh-card bh-card-static p-3 h-100">
      <div class="d-flex justify-content-between align-items-start">
        <div>
          <div class="small bh-muted fw-semibold">Unread notifications</div>
          <div class="fs-4 fw-bold"><?= $unreadNotifs ?></div>
        </div>
        <span class="kpi-ic bg-danger-subtle text-danger"><i class="bi bi-bell"></i></span>
      </div>
      <a href="<?= e(url('user/notifications.php')) ?>" class="small d-inline-block mt-2">Open inbox <i class="bi bi-arrow-right"></i></a>
    </div>
  </div>
</div>

<div class="row g-4">
  <!-- Recommendations -->
  <div class="col-lg-8">
    <div class="d-flex justify-content-between align-items-center mb-3">
      <h2 class="h5 fw-bold mb-0"><i class="bi bi-stars text-warning me-1"></i>Recommended for you</h2>
      <a href="<?= e(url('user/search.php')) ?>" class="small">Browse all</a>
    </div>
    <?php if ($recommendations): ?>
      <div class="row g-3">
        <?php foreach ($recommendations as $book): ?>
          <div class="col-sm-6 col-xl-4">
            <a href="<?= e(url('user/book.php?id=' . (int) $book['id'])) ?>" class="bh-card d-block overflow-hidden h-100">
              <div class="bh-book-cover" style="aspect-ratio:16/10;border-radius:0">
                <?= $book['cover_path'] && is_file(APP_ROOT . '/uploads/covers/' . $book['cover_path'])
                    ? '<img src="' . e(url('uploads/covers/' . $book['cover_path'])) . '" alt="">' : '📕' ?>
              </div>
              <div class="p-3">
                <div class="small fw-semibold text-truncate"><?= e($book['title']) ?></div>
                <div class="small bh-muted text-truncate"><?= e($book['author']) ?></div>
                <span class="bh-genre-chip mt-2 d-inline-block"><?= e($book['genre']) ?></span>
              </div>
            </a>
          </div>
        <?php endforeach; ?>
      </div>
    <?php else: ?>
      <div class="bh-empty"><i class="bi bi-stars"></i>Search for a few topics and your personal recommendations will appear here.</div>
    <?php endif; ?>

    <!-- Recent searches -->
    <div class="d-flex justify-content-between align-items-center mt-4 mb-3">
      <h2 class="h5 fw-bold mb-0"><i class="bi bi-clock-history me-1"></i>Recent searches</h2>
      <a href="<?= e(url('user/history.php')) ?>" class="small">Full history</a>
    </div>
    <?php if ($recentSearches): ?>
      <div class="bh-card bh-card-static p-3">
        <div class="d-flex flex-wrap gap-2">
          <?php foreach ($recentSearches as $s): ?>
            <a href="<?= e(url('user/search.php?q=' . rawurlencode($s['query']))) ?>"
               class="btn btn-sm btn-outline-secondary rounded-pill">
              <?= e($s['query']) ?> <span class="badge text-bg-light"><?= (int) $s['results_count'] ?></span>
            </a>
          <?php endforeach; ?>
        </div>
      </div>
    <?php else: ?>
      <div class="bh-card bh-card-static p-3 small bh-muted">No searches yet — try the smart search above.</div>
    <?php endif; ?>
  </div>

  <!-- Side column -->
  <div class="col-lg-4">
    <h2 class="h5 fw-bold mb-3"><i class="bi bi-robot me-1"></i>AI librarian</h2>
    <div class="bh-card p-3 mb-4">
      <p class="small bh-muted"><?= e(setting('ai_greeting', 'Ask me anything about the library.')) ?></p>
      <a href="<?= e(url('user/assistant.php')) ?>" class="btn btn-primary btn-sm w-100">Start chatting</a>
    </div>

    <h2 class="h5 fw-bold mb-3"><i class="bi bi-bell me-1"></i>Latest notifications</h2>
    <div class="bh-card bh-card-static p-1">
      <?php if ($notifications): ?>
        <?php foreach ($notifications as $n): ?>
          <a class="d-block p-3 border-bottom <?= $n['is_read'] ? '' : 'bg-primary-subtle' ?>" href="<?= e(url('user/notifications.php')) ?>">
            <div class="small fw-semibold"><?= e($n['title']) ?></div>
            <div class="small bh-muted"><?= e(str_limit($n['message'], 90)) ?></div>
            <div class="tiny text-muted mt-1" style="font-size:.72rem"><?= e(time_ago($n['created_at'])) ?></div>
          </a>
        <?php endforeach; ?>
      <?php else: ?>
        <div class="p-3 small bh-muted">Nothing yet — you will see plan, wallet and request updates here.</div>
      <?php endif; ?>
    </div>
  </div>
</div>

<?php require __DIR__ . '/partials/layout_bottom.php'; ?>
