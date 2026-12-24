<?php
/**
 * BookHaven - Landing page.
 */
require __DIR__ . '/includes/bootstrap.php';

$PAGE_TITLE = setting('site_name', 'BookHaven') . ' — ' . setting('site_tagline', 'Your intelligent online library');

// Public stats (safe even on a fresh install).
$statBooks = (int) db_scalar("SELECT COUNT(*) FROM " . table('books') . " WHERE status = 'available'");
$statMembers = (int) db_scalar('SELECT COUNT(*) FROM ' . table('users') . " WHERE role = 'user'");
$statFulfilled = (int) db_scalar("SELECT COUNT(*) FROM " . table('book_requests') . " WHERE status = 'approved'");

$plans = db_all(
    'SELECT * FROM ' . table('plans') . ' WHERE is_active = 1 ORDER BY sort_order ASC, price ASC'
);
$featured = db_all(
    "SELECT * FROM " . table('books') . " WHERE status = 'available'
     ORDER BY (borrow_count + search_count) DESC, id ASC LIMIT 6"
);

require __DIR__ . '/includes/site_header.php';
?>

<!-- ============================================================ HERO -->
<section class="bh-hero pt-5 pb-5 pt-md-6 pb-md-6">
  <div class="container py-4 py-md-5">
    <div class="row align-items-center g-5">
      <div class="col-lg-7">
        <span class="badge text-bg-dark border border-warning text-warning mb-3 px-3 py-2">
          <i class="bi bi-stars me-1"></i> AI-powered online library
        </span>
        <h1 class="display-4 fw-bold mb-3">Read smarter.<br>Request anything.<br><span class="text-warning">Never hit a dead end.</span></h1>
        <p class="lead mb-4">
          <?= e(setting('site_name', 'BookHaven')) ?> lets you search a growing catalog with intelligent search,
          subscribe to a reading plan, top up your wallet by local bank transfer — and when a book is missing,
          simply tell us what it is about and we add it for you.
        </p>
        <div class="d-flex flex-wrap gap-3">
          <a href="<?= e(url('register.php')) ?>" class="btn btn-warning btn-lg px-4 fw-semibold">
            Create free account <i class="bi bi-arrow-right ms-1"></i>
          </a>
          <a href="<?= e(url('login.php')) ?>" class="btn btn-outline-light btn-lg px-4">Sign in</a>
        </div>
        <div class="d-flex gap-4 mt-4 small text-white-50">
          <span><i class="bi bi-check2-circle text-warning me-1"></i>No card needed to start</span>
          <span><i class="bi bi-check2-circle text-warning me-1"></i>Bank-transfer top-ups</span>
          <span><i class="bi bi-check2-circle text-warning me-1"></i>AI librarian 24/7</span>
        </div>
      </div>
      <div class="col-lg-5 text-center d-none d-lg-block">
        <div class="bh-hero-glyph">📖</div>
      </div>
    </div>

    <div class="row g-3 mt-4 pt-2">
      <div class="col-6 col-md-3"><div class="bh-stat text-white-50"><div class="num text-warning"><?= number_format($statBooks) ?>+</div><div class="lbl text-white-50">Books available</div></div></div>
      <div class="col-6 col-md-3"><div class="bh-stat text-white-50"><div class="num text-warning"><?= number_format($statMembers) ?>+</div><div class="lbl text-white-50">Registered readers</div></div></div>
      <div class="col-6 col-md-3"><div class="bh-stat text-white-50"><div class="num text-warning"><?= count($plans) ?></div><div class="lbl text-white-50">Reading plans</div></div></div>
      <div class="col-6 col-md-3"><div class="bh-stat text-white-50"><div class="num text-warning"><?= number_format($statFulfilled) ?></div><div class="lbl text-white-50">Requests fulfilled</div></div></div>
    </div>
  </div>
</section>

