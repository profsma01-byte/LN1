<?php
/**
 * BookHaven - AI-powered book search.
 * Zero results -> prominent "request this book" flow.
 */
require __DIR__ . '/../includes/bootstrap.php';
require_login();

$user = current_user();
$PAGE_TITLE = 'Search books — ' . setting('site_name', 'BookHaven');
$BH_ACTIVE = 'search';

$query = get('q');
$genreFilter = get('genre');
$sortBy = get('sort', 'relevance');

$genres = array_column(
    db_all('SELECT DISTINCT genre FROM ' . table('books') . " WHERE status IN ('available','requested') ORDER BY genre"),
    'genre'
);

$searchLimitHit = false;
$result = null;
$historyId = 0;

if ($query !== '') {
    if (!can_search($user)) {
        $searchLimitHit = true;
    } else {
        $opts = ['limit' => 60, 'user_id' => (int) $user['id']];
        if ($genreFilter !== '' && in_array($genreFilter, $genres, true)) {
            $opts['genres'] = [$genreFilter];
        }
        $result = ai_search_books($query, $opts);

        // Persist to search history (powers AI trending + personalisation).
        $historyId = (int) db_insert(
            'INSERT INTO ' . table('search_history') . ' (user_id, query, results_count) VALUES (?,?,?)',
            [(int) $user['id'], mb_substr($query, 0, 250), $result['total']]
        );
        log_activity('search', 'search', $historyId, 'Searched "' . $query . '" (' . $result['total'] . ' results)');

        if ($sortBy === 'title') {
            usort($result['books'], fn($a, $b) => strcmp($a['title'], $b['title']));
        } elseif ($sortBy === 'popular') {
            usort($result['books'], fn($a, $b) => ((int) $b['borrow_count']) <=> ((int) $a['borrow_count']));
        }
    }
}

$trending = ai_trending_searches(8);

require __DIR__ . '/partials/layout_top.php';
?>

<div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-4">
  <div>
    <h1 class="h3 bh-page-title mb-1">Search the library</h1>
    <p class="bh-muted mb-0">Intelligent ranking with typo tolerance, synonyms and popularity signals</p>
  </div>
  <span class="badge text-bg-light border">
    <?= (int) ($user['max_searches_day'] ?? 0) > 0
        ? 'Searches today: ' . searches_used_today((int) $user['id']) . ' / ' . (int) $user['max_searches_day']
        : 'Unlimited searches on your plan' ?>
  </span>
</div>

<!-- Search box -->
<div class="bh-card bh-card-static p-3 p-md-4 mb-4">
  <form method="get" action="<?= e(url('user/search.php')) ?>" id="bhSearchForm">
    <div class="row g-2">
      <div class="col-lg-6">
        <div class="input-group input-group-lg">
          <span class="input-group-text bg-light border-end-0"><i class="bi bi-search"></i></span>
          <input class="form-control border-start-0" type="search" name="q" id="bhQuery"
                 value="<?= e($query) ?>" placeholder="Try: python for beginners, African history, The Art of War…"
                 autocomplete="off" list="bhSuggestions" autofocus>
          <datalist id="bhSuggestions"></datalist>
        </div>
      </div>
      <div class="col-6 col-lg-3">
        <select class="form-select form-select-lg" name="genre">
          <option value="">All genres</option>
          <?php foreach ($genres as $g): ?>
            <option value="<?= e($g) ?>" <?= $genreFilter === $g ? 'selected' : '' ?>><?= e($g) ?></option>
          <?php endforeach; ?>
        </select>
      </div>
      <div class="col-6 col-lg-2">
        <select class="form-select form-select-lg" name="sort">
          <option value="relevance" <?= $sortBy === 'relevance' ? 'selected' : '' ?>>Relevance</option>
          <option value="popular" <?= $sortBy === 'popular' ? 'selected' : '' ?>>Most read</option>
          <option value="title" <?= $sortBy === 'title' ? 'selected' : '' ?>>Title A–Z</option>
        </select>
      </div>
      <div class="col-lg-1 d-grid">
        <button class="btn btn-primary btn-lg" type="submit"><i class="bi bi-arrow-right"></i></button>
      </div>
    </div>
  </form>

  <?php if ($trending): ?>
    <div class="d-flex flex-wrap align-items-center gap-2 mt-3 small">
      <span class="bh-muted fw-semibold">Trending:</span>
      <?php foreach ($trending as $t): ?>
        <a class="btn btn-sm btn-outline-secondary rounded-pill" href="<?= e(url('user/search.php?q=' . rawurlencode($t['query']))) ?>">
          <?= e($t['query']) ?> <span class="badge text-bg-secondary"><?= (int) $t['c'] ?></span>
        </a>
      <?php endforeach; ?>
    </div>
  <?php endif; ?>
