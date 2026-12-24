<?php
/**
 * BookHaven - Reset password with token.
 */
require __DIR__ . '/includes/bootstrap.php';

$PAGE_TITLE = 'Choose a new password — ' . setting('site_name', 'BookHaven');
$token = get('token');
$user = $token !== ''
    ? db_one(
        'SELECT id, name FROM ' . table('users') . ' WHERE reset_token = ? AND reset_expires > NOW() AND status = ?',
        [$token, 'active']
    )
    : null;

$error = '';
if (!$user) {
    $error = 'This reset link is invalid or has expired. Please request a new one.';
} elseif (is_post()) {
    verify_csrf();
    $pass = post('password');
    $pass2 = post('password2');
    if (strlen($pass) < 8) {
        $error = 'Password must be at least 8 characters.';
    } elseif ($pass !== $pass2) {
        $error = 'Passwords do not match.';
    } else {
        $hash = password_hash($pass, PASSWORD_DEFAULT);
        db_exec(
            'UPDATE ' . table('users') . ' SET password = ?, reset_token = NULL, reset_expires = NULL WHERE id = ?',
            [$hash, (int) $user['id']]
        );
        db_exec('DELETE FROM ' . table('login_attempts') . ' WHERE email IN (SELECT email FROM (SELECT email FROM ' . table('users') . ' WHERE id = ?) t)', [(int) $user['id']]);
        log_activity('password_reset', 'user', (int) $user['id'], 'Password reset completed');
        flash('success', 'Your password has been changed. You can sign in now.');
        redirect('login.php');
    }
}

require __DIR__ . '/includes/site_header.php';
?>

<section class="container py-5" style="max-width:520px">
  <div class="bh-card p-4 p-md-5 bh-card-static">
    <div class="text-center mb-4">
      <div class="display-6">🔑</div>
      <h1 class="h3 fw-bold mb-1">Choose a new password</h1>
      <?php if ($user): ?><p class="bh-muted small mb-0">Hello <?= e($user['name']) ?></p><?php endif; ?>
    </div>

    <?php if ($error): ?>
      <div class="alert alert-danger py-2"><?= e($error) ?></div>
      <a href="<?= e(url('forgot.php')) ?>" class="btn btn-outline-primary w-100">Request a new link</a>
    <?php else: ?>
      <form method="post">
        <?= csrf_field() ?>
        <div class="mb-3">
          <label class="form-label fw-semibold" for="password">New password</label>
          <input class="form-control" type="password" id="password" name="password" minlength="8" required autofocus>
        </div>
        <div class="mb-3">
          <label class="form-label fw-semibold" for="password2">Confirm new password</label>
          <input class="form-control" type="password" id="password2" name="password2" minlength="8" required>
        </div>
        <button class="btn btn-primary w-100 fw-semibold py-2" type="submit">Update password</button>
      </form>
    <?php endif; ?>
  </div>
</section>

<?php require __DIR__ . '/includes/site_footer.php'; ?>
