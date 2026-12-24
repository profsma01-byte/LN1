<?php
/**
 * BookHaven - Search & borrowing history.
 */
require __DIR__ . '/../includes/bootstrap.php';
require_login();

$user = current_user();
$uid = (int) $user['id'];
$PAGE_TITLE = 'History — ' . setting('site_name', 'BookHaven');
$BH_ACTIVE = 'history';

$tab = get('tab', 'searches') === 'borrows' ? 'borrows' : 'searches';
$page = max(1, (int) get('page', '1'));
$perPage = 15;

if ($tab === 'searches') {
    $total = (int) db_scalar('SELECT COUNT(*) FROM ' . table('search_history') . ' WHERE user_id = ?', [$uid]);
    $pages = max(1, (int) ceil($total / $perPage));
    $page = min($page, $pages);
    $rows = db_all(
        'SELECT sh.*, b.title AS clicked_title
         FROM ' . table('search_history') . ' sh
         LEFT JOIN ' . table('books') . ' b ON b.id = sh.clicked_book_id
         WHERE sh.user_id = ?
         ORDER BY sh.id DESC LIMIT ' . $perPage . ' OFFSET ' . (($page - 1) * $perPage),
        [$uid]
    );
} else {
    $total = (int) db_scalar('SELECT COUNT(*) FROM ' . table('borrows') . ' WHERE user_id = ?', [$uid]);
    $pages = max(1, (int) ceil($total / $perPage));
    $page = min($page, $pages);
    $rows = db_all(
        'SELECT bo.*, b.title, b.author, b.genre, b.status
         FROM ' . table('borrows') . ' bo
         JOIN ' . table('books') . ' b ON b.id = bo.book_id
         WHERE bo.user_id = ?
         ORDER BY bo.id DESC LIMIT ' . $perPage . ' OFFSET ' . (($page - 1) * $perPage),
        [$uid]
    );
}

require __DIR__ . '/partials/layout_top.php';
?>

<div class="mb-4">
  <h1 class="h3 bh-page-title mb-1">Reading history</h1>
  <p class="bh-muted mb-0">Everything you have searched for and borrowed — the fuel for your AI recommendations</p>
</div>

<ul class="nav nav-pills mb-3">
  <li class="nav-item">
    <a class="nav-link <?= $tab === 'searches' ? 'active' : '' ?>" href="<?= e(url('user/history.php?tab=searches')) ?>">
      <i class="bi bi-search me-1"></i>Searches (<?= (int) db_scalar('SELECT COUNT(*) FROM ' . table('search_history') . ' WHERE user_id = ?', [$uid]) ?>)
    </a>
  </li>
  <li class="nav-item">
    <a class="nav-link <?= $tab === 'borrows' ? 'active' : '' ?>" href="<?= e(url('user/history.php?tab=borrows')) ?>">
      <i class="bi bi-book me-1"></i>Borrows (<?= (int) db_scalar('SELECT COUNT(*) FROM ' . table('borrows') . ' WHERE user_id = ?', [$uid]) ?>)
    </a>
  </li>
</ul>

<?php if (!$rows): ?>
  <div class="bh-empty">
    <i class="bi bi-clock-history"></i>
    <h2 class="h5 fw-bold mb-2">Nothing here yet</h2>
    <p class="mb-3">Your <?= e($tab) ?> will be listed here once you start using the library.</p>
    <a href="<?= e(url('user/search.php')) ?>" class="btn btn-primary">Start searching</a>
  </div>
<?php else: ?>
  <div class="bh-card bh-card-static overflow-hidden">
    <div class="table-responsive">
      <table class="table table-hover align-middle mb-0 table-bh">
        <thead class="table-light">
          <tr>
            <?php if ($tab === 'searches'): ?>
              <th>Query</th><th>Results</th><th class="d-none d-md-table-cell">Opened</th><th>When</th><th></th>
            <?php else: ?>
              <th>Book</th><th class="d-none d-md-table-cell">Genre</th><th>Borrowed</th><th>Status</th><th></th>
            <?php endif; ?>
          </tr>
        </thead>
        <tbody>
          <?php foreach ($rows as $r): ?>
            <?php if ($tab === 'searches'): ?>
              <tr>
                <td class="fw-semibold"><?= e($r['query']) ?></td>
                <td><span class="badge text-bg-<?= (int) $r['results_count'] > 0 ? 'success' : 'warning' ?>"><?= (int) $r['results_count'] ?></span></td>
                <td class="d-none d-md-table-cell small bh-muted"><?= e($r['clicked_title'] ?: '—') ?></td>
                <td class="small bh-muted"><?= e(time_ago($r['created_at'])) ?></td>
                <td class="text-end">
                  <a class="btn btn-sm btn-outline-primary" href="<?= e(url('user/search.php?q=' . rawurlencode($r['query']))) ?>">Search again</a>
                </td>
              </tr>
            <?php else: ?>
              <tr>
                <td>
                  <div class="fw-semibold"><?= e($r['title']) ?></div>
                  <div class="small bh-muted"><?= e($r['author']) ?></div>
                </td>
                <td class="d-none d-md-table-cell"><span class="bh-genre-chip"><?= e($r['genre']) ?></span></td>
                <td class="small bh-muted"><?= e(dt($r['borrowed_at'])) ?></td>
                <td><?= $r['returned_at'] ? status_badge('completed') : status_badge('active') ?></td>
                <td class="text-end">
                  <a class="btn btn-sm btn-outline-primary" href="<?= e(url('user/book.php?id=' . (int) $r['book_id'])) ?>">Open</a>
                </td>
              </tr>
            <?php endif; ?>
          <?php endforeach; ?>
        </tbody>
      </table>
    </div>
  </div>

  <?php if ($pages > 1): ?>
    <div class="mt-3"><?= paginate_html($page, $pages, 'tab=' . $tab . '&page=%page%') ?></div>
  <?php endif; ?>
<?php endif; ?>

<?php require __DIR__ . '/partials/layout_bottom.php'; ?>