<!-- ============================================================ FEATURES -->
<section class="container py-5" id="features">
  <div class="text-center mb-5">
    <span class="bh-genre-chip">Why readers choose us</span>
    <h2 class="bh-page-title display-6 mt-2">Everything an intelligent library should be</h2>
    <p class="bh-muted mx-auto" style="max-width:640px">Built as a complete, self-hosted script — procedural PHP and MySQL under the hood, a polished Bootstrap interface on top.</p>
  </div>
  <div class="row g-4">
    <div class="col-md-6 col-lg-3">
      <div class="bh-card p-4 h-100">
        <div class="fs-2 mb-2">🧠</div>
        <h3 class="h6 fw-bold">Smart AI search</h3>
        <p class="small bh-muted mb-0">Relevance-ranked results with typo tolerance, “did you mean” suggestions, synonyms and popularity signals.</p>
      </div>
    </div>
    <div class="col-md-6 col-lg-3">
      <div class="bh-card p-4 h-100">
        <div class="fs-2 mb-2">📝</div>
        <h3 class="h6 fw-bold">Request missing books</h3>
        <p class="small bh-muted mb-0">Can’t find a title? Describe what the book is about — the system instantly creates it and tracks the request to fulfilment.</p>
      </div>
    </div>
    <div class="col-md-6 col-lg-3">
      <div class="bh-card p-4 h-100">
        <div class="fs-2 mb-2">🏦</div>
        <h3 class="h6 fw-bold">Local bank top-ups</h3>
        <p class="small bh-muted mb-0">Fund your wallet with a bank transfer and submit the reference. An admin verifies it and your wallet is credited.</p>
      </div>
    </div>
    <div class="col-md-6 col-lg-3">
      <div class="bh-card p-4 h-100">
        <div class="fs-2 mb-2">✨</div>
        <h3 class="h6 fw-bold">Personalised for you</h3>
        <p class="small bh-muted mb-0">Recommendations from your searches and borrows, trending topics, and an AI librarian you can chat with any time.</p>
      </div>
    </div>
  </div>
</section>

<!-- ============================================================ FEATURED -->
<section class="container pb-5">
  <div class="d-flex justify-content-between align-items-end mb-3">
    <div>
      <span class="bh-genre-chip">In the catalog</span>
      <h2 class="bh-page-title h2 mt-2 mb-0">Featured &amp; trending books</h2>
    </div>
    <a href="<?= e(url('login.php')) ?>" class="btn btn-outline-primary btn-sm">Browse all <i class="bi bi-arrow-right"></i></a>
  </div>
  <div class="row g-4">
    <?php foreach ($featured as $book): ?>
      <div class="col-6 col-md-4 col-lg-2">
        <div class="bh-card h-100 overflow-hidden">
          <div class="bh-book-cover"><?= $book['cover_path'] && is_file(APP_ROOT . '/uploads/covers/' . $book['cover_path'])
              ? '<img src="' . e(url('uploads/covers/' . $book['cover_path'])) . '" alt="' . e($book['title']) . '">'
              : '📕' ?></div>
          <div class="p-3">
            <div class="small fw-semibold text-truncate" title="<?= e($book['title']) ?>"><?= e($book['title']) ?></div>
            <div class="small bh-muted text-truncate"><?= e($book['author']) ?></div>
            <div class="d-flex justify-content-between align-items-center mt-2">
              <span class="bh-genre-chip"><?= e($book['genre']) ?></span>
              <span class="small bh-muted"><i class="bi bi-heart-fill text-danger"></i> <?= (int) $book['borrow_count'] ?></span>
            </div>
          </div>
        </div>
      </div>
    <?php endforeach; ?>
    <?php if (!$featured): ?>
      <div class="col-12"><div class="bh-empty"><i class="bi bi-books"></i>The catalog is being stocked — check back soon.</div></div>
    <?php endif; ?>
  </div>
</section>