</div>

<?php if ($searchLimitHit): ?>
  <!-- Plan limit reached -->
  <div class="bh-card p-4 p-md-5 text-center bh-card-static">
    <div class="display-5">⏳</div>
    <h2 class="h4 fw-bold mt-2">Daily search limit reached</h2>
    <p class="bh-muted">Your plan allows <strong><?= (int) $user['max_searches_day'] ?></strong> searches per day.
      Upgrade for unlimited smart search — or come back tomorrow.</p>
    <div class="d-flex gap-2 justify-content-center">
      <a href="<?= e(url('user/plans.php')) ?>" class="btn btn-primary">Upgrade plan</a>
      <a href="<?= e(url('user/assistant.php')) ?>" class="btn btn-outline-primary">Ask the AI librarian instead</a>
    </div>
  </div>

<?php elseif ($result !== null && $result['total'] === 0): ?>
  <!-- ============ ZERO RESULTS -> REQUEST FLOW (core feature) ============ -->
  <div class="bh-card p-4 p-md-5 bh-card-static border-0" style="background:linear-gradient(135deg,#fff7ed,#fef3c7)">
    <div class="row align-items-center g-4">
      <div class="col-md-7">
        <span class="badge text-bg-warning mb-2">Not in the library yet</span>
        <h2 class="h4 fw-bold mb-2">We could not find “<?= e($query) ?>”</h2>
        <p class="mb-2">Do not stop here — tell us <strong>what the book is all about</strong> and our system will
          instantly create it in the catalog, save it to your search history, and send it to our librarians for fulfilment.</p>
        <?php if ($result['did_you_mean']): ?>
          <p class="mb-2 small">Did you mean
            <a class="fw-bold" href="<?= e(url('user/search.php?q=' . rawurlencode($result['did_you_mean']))) ?> “<?= e($result['did_you_mean']) ?>”</a>?
          </p>
        <?php endif; ?>
        <div class="d-flex flex-wrap gap-2 mt-3">
          <a class="btn btn-warning fw-semibold"
             href="<?= e(url('user/request.php?q=' . rawurlencode($query))) ?>">
            <i class="bi bi-file-earmark-plus me-1"></i>Request this book
          </a>
          <button class="btn btn-outline-dark" type="button" data-bs-toggle="collapse" data-bs-target="#bhOtherSearches">
            Try other keywords
          </button>
        </div>
      </div>
      <div class="col-md-5 text-center d-none d-md-block">
        <div style="font-size:5rem">📚❓</div>
      </div>
    </div>

    <div class="collapse mt-4" id="bhOtherSearches">
      <div class="row g-2">
        <?php foreach (array_slice($result['tokens'] ?: [$query], 0, 5) as $tok): ?>
          <div class="col-auto">
            <a class="btn btn-sm btn-dark rounded-pill" href="<?= e(url('user/search.php?q=' . rawurlencode($tok))) ?>"><?= e($tok) ?></a>
          </div>
        <?php endforeach; ?>
      </div>
    </div>
  </div>

