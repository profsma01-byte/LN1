<?php
/**
 * BookHaven - My book requests (status tracking).
 */
require __DIR__ . '/../includes/bootstrap.php';
require_login();

$user = current_user();
$PAGE_TITLE = 'My requests — ' . setting('site_name', 'BookHaven');
$BH_ACTIVE = 'requests';

$page = max(1, (int) get('page', '1'));
$perPage = 10;
$total = (int) db_scalar(
    'SELECT COUNT(*) FROM ' . table('book_requests') . ' WHERE user_id = ?',
    [(int) $user['id']]
);
$pages = max(1, (int) ceil($total / $perPage));
$page = min($page, $pages);
$offset = ($page - 1) * $perPage;

$requests = db_all(
    'SELECT r.*, b.title AS book_title, b.genre AS book_genre, b.status AS book_status, b.cover_path
     FROM ' . table('book_requests') . ' r
     LEFT JOIN ' . table('books') . ' b ON b.id = r.book_id
     WHERE r.user_id = ?
     ORDER BY r.id DESC LIMIT ' . $perPage . ' OFFSET ' . $offset,
    [(int) $user['id']]
);

require __DIR__ . '/partials/layout_top.php';
?>

<div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-4">
  <div>
    <h1 class="h3 bh-page-title mb-1">My book requests</h1>
    <p class="bh-muted mb-0">Track every book you asked for — from request to shelf</p>
  </div>
  <a href="<?= e(url('user/request.php')) ?>" class="btn btn-warning"><i class="bi bi-plus-lg me-1"></i>New request</a>
</div>

<?php if (!$requests): ?>
  <div class="bh-empty">
    <i class="bi bi-file-earmark-plus"></i>
    <h2 class="h5 fw-bold mb-2">No requests yet</h2>
    <p class="mb-3">Could not find a book in the search? Request it — the system creates it instantly and tracks fulfilment here.</p>
    <a href="<?= e(url('user/search.php')) ?>" class="btn btn-primary">Search the library</a>
  </div>
<?php else: ?>
  <div class="bh-card bh-card-static overflow-hidden">
    <div class="table-responsive">
      <table class="table table-hover align-middle mb-0 table-bh">
        <thead class="table-light">
          <tr>
            <th>Book</th>
            <th class="d-none d-md-table-cell">Your description</th>
            <th>Status</th>
            <th class="d-none d-sm-table-cell">Requested</th>
            <th></th>
          </tr>
        </thead>
        <tbody>
          <?php foreach ($requests as $r): ?>
            <tr>
              <td>
                <div class="fw-semibold"><?= e($r['book_title'] ?? $r['title_guess'] ?? $r['query_text']) ?></div>
                <div class="small bh-muted"><?= e($r['book_genre'] ?? $r['genre'] ?? '—') ?>
                  <?php if ($r['author_guess']): ?> · <?= e($r['author_guess']) ?><?php endif; ?>
                </div>
              </td>
              <td class="d-none d-md-table-cell small bh-muted"><?= e(str_limit((string) $r['description'], 110)) ?></td>
              <td>
                <?= status_badge($r['status']) ?>
                <?php if ($r['book_status']): ?>
                  <div class="mt-1"><?= status_badge($r['book_status']) ?></div>
                <?php endif; ?>
              </td>
              <td class="d-none d-sm-table-cell small bh-muted"><?= e(dt($r['created_at'])) ?></td>
              <td class="text-end">
                <?php if ($r['book_id']): ?>
                  <a class="btn btn-sm btn-outline-primary" href="<?= e(url('user/book.php?id=' . (int) $r['book_id'])) ?>">View book</a>
                <?php endif; ?>
                <?php if ($r['admin_note']): ?>
                  <button type="button" class="btn btn-sm btn-outline-secondary" data-bs-toggle="tooltip"
                          title="<?= e($r['admin_note']) ?>"><i class="bi bi-chat-left-text"></i></button>
                <?php endif; ?>
              </td>
            </tr>
            <?php if ($r['admin_note']): ?>
              <tr class="table-light"><td colspan="5" class="small">
                <i class="bi bi-info-circle me-1"></i><strong>Librarian note:</strong> <?= e($r['admin_note']) ?>
              </td></tr>
            <?php endif; ?>
          <?php endforeach; ?>
        </tbody>
      </table>
    </div>
  </div>

  <?php if ($pages > 1): ?>
    <div class="mt-3">
      <?= paginate_html($page, $pages, 'page=%page%') ?>
    </div>
  <?php endif; ?>
<?php endif; ?>

<?php require __DIR__ . '/partials/layout_bottom.php'; ?>