<!-- ============================================================ HOW IT WORKS -->
<section class="py-5" style="background:#fff;border-top:1px solid rgba(15,23,42,.06);border-bottom:1px solid rgba(15,23,42,.06)">
  <div class="container">
    <div class="text-center mb-5">
      <span class="bh-genre-chip">How it works</span>
      <h2 class="bh-page-title display-6 mt-2">From sign-up to your next great read</h2>
    </div>
    <div class="row g-4 text-center">
      <div class="col-md-3">
        <div class="mx-auto mb-3 d-flex align-items-center justify-content-center rounded-circle text-white fw-bold" style="width:52px;height:52px;background:var(--bh-violet)">1</div>
        <h3 class="h6 fw-bold">Register</h3>
        <p class="small bh-muted">Create your free account and get a wallet, plan and personalised shelf instantly.</p>
      </div>
      <div class="col-md-3">
        <div class="mx-auto mb-3 d-flex align-items-center justify-content-center rounded-circle text-white fw-bold" style="width:52px;height:52px;background:var(--bh-violet)">2</div>
        <h3 class="h6 fw-bold">Subscribe</h3>
        <p class="small bh-muted">Pick a plan and pay from your wallet — top it up first with a simple local bank transfer.</p>
      </div>
      <div class="col-md-3">
        <div class="mx-auto mb-3 d-flex align-items-center justify-content-center rounded-circle text-white fw-bold" style="width:52px;height:52px;background:var(--bh-violet)">3</div>
        <h3 class="h6 fw-bold">Search</h3>
        <p class="small bh-muted">Use AI-powered search across the catalog. Missing something? Describe the book and request it.</p>
      </div>
      <div class="col-md-3">
        <div class="mx-auto mb-3 d-flex align-items-center justify-content-center rounded-circle text-white fw-bold" style="width:52px;height:52px;background:var(--bh-violet)">4</div>
        <h3 class="h6 fw-bold">Read &amp; enjoy</h3>
        <p class="small bh-muted">Borrow titles, get recommendations, and watch your requested books arrive in the library.</p>
      </div>
    </div>
  </div>
</section>

<!-- ============================================================ PRICING -->
<section class="container py-5" id="pricing">
  <div class="text-center mb-5">
    <span class="bh-genre-chip">Plans</span>
    <h2 class="bh-page-title display-6 mt-2">Simple, wallet-friendly pricing</h2>
    <p class="bh-muted">Prices in <?= e(setting('currency_code', 'NGN')) ?> · Pay by local bank transfer, then subscribe from your wallet.</p>
  </div>
  <div class="row g-4 justify-content-center">
    <?php foreach ($plans as $i => $plan): ?>
      <?php $featuredPlan = (int) $plan['price'] > 0 && $i === 1; ?>
      <div class="col-md-6 col-lg-3">
        <div class="bh-card p-4 h-100 position-relative <?= $featuredPlan ? 'bh-plan-featured' : '' ?>">
          <?php if ($featuredPlan): ?><span class="bh-plan-flag">Most popular</span><?php endif; ?>
          <h3 class="h5 fw-bold"><?= e($plan['name']) ?></h3>
          <div class="bh-price mt-2"><?= (float) $plan['price'] > 0 ? e(money($plan['price'])) : 'Free' ?>
            <small>/ <?= (int) $plan['duration_days'] > 0 ? (int) $plan['duration_days'] . ' days' : 'lifetime' ?></small>
          </div>
          <p class="small bh-muted mt-2"><?= e($plan['description'] ?? '') ?></p>
          <ul class="bh-feature-list mt-3 mb-4">
            <?php foreach (array_filter(array_map('trim', explode("\n", (string) $plan['features']))) as $feat): ?>
              <li><i class="bi bi-check2-circle"></i><?= e($feat) ?></li>
            <?php endforeach; ?>
          </ul>
          <a href="<?= e(url('register.php')) ?>" class="btn <?= $featuredPlan ? 'btn-warning' : 'btn-outline-primary' ?> w-100 fw-semibold">Get started</a>
        </div>
      </div>
    <?php endforeach; ?>
  </div>
</section>

<!-- ============================================================ CTA -->
<section class="container pb-5">
  <div class="bh-card-static p-5 text-center text-white" style="background:linear-gradient(120deg,#4f46e5,#7c3aed 60%,#db2777);border-radius:20px">
    <h2 class="fw-bold mb-2">Ready to build your intelligent library?</h2>
    <p class="mb-4 opacity-75">Join readers who search smarter, request freely and never pay for a book twice.</p>
    <a href="<?= e(url('register.php')) ?>" class="btn btn-light btn-lg px-5 fw-semibold">Create your free account</a>
  </div>
</section>

<?php require __DIR__ . '/includes/site_footer.php'; ?>
