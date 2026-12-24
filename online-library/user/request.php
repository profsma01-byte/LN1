<?php
/**
 * BookHaven - Request a missing book.
 *
 * Flow: user searched, found nothing -> describes what the book is about ->
 * on submit the system (1) creates the book in the catalog with status
 * "requested", (2) saves the book request for admin fulfilment, and
 * (3) writes the query into the user's search history.
 */
require __DIR__ . '/../includes/bootstrap.php';
require_login();

$user = current_user();
$PAGE_TITLE = 'Request a book — ' . setting('site_name', 'BookHaven');
$BH_ACTIVE = 'request';

$query = get('q');
$prefillTitle = $query !== '' ? ai_guess_title($query) : '';
$genreOptions = array_keys(ai_genre_taxonomy());
array_unshift($genreOptions, 'General');

$myRequests = db_all(
    'SELECT r.*, b.title AS book_title, b.status AS book_status
     FROM ' . table('book_requests') . ' r
     LEFT JOIN ' . table('books') . ' b ON b.id = r.book_id
     WHERE r.user_id = ? ORDER BY r.id DESC LIMIT 8',
    [(int) $user['id']]
);

$errors = [];
$old = [
    'query'       => $query,
    'title'       => $prefillTitle,
    'description' => '',
    'author'      => '',
    'genre'       => 'auto',
    'isbn'        => '',
];