<?php elseif ($result !== null): ?>
  <!-- ============ RESULTS ============ -->
  <div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-3">
    <div class="small bh-muted">
      <strong class="text-dark"><?= $result['total'] ?></strong> result<?= $result['total'] === 1 ? '' : 's' ?>
      for “<strong class="text-dark"><?= e($query) ?></strong>”
      <?php if ($genreFilter !== ''): ?> in <?= e($genreFilter) ?><?php endif; ?>
    </div>
    <?php if ($result['did_you_mean']): ?>
      <div class="small">Did you mean
        <a href="<?= e(url('user/search.php?q=' . rawurlencode($result['did_you_mean']))) ?>" class="fw-bold">
          <?= e($result['did_you_mean']) ?></a>?</div>
    <?php endif; ?>
  </div>

  <div class="row g-3">
    <?php foreach ($result['books'] as $book): ?>
      <div class="col-sm-6 col-xl-4">
        <div class="bh-card h-100 d-flex flex-column overflow-hidden">
          <div class="bh-book-cover" style="aspect-ratio:16/9;border-radius:0">
            <?= $book['cover_path'] && is_file(APP_ROOT . '/uploads/covers/' . $book['cover_path'])
                ? '<img src="' . e(url('uploads/covers/' . $book['cover_path'])) . '" alt="">' : '📕' ?>
          </div>
          <div class="p-3 d-flex flex-column flex-grow-1">
            <div class="d-flex justify-content-between align-items-start gap-2">
              <h3 class="h6 fw-bold mb-1"><?= e($book['title']) ?></h3>
              <?= status_badge($book['status']) ?>
            </div>
            <div class="small bh-muted mb-2"><?= e($book['author'] ?: 'Unknown author') ?>
              <?= $book['year_published'] ? ' · ' . (int) $book['year_published'] : '' ?></div>
            <span class="bh-genre-chip align-self-start"><?= e($book['genre']) ?></span>
            <p class="small bh-muted mt-2 mb-3 flex-grow-1"><?= e(str_limit((string) $book['description'], 110)) ?></p>
            <div class="d-flex justify-content-between align-items-center">
              <span class="small bh-muted"><i class="bi bi-people-fill"></i> <?= (int) $book['borrow_count'] ?></span>
              <a href="<?= e(url('user/book.php?id=' . (int) $book['id'] . '&from=' . rawurlencode($query))) ?>"
                 class="btn btn-sm btn-primary">View details</a>
            </div>
          </div>
        </div>
      </div>
    <?php endforeach; ?>
  </div>

  <!-- Always offer the request path for partial misses -->
  <div class="bh-card bh-card-static p-3 p-md-4 mt-4 d-flex flex-wrap justify-content-between align-items-center gap-3">
    <div class="small">
      <i class="bi bi-lightbulb text-warning me-1"></i>
      Missing a title? Describe it and the library grows with your request.
    </div>
    <a href="<?= e(url('user/request.php?q=' . rawurlencode($query))) ?>" class="btn btn-outline-warning btn-sm">
      Request another book
    </a>
  </div>

<?php else: ?>
  <!-- ============ IDLE STATE ============ -->
  <div class="bh-empty">
    <i class="bi bi-search"></i>
    <h2 class="h5 fw-bold mb-2">What would you like to read?</h2>
    <p class="mb-3">Search by title, author, topic or ISBN. If the book is not here yet, request it in seconds.</p>
    <div class="d-flex flex-wrap gap-2 justify-content-center">
      <?php foreach (array_slice($trending, 0, 6) as $t): ?>
        <a class="btn btn-sm btn-outline-secondary rounded-pill" href="<?= e(url('user/search.php?q=' . rawurlencode($t['query']))) ?>"><?= e($t['query']) ?></a>
      <?php endforeach; ?>
      <?php if (!$trending): ?>
        <a class="btn btn-sm btn-outline-secondary rounded-pill" href="<?= e(url('user/search.php?q=philosophy')) ?>">philosophy</a>
        <a class="btn btn-sm btn-outline-secondary rounded-pill" href="<?= e(url('user/search.php?q=finance')) ?>">finance</a>
        <a class="btn btn-sm btn-outline-secondary rounded-pill" href="<?= e(url('user/search.php?q=mystery')) ?>">mystery</a>
      <?php endif; ?>
    </div>
  </div>
<?php endif; ?>

<script>
// Live suggestions from the AI suggest endpoint.
(function () {
  var input = document.getElementById('bhQuery');
  var list = document.getElementById('bhSuggestions');
  if (!input || !list) return;
  var t;
  input.addEventListener('input', function () {
    clearTimeout(t);
    var q = input.value.trim();
    if (q.length < 2) { list.innerHTML = ''; return; }
    t = setTimeout(function () {
      fetch('<?= e(url('api/suggest.php')) ?>?q=' + encodeURIComponent(q))
        .then(function (r) { return r.json(); })
        .then(function (data) {
          list.innerHTML = '';
          (data.items || []).forEach(function (item) {
            var opt = document.createElement('option');
            opt.value = item;
            list.appendChild(opt);
          });
        })
        .catch(function () {});
    }, 250);
  });
})();
</script>

<?php require __DIR__ . '/partials/layout_bottom.php'; ?>
