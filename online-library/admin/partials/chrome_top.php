<?php
/**
 * BookHaven - admin layout top.
 * Variables: $PAGE_TITLE, $BH_ACTIVE
 */
$BH_ACTIVE = $BH_ACTIVE ?? '';
$bhAdmin = current_user();
$bhPendingTopups = (int) db_scalar("SELECT COUNT(*) FROM " . table('topup_requests') . " WHERE status = 'pending'");
$bhPendingRequests = (int) db_scalar("SELECT COUNT(*) FROM " . table('book_requests') . " WHERE status = 'pending'");
require APP_ROOT . '/includes/site_header.php';
?>
<div class="bh-admin">
  <div class="container-fluid py-3 py-md-4">
    <div class="row g-3">

      <!-- Sidebar -->
      <aside class="col-lg-3 col-xl-2">
        <div class="bh-admin-side rounded-4 p-2 mb-3 mb-lg-0">
          <div class="d-flex align-items-center gap-2 px-2 py-3 mb-1">
            <span class="bh-avatar" style="width:38px;height:38px;font-size:.85rem"><?= e(initials($bhAdmin['name'])) ?></span>
            <div class="text-white">
              <div class="small fw-bold text-truncate" style="max-width:150px"><?= e($bhAdmin['name']) ?></div>
              <div style="font-size:.7rem;color:rgba(255,255,255,.55)">Administrator</div>
            </div>
          </div>
          <div class="side-section">Overview</div>
          <a class="bh-side-link <?= $BH_ACTIVE === 'dashboard' ? 'active' : '' ?>" href="<?= e(url('admin/index.php')) ?>">
            <i class="bi bi-speedometer2"></i>Dashboard</a>

          <div class="side-section">Management</div>
          <a class="bh-side-link <?= $BH_ACTIVE === 'users' ? 'active' : '' ?>" href="<?= e(url('admin/users.php')) ?>">
            <i class="bi bi-people"></i>Users</a>
          <a class="bh-side-link <?= $BH_ACTIVE === 'plans' ? 'active' : '' ?>" href="<?= e(url('admin/plans.php')) ?>">
            <i class="bi bi-gem"></i>Plans</a>
          <a class="bh-side-link <?= $BH_ACTIVE === 'books' ? 'active' : '' ?>" href="<?= e(url('admin/books.php')) ?>">
            <i class="bi bi-bookshelf"></i>Books</a>
          <a class="bh-side-link <?= $BH_ACTIVE === 'requests' ? 'active' : '' ?>" href="<?= e(url('admin/requests.php')) ?>">
            <i class="bi bi-file-earmark-plus"></i>Book requests
            <?php if ($bhPendingRequests): ?><span class="badge text-bg-danger ms-auto"><?= $bhPendingRequests ?></span><?php endif; ?></a>
          <a class="bh-side-link <?= $BH_ACTIVE === 'topups' ? 'active' : '' ?>" href="<?= e(url('admin/topups.php')) ?>">
            <i class="bi bi-cash-coin"></i>Top-ups
            <?php if ($bhPendingTopups): ?><span class="badge text-bg-warning ms-auto"><?= $bhPendingTopups ?></span><?php endif; ?></a>
          <a class="bh-side-link <?= $BH_ACTIVE === 'subscriptions' ? 'active' : '' ?>" href="<?= e(url('admin/subscriptions.php')) ?>">
            <i class="bi bi-arrow-repeat"></i>Subscriptions</a>

          <div class="side-section">System</div>
          <a class="bh-side-link <?= $BH_ACTIVE === 'activities' ? 'active' : '' ?>" href="<?= e(url('admin/activities.php')) ?>">
            <i class="bi bi-activity"></i>Activity log</a>
          <a class="bh-side-link <?= $BH_ACTIVE === 'settings' ? 'active' : '' ?>" href="<?= e(url('admin/settings.php')) ?>">
            <i class="bi bi-sliders"></i>Settings</a>
          <a class="bh-side-link <?= $BH_ACTIVE === 'profile' ? 'active' : '' ?>" href="<?= e(url('admin/profile.php')) ?>">
            <i class="bi bi-person-gear"></i>My account</a>

          <hr class="border-secondary mx-2 my-2">
          <a class="bh-side-link" href="<?= e(url('index.php')) ?>" target="_blank" rel="noopener">
            <i class="bi bi-box-arrow-up-right"></i>View site</a>
          <a class="bh-side-link text-danger-emphasis" href="<?= e(url('logout.php')) ?>">
            <i class="bi bi-box-arrow-right"></i>Sign out</a>
        </div>
      </aside>

      <main class="col-lg-9 col-xl-10">
