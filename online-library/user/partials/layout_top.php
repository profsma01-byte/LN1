<?php
/**
 * BookHaven - member area layout top.
 * Variables: $PAGE_TITLE, $BH_ACTIVE (sidebar key)
 */
$BH_ACTIVE = $BH_ACTIVE ?? '';
$bhNavItems = [
    'dashboard' => ['user/index.php', 'bi-speedometer2', 'Dashboard'],
    'search'    => ['user/search.php', 'bi-search', 'Search books'],
    'request'   => ['user/request.php', 'bi-file-earmark-plus', 'Request a book'],
    'requests'  => ['user/my_requests.php', 'bi-hourglass-split', 'My requests'],
    'browse'    => ['user/book.php', 'bi-book', 'Featured read'],
    'wallet'    => ['user/wallet.php', 'bi-wallet2', 'Wallet'],
    'plans'     => ['user/plans.php', 'bi-gem', 'Plans'],
    'assistant' => ['user/assistant.php', 'bi-robot', 'AI librarian'],
    'history'   => ['user/history.php', 'bi-clock-history', 'History'],
    'notifications' => ['user/notifications.php', 'bi-bell', 'Notifications'],
    'profile'   => ['user/profile.php', 'bi-person-gear', 'Profile'],
];
require APP_ROOT . '/includes/site_header.php';
?>
<div class="container-fluid py-4">
  <div class="row g-4">

    <!-- Desktop sidebar -->
    <aside class="col-lg-3 col-xl-2 d-none d-lg-block">
      <div class="bh-card bh-card-static p-2 position-sticky" style="top:84px">
        <?php foreach ($bhNavItems as $key => [$href, $icon, $label]): ?>
          <a class="bh-side-link <?= $BH_ACTIVE === $key ? 'active' : '' ?>" href="<?= e(url($href)) ?>">
            <i class="bi <?= e($icon) ?>"></i><?= e($label) ?>
          </a>
        <?php endforeach; ?>
      </div>
    </aside>

    <!-- Mobile nav chips -->
    <div class="col-12 d-lg-none">
      <div class="d-flex flex-wrap gap-1">
        <?php foreach ($bhNavItems as $key => [$href, $icon, $label]): ?>
          <a class="btn btn-sm <?= $BH_ACTIVE === $key ? 'btn-primary' : 'btn-outline-secondary' ?> rounded-pill"
             href="<?= e(url($href)) ?>"><i class="bi <?= e($icon) ?> me-1"></i><?= e($label) ?></a>
        <?php endforeach; ?>
      </div>
    </div>

    <main class="col-lg-9 col-xl-10">
