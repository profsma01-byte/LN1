<?php
/**
 * BookHaven - Admin: fulfil reader book-requests.
 * Approving makes the auto-created book available; the requester is notified.
 */
require __DIR__ . '/../includes/bootstrap.php';
require_admin();

$PAGE_TITLE = 'Book requests — Admin · ' . setting('site_name', 'BookHaven');
$BH_ACTIVE = 'requests';

if (is_post()) {
    verify_csrf();
    $action = post('action');
    $requestId = (int) post('request_id');
    $req = db_one(
        'SELECT r.*, u.name AS user_name, u.email AS user_email, b.title AS book_title, b.status AS book_status
         FROM ' . table('book_requests') . ' r
         JOIN ' . table('users') . ' u ON u.id = r.user_id
         LEFT JOIN ' . table('books') . ' b ON b.id = r.book_id
         WHERE r.id = ? LIMIT 1',
        [$requestId]
    );

    if (!$req) {
        flash('warning', 'Request not found.');
        redirect('admin/requests.php');
    }
    if ($req['status'] !== 'pending') {
        flash('info', 'This request was already processed.');
        redirect('admin/requests.php');
    }

    $note = post('admin_note');

    if ($action === 'approve') {
        db_exec(
            "UPDATE " . table('book_requests') . "
             SET status = 'approved', admin_note = ?, reviewed_by = ?, reviewed_at = NOW() WHERE id = ?",
            [$note !== '' ? mb_substr($note, 0, 250) : null, (int) current_user()['id'], $requestId]
        );
        if ($req['book_id']) {
            db_exec(
                "UPDATE " . table('books') . " SET status = 'available' WHERE id = ?",
                [(int) $req['book_id']]
            );
        }
        notify((int) $req['user_id'], 'Your book request was approved 🎉',
            '“' . ($req['book_title'] ?? $req['title_guess']) . '” is now available in the library. Happy reading!',
            url('user/book.php?id=' . (int) $req['book_id']));
        log_activity('request_approve', 'book_request', $requestId, 'Approved "' . ($req['book_title'] ?? $req['query_text']) . '"');
        flash('success', 'Request approved — the book is now available and the reader was notified.');
    }

    if ($action === 'reject') {
        db_exec(
            "UPDATE " . table('book_requests') . "
             SET status = 'rejected', admin_note = ?, reviewed_by = ?, reviewed_at = NOW() WHERE id = ?",
            [$note !== '' ? mb_substr($note, 0, 250) : 'Unable to source', (int) current_user()['id'], $requestId]
        );
        // If nobody else asked for this book, archive the auto-created copy.
        if ($req['book_id']) {
            $others = (int) db_scalar(
                "SELECT COUNT(*) FROM " . table('book_requests') . " WHERE book_id = ? AND id <> ? AND status <> 'rejected'",
                [(int) $req['book_id'], $requestId]
            );
            if ($others === 0) {
                db_exec("UPDATE " . table('books') . " SET status = 'archived' WHERE id = ? AND source = 'request'",
                    [(int) $req['book_id']]);
            }
        }
        notify((int) $req['user_id'], 'Book request update',
            'We could not fulfil your request for “' . ($req['book_title'] ?? $req['title_guess'] ?? $req['query_text']) . '”.' .
            ($note !== '' ? ' Note: ' . $note : ''), url('user/my_requests.php'));
        log_activity('request_reject', 'book_request', $requestId, 'Rejected "' . $req['query_text'] . '"');
        flash('warning', 'Request rejected and the reader notified.');
    }

    redirect('admin/requests.php');
}

