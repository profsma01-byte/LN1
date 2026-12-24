<?php
/**
 * BookHaven - Profile & password.
 */
require __DIR__ . '/../includes/bootstrap.php';
require_login();

$user = current_user();
$uid = (int) $user['id'];
$PAGE_TITLE = 'Profile — ' . setting('site_name', 'BookHaven');
$BH_ACTIVE = 'profile';

$errors = [];
$success = false;

if (is_post()) {
    verify_csrf();
    $action = post('action');

    if ($action === 'profile') {
        $name = post('name');
        $email = strtolower(post('email'));
        $phone = post('phone');

        if (mb_strlen($name) < 2) {
            $errors[] = 'Please enter your full name.';
        }
        if (!is_email($email)) {
            $errors[] = 'Please enter a valid email address.';
        }
        if (!$errors) {
            $taken = db_scalar(
                'SELECT id FROM ' . table('users') . ' WHERE email = ? AND id <> ? LIMIT 1',
                [$email, $uid]
            );
            if ($taken) {
                $errors[] = 'That email is already used by another account.';
            }
        }
        if (!$errors) {
            db_exec(
                'UPDATE ' . table('users') . ' SET name = ?, email = ?, phone = ? WHERE id = ?',
                [$name, $email, $phone !== '' ? $phone : null, $uid]
            );
            log_activity('profile_update', 'user', $uid, 'Updated profile');
            flash('success', 'Profile updated.');
            redirect('user/profile.php');
        }
    }

    if ($action === 'password') {
        $current = post('current_password');
        $new = post('new_password');
        $confirm = post('confirm_password');
        if (!password_verify($current, $user['password'])) {
            $errors[] = 'Your current password is incorrect.';
        }
        if (strlen($new) < 8) {
            $errors[] = 'New password must be at least 8 characters.';
        }
        if ($new !== $confirm) {
            $errors[] = 'New passwords do not match.';
        }
        if (!$errors) {
            $hash = password_hash($new, PASSWORD_DEFAULT);
            db_exec('UPDATE ' . table('users') . ' SET password = ?, reset_token = NULL WHERE id = ?', [$hash, $uid]);
            log_activity('password_change', 'user', $uid, 'Changed password');
            flash('success', 'Password changed successfully.');
            redirect('user/profile.php');
        }
    }
}

require __DIR__ . '/partials/layout_top.php';
?>

<div class="mb-4">
  <h1 class="h3 bh-page-title mb-1">Profile settings</h1>
  <p class="bh-muted mb-0">Member since <?= e(dt($user['created_at'], false)) ?></p>
</div>

<div class="row g-4">
  <div class="col-lg-7">
    <div class="bh-card p-4 mb-4 bh-card-static">
      <div class="d-flex align-items-center gap-3 mb-4">
        <span class="bh-avatar" style="width:64px;height:64px;font-size:1.3rem"><?= e(initials($user['name'])) ?></span>
        <div>
          <div class="fw-bold fs-5"><?= e($user['name']) ?></div>
          <div class="small bh-muted"><?= e($user['email']) ?></div>
          <span class="badge text-bg-primary mt-1"><?= e($user['plan_name'] ?? 'Free') ?></span>
        </div>
      </div>

      <?php if ($errors): ?>
        <div class="alert alert-danger py-2 small">
          <ul class="mb-0 ps-3"><?php foreach ($errors as $err): ?><li><?= e($err) ?></li><?php endforeach; ?></ul>
        </div>
      <?php endif; ?>

      <form method="post">
        <?= csrf_field() ?>
        <input type="hidden" name="action" value="profile">
        <div class="row g-3">
          <div class="col-sm-6">
            <label class="form-label fw-semibold" for="name">Full name</label>
            <input class="form-control" id="name" name="name" value="<?= e($user['name']) ?>" required>
          </div>
          <div class="col-sm-6">
            <label class="form-label fw-semibold" for="email">Email</label>
            <input class="form-control" type="email" id="email" name="email" value="<?= e($user['email']) ?>" required>
          </div>
          <div class="col-sm-6">
            <label class="form-label fw-semibold" for="phone">Phone</label>
            <input class="form-control" id="phone" name="phone" value="<?= e($user['phone'] ?? '') ?>" placeholder="080…">
          </div>
          <div class="col-12">
            <button class="btn btn-primary fw-semibold">Save changes</button>
          </div>
        </div>
      </form>
    </div>
  </div>

  <div class="col-lg-5">
    <div class="bh-card p-4 bh-card-static">
      <h2 class="h5 fw-bold mb-3"><i class="bi bi-key me-1"></i>Change password</h2>
      <form method="post">
        <?= csrf_field() ?>
        <input type="hidden" name="action" value="password">
        <div class="mb-3">
          <label class="form-label fw-semibold" for="current_password">Current password</label>
          <input class="form-control" type="password" id="current_password" name="current_password" required>
        </div>
        <div class="mb-3">
          <label class="form-label fw-semibold" for="new_password">New password</label>
          <input class="form-control" type="password" id="new_password" name="new_password" minlength="8" required>
        </div>
        <div class="mb-3">
          <label class="form-label fw-semibold" for="confirm_password">Confirm new password</label>
          <input class="form-control" type="password" id="confirm_password" name="confirm_password" minlength="8" required>
        </div>
        <button class="btn btn-primary fw-semibold">Update password</button>
      </form>
    </div>

    <div class="bh-card p-4 mt-4 bh-card-static small bh-muted">
      <i class="bi bi-shield-lock me-1"></i>
      Your session is protected with HttpOnly cookies and every form uses CSRF tokens.
      Failed sign-ins are rate-limited automatically.
    </div>
  </div>
</div>

<?php require __DIR__ . '/partials/layout_bottom.php'; ?>
