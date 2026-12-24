<?php
/**
 * BookHaven - Admin: own account (name, email, password).
 */
require __DIR__ . '/../includes/bootstrap.php';
require_admin();

$admin = current_user();
$uid = (int) $admin['id'];
$PAGE_TITLE = 'My account — Admin · ' . setting('site_name', 'BookHaven');
$BH_ACTIVE = 'profile';

if (is_post()) {
    verify_csrf();
    $action = post('action');

    if ($action === 'details') {
        $name = post('name');
        $email = strtolower(post('email'));
        if (mb_strlen($name) < 2 || !is_email($email)) {
            flash('danger', 'Please provide a valid name and email.');
        } elseif (db_scalar('SELECT id FROM ' . table('users') . ' WHERE email = ? AND id <> ?', [$email, $uid])) {
            flash('danger', 'That email is already in use.');
        } else {
            db_exec('UPDATE ' . table('users') . ' SET name = ?, email = ? WHERE id = ?', [$name, $email, $uid]);
            log_activity('profile_update', 'user', $uid, 'Admin updated own profile');
            flash('success', 'Account details updated.');
        }
        redirect('admin/profile.php');
    }

    if ($action === 'password') {
        if (!password_verify(post('current_password'), $admin['password'])) {
            flash('danger', 'Current password is incorrect.');
        } elseif (strlen(post('new_password')) < 8) {
            flash('danger', 'New password must be at least 8 characters.');
        } elseif (post('new_password') !== post('confirm_password')) {
            flash('danger', 'New passwords do not match.');
        } else {
            $hash = password_hash(post('new_password'), PASSWORD_DEFAULT);
            db_exec('UPDATE ' . table('users') . ' SET password = ?, reset_token = NULL WHERE id = ?', [$hash, $uid]);
            log_activity('password_change', 'user', $uid, 'Admin changed own password');
            flash('success', 'Password changed.');
        }
        redirect('admin/profile.php');
    }
}

require __DIR__ . '/partials/chrome_top.php';
?>

<div class="mb-4">
  <h1 class="h3 bh-page-title mb-1">My account</h1>
  <p class="bh-muted mb-0">Administrator profile and security</p>
</div>

<div class="row g-4">
  <div class="col-lg-6">
    <div class="bh-card bh-card-static p-4">
      <div class="d-flex align-items-center gap-3 mb-4">
        <span class="bh-avatar" style="width:60px;height:60px;font-size:1.2rem"><?= e(initials($admin['name'])) ?></span>
        <div>
          <div class="fw-bold fs-5"><?= e($admin['name']) ?></div>
          <div class="small bh-muted"><?= e($admin['email']) ?></div>
          <span class="badge text-bg-dark mt-1">administrator</span>
        </div>
      </div>
      <form method="post">
        <?= csrf_field() ?>
        <input type="hidden" name="action" value="details">
        <div class="row g-3">
          <div class="col-sm-6">
            <label class="form-label small fw-semibold">Full name</label>
            <input class="form-control" name="name" value="<?= e($admin['name']) ?>" required>
          </div>
          <div class="col-sm-6">
            <label class="form-label small fw-semibold">Email</label>
            <input class="form-control" type="email" name="email" value="<?= e($admin['email']) ?>" required>
          </div>
          <div class="col-12">
            <button class="btn btn-primary fw-semibold">Save details</button>
          </div>
        </div>
      </form>
    </div>
  </div>
  <div class="col-lg-6">
    <div class="bh-card bh-card-static p-4">
      <h2 class="h6 fw-bold mb-3">Change password</h2>
      <form method="post">
        <?= csrf_field() ?>
        <input type="hidden" name="action" value="password">
        <div class="mb-3">
          <label class="form-label small fw-semibold">Current password</label>
          <input class="form-control" type="password" name="current_password" required>
        </div>
        <div class="mb-3">
          <label class="form-label small fw-semibold">New password</label>
          <input class="form-control" type="password" name="new_password" minlength="8" required>
        </div>
        <div class="mb-3">
          <label class="form-label small fw-semibold">Confirm new password</label>
          <input class="form-control" type="password" name="confirm_password" minlength="8" required>
        </div>
        <button class="btn btn-primary fw-semibold">Update password</button>
      </form>
    </div>
  </div>
</div>

<?php require __DIR__ . '/partials/chrome_bottom.php'; ?>
