<?php /** BookHaven - site footer (closes <body></html>) */ ?>
<footer class="bh-footer mt-5">
  <div class="container py-5">
    <div class="row g-4">
      <div class="col-md-4">
        <div class="bh-brand fs-5 text-white mb-2"><i class="bi bi-book-half text-warning me-2"></i><?= e(setting('site_name', 'BookHaven')) ?></div>
        <p class="small mb-2"><?= e(setting('site_tagline', 'Your intelligent online library')) ?></p>
        <p class="small mb-0">AI-powered search, smart recommendations and an ever-growing catalog chosen by readers like you.</p>
      </div>
      <div class="col-md-3 col-6">
        <div class="fw-semibold text-white mb-2">Library</div>
        <ul class="list-unstyled small d-grid gap-1 mb-0">
          <li><a href="<?= e(url('index.php')) ?>">Home</a></li>
          <li><a href="<?= e(url('index.php')) ?>#pricing">Plans &amp; pricing</a></li>
          <li><a href="<?= e(url('login.php')) ?>">Sign in</a></li>
          <li><a href="<?= e(url('register.php')) ?>">Create account</a></li>
        </ul>
      </div>
      <div class="col-md-3 col-6">
        <div class="fw-semibold text-white mb-2">Members</div>
        <ul class="list-unstyled small d-grid gap-1 mb-0">
          <li><a href="<?= e(url('user/search.php')) ?>">Search the catalog</a></li>
          <li><a href="<?= e(url('user/request.php')) ?>">Request a book</a></li>
          <li><a href="<?= e(url('user/wallet.php')) ?>">Wallet &amp; top-up</a></li>
          <li><a href="<?= e(url('user/assistant.php')) ?>">AI librarian</a></li>
        </ul>
      </div>
      <div class="col-md-2">
        <div class="fw-semibold text-white mb-2">Contact</div>
        <p class="small mb-0">
          <i class="bi bi-envelope me-1"></i><?= e(setting('support_email', '')) ?><br>
          <i class="bi bi-geo-alt me-1"></i>Online, everywhere
        </p>
      </div>
    </div>
    <hr class="border-secondary my-4">
    <div class="d-flex flex-column flex-sm-row justify-content-between small">
      <span>&copy; <?= date('Y') ?> <?= e(setting('site_name', 'BookHaven')) ?>. All rights reserved.</span>
      <span>Powered by BookHaven · AI library engine</span>
    </div>
  </div>
</footer>

<script src="<?= e(asset('js/bootstrap.bundle.min.js')) ?>"></script>
<script src="<?= e(asset('js/app.js')) ?>"></script>
</body>
</html>