if (is_post()) {
    verify_csrf();

    $old['query'] = post('query');
    $old['title'] = post('title');
    $old['description'] = post('description');
    $old['author'] = post('author');
    $old['genre'] = post('genre', 'auto');
    $old['isbn'] = post('isbn');

    if ($old['description'] === '' || mb_strlen($old['description']) < 20) {
        $errors[] = 'Please describe the book in at least 20 characters — what is it all about?';
    }
    if ($old['title'] === '' && $old['query'] === '') {
        $errors[] = 'Provide at least the book title or the search term you used.';
    }

    if (!$errors) {
        $searchTerm = $old['query'] !== '' ? $old['query'] : $old['title'];

        // (1) AI builds the book record from the description.
        $bookData = ai_build_book_from_request($old, $searchTerm);
        if ($old['title'] !== '') {
            $bookData['title'] = mb_substr($old['title'], 0, 250);
        }

        $bookId = (int) db_insert(
            'INSERT INTO ' . table('books') .
            ' (title, author, isbn, genre, tags, description, status, source, created_by)
             VALUES (?,?,?,?,?,?,\'requested\',\'request\',?)',
            [
                $bookData['title'],
                $bookData['author'],
                $bookData['isbn'] !== '' ? $bookData['isbn'] : null,
                $bookData['genre'],
                $bookData['tags'],
                $bookData['description'],
                (int) $user['id'],
            ]
        );

        // (2) Save the request itself (admin fulfilment queue).
        $requestId = (int) db_insert(
            'INSERT INTO ' . table('book_requests') .
            ' (user_id, query_text, title_guess, description, author_guess, genre, isbn, status, book_id)
             VALUES (?,?,?,?,?,?,?,\'pending\',?)',
            [
                (int) $user['id'],
                mb_substr($searchTerm, 0, 250),
                $bookData['title'],
                $old['description'],
                $bookData['author'] !== 'Unknown author' ? $bookData['author'] : null,
                $bookData['genre'],
                $bookData['isbn'] !== '' ? $bookData['isbn'] : null,
                $bookId,
            ]
        );

        // (3) Save to search history (as specified) so it feeds AI trending.
        db_insert(
            'INSERT INTO ' . table('search_history') . ' (user_id, query, results_count) VALUES (?,?,0)',
            [(int) $user['id'], mb_substr($searchTerm, 0, 250)]
        );

        notify(
            (int) $user['id'],
            'Book request received',
            'We are processing your request for “' . $bookData['title'] . '”. You will be notified when it becomes available.',
            url('user/my_requests.php')
        );
        log_activity('book_request', 'book_request', $requestId, 'Requested "' . $bookData['title'] . '" (book #' . $bookId . ')');

        flash('success', 'Your request was saved! We created “' . $bookData['title'] . '” in the library and added it to your search history. Our librarians will process it shortly.');
        redirect('user/my_requests.php');
    }
}

require __DIR__ . '/partials/layout_top.php';
?>

<div class="row g-4">
  <div class="col-lg-7">
    <div class="bh-card p-4 p-md-5 bh-card-static">
      <span class="bh-genre-chip">Missing book request</span>
      <h1 class="h3 fw-bold mt-2 mb-1">What is the book all about?</h1>
      <p class="bh-muted small">Tell us enough to identify and source it. The system will instantly create the book
        in the catalog, log it in your search history, and queue it for our librarians.</p>

      <?php if ($errors): ?>
        <div class="alert alert-danger py-2">
          <ul class="mb-0 ps-3"><?php foreach ($errors as $err): ?><li><?= e($err) ?></li><?php endforeach; ?></ul>
        </div>
      <?php endif; ?>

      <form method="post" action="request.php">
        <?= csrf_field() ?>

        <div class="mb-3">
          <label class="form-label fw-semibold" for="query">Your search term</label>
          <input class="form-control" id="query" name="query" value="<?= e($old['query']) ?>"
                 placeholder="e.g. the lean startup">
          <div class="form-text">The exact phrase you searched for (pre-filled from your search).</div>
        </div>

        <div class="mb-3">
          <label class="form-label fw-semibold" for="title">Book title</label>
          <input class="form-control" id="title" name="title" value="<?= e($old['title']) ?>"
                 placeholder="e.g. The Lean Startup">
          <div class="form-text">Leave empty and we will derive it from your search.</div>
        </div>

        <div class="mb-3">
          <label class="form-label fw-semibold" for="description">
            What is the book all about? <span class="text-danger">*</span>
          </label>
          <textarea class="form-control" id="description" name="description" rows="6" required
                    placeholder="Describe the book: its topic, story or ideas, who it is for, why you need it… The more detail you give, the better our AI can classify it (genre, tags, summary) and the faster librarians can source it."><?= e($old['description']) ?></textarea>
          <div class="form-text">Minimum 20 characters. Our AI extracts the genre, tags and a summary from this text.</div>
        </div>

        <div class="row g-3">
          <div class="col-sm-6">
            <label class="form-label fw-semibold" for="author">Author (if known)</label>
            <input class="form-control" id="author" name="author" value="<?= e($old['author']) ?>" placeholder="e.g. Eric Ries">
          </div>
          <div class="col-sm-6">
            <label class="form-label fw-semibold" for="isbn">ISBN (optional)</label>
            <input class="form-control" id="isbn" name="isbn" value="<?= e($old['isbn']) ?>" placeholder="978…">
          </div>
          <div class="col-sm-6">
            <label class="form-label fw-semibold" for="genre">Genre</label>
            <select class="form-select" id="genre" name="genre">
              <option value="auto" <?= $old['genre'] === 'auto' ? 'selected' : '' ?>>✨ Auto-detect (AI)</option>
              <?php foreach ($genreOptions as $g): ?>
                <?php if ($g === 'General') continue; ?>
                <option value="<?= e($g) ?>" <?= $old['genre'] === $g ? 'selected' : '' ?>><?= e($g) ?></option>
              <?php endforeach; ?>
            </select>
          </div>
          <div class="col-sm-6 d-flex align-items-end">
            <div class="form-check">
              <input class="form-check-input" type="checkbox" id="notifyme" checked disabled>
              <label class="form-check-label small text-muted" for="notifyme">Notify me when it becomes available</label>
            </div>
          </div>
        </div>

        <div class="d-flex gap-2 mt-4">
          <button class="btn btn-warning fw-semibold px-4" type="submit">
            <i class="bi bi-send me-1"></i>Submit book request
          </button>
          <a href="<?= e(url('user/search.php')) ?>" class="btn btn-outline-secondary">Back to search</a>
        </div>
      </form>
    </div>
  </div>

  <div class="col-lg-5">
    <div class="bh-card p-4 mb-4 bh-card-static" style="background:linear-gradient(135deg,#eef2ff,#e0e7ff)">
      <h2 class="h6 fw-bold mb-2"><i class="bi bi-magic me-1"></i>What happens after you submit?</h2>
      <ol class="small mb-0 ps-3 d-grid gap-2">
        <li>The AI classifies your description — genre, tags and summary are extracted automatically.</li>
        <li>The book is <strong>created in the catalog</strong> with status <em>requested</em>.</li>
        <li>Your query is <strong>saved to your search history</strong> (feeds trending &amp; recommendations).</li>
        <li>Librarians review the request and mark it <em>available</em> — you get notified.</li>
      </ol>
    </div>

    <h2 class="h5 fw-bold mb-3">Your recent requests</h2>
    <?php if ($myRequests): ?>
      <div class="bh-card bh-card-static p-1">
        <?php foreach ($myRequests as $r): ?>
          <div class="p-3 border-bottom">
            <div class="d-flex justify-content-between align-items-start gap-2">
              <div>
                <div class="small fw-semibold"><?= e($r['book_title'] ?? $r['title_guess']) ?></div>
                <div class="tiny bh-muted" style="font-size:.78rem"><?= e(str_limit((string) $r['description'], 80)) ?></div>
              </div>
              <div class="text-end">
                <?= status_badge($r['status']) ?>
                <div class="tiny bh-muted mt-1" style="font-size:.72rem"><?= e(dt($r['created_at'], false)) ?></div>
              </div>
            </div>
          </div>
        <?php endforeach; ?>
      </div>
      <a href="<?= e(url('user/my_requests.php')) ?>" class="small d-inline-block mt-2">View all requests <i class="bi bi-arrow-right"></i></a>
    <?php else: ?>
      <div class="bh-empty py-4"><i class="bi bi-inbox"></i>No requests yet — yours will appear here.</div>
    <?php endif; ?>
  </div>
</div>

<?php require __DIR__ . '/partials/layout_bottom.php'; ?>