// Queue.
$statusFilter = get('status', 'pending');
if (!in_array($statusFilter, ['pending', 'approved', 'rejected', 'all'], true)) {
    $statusFilter = 'pending';
}
$page = max(1, (int) get('page', '1'));
$perPage = 12;
$where = $statusFilter === 'all' ? '1=1' : 'r.status = ?';
$params = $statusFilter === 'all' ? [] : [$statusFilter];
$total = (int) db_scalar('SELECT COUNT(*) FROM ' . table('book_requests') . ' r WHERE ' . $where, $params);
$pages = max(1, (int) ceil($total / $perPage));
$page = min($page, $pages);
$requests = db_all(
    'SELECT r.*, u.name AS user_name, u.email AS user_email, b.title AS book_title, b.status AS book_status, b.genre AS book_genre
     FROM ' . table('book_requests') . ' r
     JOIN ' . table('users') . ' u ON u.id = r.user_id
     LEFT JOIN ' . table('books') . ' b ON b.id = r.book_id
     WHERE ' . $where . '
     ORDER BY (r.status = \'pending\') DESC, r.id DESC
     LIMIT ' . $perPage . ' OFFSET ' . (($page - 1) * $perPage),
    $params
);
$counts = [
    'pending' => (int) db_scalar("SELECT COUNT(*) FROM " . table('book_requests') . " WHERE status = 'pending'"),
    'approved' => (int) db_scalar("SELECT COUNT(*) FROM " . table('book_requests') . " WHERE status = 'approved'"),
    'rejected' => (int) db_scalar("SELECT COUNT(*) FROM " . table('book_requests') . " WHERE status = 'rejected'"),
];

require __DIR__ . '/partials/chrome_top.php';
?>

<div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-4">
  <div>
    <h1 class="h3 bh-page-title mb-1">Book requests</h1>
    <p class="bh-muted mb-0">Reader-submitted requests — each one auto-created a catalog entry</p>
  </div>
</div>

<ul class="nav nav-pills mb-3">
  <?php foreach (['pending' => 'Pending', 'approved' => 'Approved', 'rejected' => 'Rejected', 'all' => 'All'] as $key => $label): ?>
    <li class="nav-item">
      <a class="nav-link <?= $statusFilter === $key ? 'active' : '' ?>"
         href="?status=<?= $key ?>"><?= e($label) ?>
        <span class="badge text-bg-<?= $key === 'pending' ? 'warning' : 'light border' ?> ms-1"><?= $counts[$key] ?? (int) db_scalar('SELECT COUNT(*) FROM ' . table('book_requests')) ?></span>
      </a>
    </li>
  <?php endforeach; ?>
</ul>

<?php if (!$requests): ?>
  <div class="bh-empty">
    <i class="bi bi-check2-circle"></i>
    <h2 class="h5 fw-bold mb-2">Queue is clear</h2>
    <p class="mb-0">New reader requests will appear here instantly.</p>
  </div>
<?php else: ?>
  <?php foreach ($requests as $r): ?>
    <div class="bh-card bh-card-static p-4 mb-3 <?= $r['status'] === 'pending' ? 'border-start border-warning border-4' : '' ?>">
      <div class="row g-3">
        <div class="col-lg-8">
          <div class="d-flex flex-wrap align-items-center gap-2 mb-1">
            <h2 class="h6 fw-bold mb-0"><?= e($r['book_title'] ?? $r['title_guess'] ?? $r['query_text']) ?></h2>
            <?= status_badge($r['status']) ?>
            <?php if ($r['book_status']): ?><span class="small bh-muted">catalog: <?= e($r['book_status']) ?></span><?php endif; ?>
          </div>
          <div class="small bh-muted mb-2">
            Requested by <strong class="text-dark"><?= e($r['user_name']) ?></strong> (<?= e($r['user_email']) ?>)
            · <?= e(time_ago($r['created_at'])) ?>
            · search term: “<?= e($r['query_text']) ?>”
          </div>
          <div class="small mb-2" style="white-space:pre-wrap"><?= e(str_limit((string) $r['description'], 600)) ?></div>
          <div class="small bh-muted">
            AI-classified: <span class="bh-genre-chip"><?= e($r['genre'] ?? 'General') ?></span>
            <?php if ($r['author_guess']): ?> · author guess: <strong><?= e($r['author_guess']) ?></strong><?php endif; ?>
            <?php if ($r['isbn']): ?> · ISBN <?= e($r['isbn']) ?><?php endif; ?>
          </div>
          <?php if ($r['admin_note']): ?>
            <div class="alert alert-light border small mt-2 mb-0"><strong>Your note:</strong> <?= e($r['admin_note']) ?></div>
          <?php endif; ?>
        </div>
        <div class="col-lg-4">
          <?php if ($r['status'] === 'pending'): ?>
            <form method="post" class="mb-2">
              <?= csrf_field() ?>
              <input type="hidden" name="request_id" value="<?= (int) $r['id'] ?>">
              <label class="form-label small fw-semibold">Note to reader (optional)</label>
              <input class="form-control form-control-sm mb-2" name="admin_note" placeholder="e.g. Sourced from publisher" maxlength="250">
              <div class="d-grid gap-2">
                <button class="btn btn-success fw-semibold" name="action" value="approve">
                  <i class="bi bi-check2-circle me-1"></i>Approve &amp; publish book
                </button>
                <button class="btn btn-outline-danger" name="action" value="reject" data-confirm="Reject this request and notify the reader?">
                  <i class="bi bi-x-circle me-1"></i>Reject
                </button>
              </div>
            </form>
          <?php else: ?>
            <div class="small bh-muted">
              Processed <?= e(dt($r['reviewed_at'])) ?>
            </div>
            <?php if ($r['book_id']): ?>
              <a class="btn btn-sm btn-outline-primary mt-2" href="<?= e(url('user/book.php?id=' . (int) $r['book_id'])) ?>" target="_blank">View book</a>
            <?php endif; ?>
          <?php endif; ?>
          <?php if ($r['book_id']): ?>
            <a class="btn btn-sm btn-outline-secondary mt-2" href="<?= e(url('admin/books.php?edit=' . (int) $r['book_id'])) ?>">Edit catalog entry</a>
          <?php endif; ?>
        </div>
      </div>
    </div>
  <?php endforeach; ?>

  <?php if ($pages > 1): ?>
    <div class="mt-3"><?= paginate_html($page, $pages, 'status=' . e($statusFilter) . '&page=%page%') ?></div>
  <?php endif; ?>
<?php endif; ?>

<?php require __DIR__ . '/partials/chrome_bottom.php'; ?>
