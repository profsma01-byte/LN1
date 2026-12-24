<?php
/**
 * BookHaven - public/member site header.
 * Variables: $PAGE_TITLE (string), optional $PAGE_SUB (string)
 */
$PAGE_TITLE = $PAGE_TITLE ?? setting('site_name', 'BookHaven');
$bhUser = current_user();
$bhUnread = 0;
if ($bhUser) {
    $bhUnread = (int) db_scalar(
        'SELECT COUNT(*) FROM ' . table('notifications') . ' WHERE user_id = ? AND is_read = 0',
        [(int) $bhUser['id']]
    );
}
$bhFlashes = pull_flashes();
$bhHere = basename($_SERVER['SCRIPT_NAME'] ?? '');
?>
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title><?= e($PAGE_TITLE) ?></title>
<meta name="description" content="<?= e($PAGE_SUB ?? setting('site_tagline', 'Your intelligent online library')) ?>">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'><text y='14' font-size='14'>📚</text></svg>">
<link rel="stylesheet" href="<?= e(asset('css/bootstrap.min.css')) ?>">
<link rel="stylesheet" href="<?= e(asset('css/bootstrap-icons.css')) ?>">
<link rel="stylesheet" href="<?= e(asset('css/theme.css')) ?>">
</head>
<body>

<nav class="navbar navbar-expand-lg navbar-bh sticky-top shadow">
  <div class="container">
    <a class="navbar-brand d-flex align-items-center gap-2 bh-brand" href="<?= e(url('index.php')) ?>">
      <i class="bi bi-book-half fs-4 text-warning"></i>
      <?= e(setting('site_name', 'BookHaven')) ?>
    </a>
    <button class="navbar-toggler border-0 text-white" type="button" data-bs-toggle="collapse" data-bs-target="#bhNav" aria-label="Toggle navigation">
      <i class="bi bi-list fs-3"></i>
    </button>
    <div class="collapse navbar-collapse" id="bhNav">
      <ul class="navbar-nav me-auto">
        <li class="nav-item"><a class="nav-link <?= $bhHere === 'index.php' ? 'active' : '' ?>" href="<?= e(url('index.php')) ?>">Home</a></li>
        <?php if ($bhUser): ?>
          <li class="nav-item"><a class="nav-link <?= in_array($bhHere, ['index.php'], true) && basename(dirname($_SERVER['SCRIPT_NAME'] ?? '')) === 'user' ? 'active' : '' ?>" href="<?= e(url('user/index.php')) ?>">Dashboard</a></li>
          <li class="nav-item"><a class="nav-link <?= $bhHere === 'search.php' ? 'active' : '' ?>" href="<?= e(url('user/search.php')) ?>">Search</a></li>
          <li class="nav-item"><a class="nav-link <?= $bhHere === 'plans.php' ? 'active' : '' ?>" href="<?= e(url('user/plans.php')) ?>">Plans</a></li>
        <?php else: ?>
          <li class="nav-item"><a class="nav-link" href="<?= e(url('index.php')) ?>#features">Features</a></li>
          <li class="nav-item"><a class="nav-link" href="<?= e(url('index.php')) ?>#pricing">Pricing</a></li>
        <?php endif; ?>
      </ul>
      <ul class="navbar-nav align-items-lg-center gap-lg-2">
        <?php if ($bhUser): ?>
          <li class="nav-item">
            <a class="nav-link position-relative" href="<?= e(url('user/notifications.php')) ?>" title="Notifications">
              <i class="bi bi-bell"></i>
              <?php if ($bhUnread > 0): ?>
                <span class="position-absolute top-0 start-100 translate-middle badge rounded-pill bg-danger" style="font-size:.62rem">
                  <?= $bhUnread > 99 ? '99+' : $bhUnread ?>
                </span>
              <?php endif; ?>
            </a>
          </li>
          <li class="nav-item dropdown">
            <a class="nav-link dropdown-toggle d-flex align-items-center gap-2 text-white" href="#" data-bs-toggle="dropdown" role="button">
              <span class="bh-avatar" style="width:32px;height:32px;font-size:.75rem"><?= e(initials($bhUser['name'])) ?></span>
              <span class="d-none d-lg-inline"><?= e(str_limit(explode(' ', $bhUser['name'])[0], 12)) ?></span>
            </a>
            <ul class="dropdown-menu dropdown-menu-end">
              <li><span class="dropdown-item-text small text-muted"><?= e($bhUser['email']) ?></span></li>
              <li><hr class="dropdown-divider"></li>
              <li><a class="dropdown-item" href="<?= e(url('user/index.php')) ?>"><i class="bi bi-speedometer2 me-2"></i>Dashboard</a></li>
              <li><a class="dropdown-item" href="<?= e(url('user/wallet.php')) ?>"><i class="bi bi-wallet2 me-2"></i>Wallet</a></li>
              <li><a class="dropdown-item" href="<?= e(url('user/history.php')) ?>"><i class="bi bi-clock-history me-2"></i>History</a></li>
              <li><a class="dropdown-item" href="<?= e(url('user/profile.php')) ?>"><i class="bi bi-person me-2"></i>Profile</a></li>
              <?php if (($bhUser['role'] ?? '') === 'admin'): ?>
                <li><hr class="dropdown-divider"></li>
                <li><a class="dropdown-item" href="<?= e(url('admin/index.php')) ?>"><i class="bi bi-shield-lock me-2"></i>Admin dashboard</a></li>
              <?php endif; ?>
              <li><hr class="dropdown-divider"></li>
              <li><a class="dropdown-item text-danger" href="<?= e(url('logout.php')) ?>"><i class="bi bi-box-arrow-right me-2"></i>Sign out</a></li>
            </ul>
          </li>
        <?php else: ?>
          <li class="nav-item"><a class="nav-link text-white" href="<?= e(url('login.php')) ?>">Sign in</a></li>
          <li class="nav-item"><a class="btn btn-warning btn-sm px-3 fw-semibold" href="<?= e(url('register.php')) ?>">Get started</a></li>
        <?php endif; ?>
      </ul>
    </div>
  </div>
</nav>

<?php if ($bhFlashes): ?>
<div class="container bh-flash mt-3">
  <?php foreach ($bhFlashes as $f): ?>
    <div class="alert alert-<?= e($f['type']) ?> alert-dismissible fade show" role="alert">
      <?= e($f['message']) ?>
      <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
    </div>
  <?php endforeach; ?>
</div>
<?php endif; ?>
