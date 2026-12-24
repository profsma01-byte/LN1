<?php
/**
 * BookHaven - Book detail page (borrow / read / request status).
 */
require __DIR__ . '/../includes/bootstrap.php';
require_login();

$user = current_user();
$bookId = (int) get('id', '0');
$book = $bookId > 0
    ? db_one('SELECT * FROM ' . table('books') . ' WHERE id = ? LIMIT 1', [$bookId])
    : null;

if (!$book) {
    flash('warning', 'That book does not exist (it may have been removed).');
    redirect('user/search.php');
}

$PAGE_TITLE = $book['title'] . ' — ' . setting('site_name', 'BookHaven');
$BH_ACTIVE = 'browse';
$uid = (int) $user['id'];

// Record the click into search history when arriving from a result ("from" param).
if (($from = get('from')) !== '') {
    db_exec(
        'UPDATE ' . table('search_history') . ' SET clicked_book_id = ?
         WHERE id = (SELECT id FROM (SELECT id FROM ' . table('search_history') . ' WHERE user_id = ? ORDER BY id DESC LIMIT 1) t)',
        [$bookId, $uid]
    );
}

$myBorrow = db_one(
    'SELECT * FROM ' . table('borrows') . ' WHERE user_id = ? AND book_id = ? ORDER BY id DESC LIMIT 1',
    [$uid, $bookId]
);
$alreadyBorrowed = $myBorrow && !$myBorrow['returned_at'];

// Borrow action.
if (is_post() && post('action') === 'borrow') {
    verify_csrf();
    if ($book['status'] !== 'available') {
        flash('warning', 'This book is still being sourced — you will be notified when it arrives.');
    } elseif ($alreadyBorrowed) {
        flash('info', 'You already have this book checked out.');
    } elseif (!can_borrow($user)) {
        flash('warning', 'Your plan allows ' . (int) $user['max_borrows_month'] . ' borrows per month. Upgrade for unlimited borrowing.');
        redirect('user/plans.php');
    } else {
        db_insert(
            'INSERT INTO ' . table('borrows') . ' (user_id, book_id) VALUES (?,?)',
            [$uid, $bookId]
        );
        db_exec('UPDATE ' . table('books') . ' SET borrow_count = borrow_count + 1 WHERE id = ?', [$bookId]);
        log_activity('borrow', 'book', $bookId, 'Borrowed "' . $book['title'] . '"');
        flash('success', '“' . $book['title'] . '” added to your shelf.' . ($book['file_path'] ? ' Happy reading!' : ''));
        redirect('user/book.php?id=' . $bookId);
    }
}

// Long descriptions get an AI extractive summary.
$description = (string) $book['description'];
$aiSummary = '';
if (mb_strlen($description) > 420) {
    $aiSummary = ai_summarize($description, 2);
}

$related = ai_recommendations($uid, 4);
$related = array_values(array_filter($related, fn($b) => (int) $b['id'] !== $bookId));
$request = $book['source'] === 'request'
    ? db_one('SELECT * FROM ' . table('book_requests') . ' WHERE book_id = ? ORDER BY id DESC LIMIT 1', [$bookId])
    : null;

require __DIR__ . '/partials/layout_top.php';
?>

<nav aria-label="breadcrumb" class="mb-3">
  <ol class="breadcrumb small mb-0">
    <li class="breadcrumb-item"><a href="<?= e(url('user/index.php')) ?>">Dashboard</a></li>
    <li class="breadcrumb-item"><a href="<?= e(url('user/search.php')) ?>">Search</a></li>
    <li class="breadcrumb-item active"><?= e(str_limit($book['title'], 40)) ?></li>
  </ol>
</nav>

<div class="row g-4">
  <div class="col-md-4 col-lg-3">
    <div class="bh-card overflow-hidden bh-card-static">
      <div class="bh-book-cover" style="border-radius:0">
        <?= $book['cover_path'] && is_file(APP_ROOT . '/uploads/covers/' . $book['cover_path'])
            ? '<img src="' . e(url('uploads/covers/' . $book['cover_path'])) . '" alt="' . e($book['title']) . '">' : '📕' ?>
      </div>
      <div class="p-3">
        <?php if ($alreadyBorrowed): ?>
          <div class="alert alert-success py-2 small mb-2"><i class="bi bi-check-circle me-1"></i>On your shelf</div>
        <?php endif; ?>
        <?php if ($book['file_path'] && is_file(APP_ROOT . '/uploads/files/' . $book['file_path'])): ?>
          <a class="btn btn-primary w-100 mb-2" href="<?= e(url('uploads/files/' . $book['file_path'])) ?>" target="_blank" rel="noopener">
            <i class="bi bi-book-half me-1"></i>Read / Download
          </a>
        <?php elseif ($book['status'] === 'available'): ?>
          <form method="post">
            <?= csrf_field() ?>
            <input type="hidden" name="action" value="borrow">
            <button class="btn <?= $alreadyBorrowed ? 'btn-success' : 'btn-primary' ?> w-100 mb-2" <?= $alreadyBorrowed ? 'disabled' : '' ?>>
              <i class="bi bi-plus-lg me-1"></i><?= $alreadyBorrowed ? 'Borrowed' : 'Borrow this book' ?>
            </button>
          </form>
        <?php else: ?>
          <button class="btn btn-outline-secondary w-100 mb-2" disabled>Being sourced…</button>
        <?php endif; ?>
        <a class="btn btn-outline-primary w-100 mb-2" href="<?= e(url('user/request.php?q=' . rawurlencode($book['title']))) ?>">
          <i class="bi bi-share me-1"></i>Suggest similar
        </a>
        <div class="small text-center bh-muted mt-1">
          <i class="bi bi-search"></i> <?= (int) $book['search_count'] ?> searches ·
          <i class="bi bi-people"></i> <?= (int) $book['borrow_count'] ?> borrows
        </div>
      </div>
    </div>
  </div>

  <div class="col-md-8 col-lg-9">
    <div class="d-flex flex-wrap justify-content-between align-items-start gap-2">
      <div>
        <span class="bh-genre-chip"><?= e($book['genre']) ?></span>
        <?= status_badge($book['status']) ?>
        <h1 class="h2 fw-bold mt-2 mb-1"><?= e($book['title']) ?></h1>
        <p class="bh-muted mb-0">
          by <strong><?= e($book['author'] ?: 'Unknown author') ?></strong>
          <?= $book['year_published'] ? ' · ' . (int) $book['year_published'] : '' ?>
          <?= $book['publisher'] ? ' · ' . e($book['publisher']) : '' ?>
        </p>
      </div>
    </div>

    <?php if ($request && $request['status'] === 'pending'): ?>
      <div class="alert alert-info mt-3 small mb-3">
        <i class="bi bi-hourglass-split me-1"></i>
        <strong>Reader-requested book.</strong> <?= e(str_limit((string) $request['description'], 220)) ?>
        <br><span class="bh-muted">Requested <?= e(time_ago($request['created_at'])) ?> — librarians are processing it.</span>
      </div>
    <?php endif; ?>

    <?php if ($aiSummary): ?>
      <div class="bh-card bh-card-static p-3 mb-3" style="background:linear-gradient(135deg,#f5f3ff,#ede9fe)">
        <div class="small fw-bold text-uppercase text-muted mb-1"><i class="bi bi-stars me-1"></i>AI summary</div>
        <p class="small mb-0"><?= e($aiSummary) ?></p>
      </div>
    <?php endif; ?>

    <div class="bh-card bh-card-static p-4 mb-3">
      <h2 class="h6 fw-bold mb-2">About this book</h2>
      <p class="mb-3" style="white-space:pre-wrap"><?= e($description ?: 'No description yet — this title was requested by a reader and will be enriched when librarians process it.') ?></p>
      <?php if ($book['tags']): ?>
        <div class="d-flex flex-wrap gap-2">
          <?php foreach (array_filter(array_map('trim', explode(',', $book['tags']))) as $tag): ?>
            <a class="btn btn-sm btn-outline-secondary rounded-pill" href="<?= e(url('user/search.php?q=' . rawurlencode($tag))) ?>">#<?= e($tag) ?></a>
          <?php endforeach; ?>
        </div>
      <?php endif; ?>
    </div>

    <div class="row g-3 mb-4">
      <?php
      $facts = [
          ['ISBN', $book['isbn'] ?: '—'],
          ['Pages', $book['pages'] ? (int) $book['pages'] . ' pages' : '—'],
          ['Language', $book['language'] ?: 'English'],
          ['Added', dt($book['created_at'], false)],
      ];
      foreach ($facts as [$lbl, $val]): ?>
        <div class="col-6 col-lg-3">
          <div class="bh-card bh-card-static p-3 h-100">
            <div class="tiny text-uppercase text-muted" style="font-size:.7rem;letter-spacing:.5px"><?= e($lbl) ?></div>
            <div class="small fw-semibold mt-1"><?= e((string) $val) ?></div>
          </div>
        </div>
      <?php endforeach; ?>
    </div>

    <?php if ($related): ?>
      <h2 class="h5 fw-bold mb-3">You may also like</h2>
      <div class="row g-3">
        <?php foreach ($related as $b): ?>
          <div class="col-6 col-lg-3">
            <a href="<?= e(url('user/book.php?id=' . (int) $b['id'])) ?>" class="bh-card d-block p-3 h-100">
              <div class="small fw-semibold text-truncate"><?= e($b['title']) ?></div>
              <div class="tiny bh-muted text-truncate" style="font-size:.78rem"><?= e($b['author']) ?></div>
              <span class="bh-genre-chip mt-2 d-inline-block" style="font-size:.62rem"><?= e($b['genre']) ?></span>
            </a>
          </div>
        <?php endforeach; ?>
      </div>
    <?php endif; ?>
  </div>
</div>

<?php require __DIR__ . '/partials/layout_bottom.php'; ?>
