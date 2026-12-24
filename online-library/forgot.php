<?php
/**
 * BookHaven - Forgot password (email token flow, works with cPanel mail).
 */
require __DIR__ . '/includes/bootstrap.php';

if (is_logged_in()) {
    redirect('user/index.php');
}

$PAGE_TITLE = 'Reset password — ' . setting('site_name', 'BookHaven');
$sent = false;
$error = '';
$email = '';

if (is_post()) {
    verify_csrf();
    $email = strtolower(post('email'));
    if (!is_email($email)) {
        $error = 'Please enter a valid email address.';
    } else {
        $user = db_one('SELECT id, name, email FROM ' . table('users') . ' WHERE email = ? AND status = ?', [$email, 'active']);
        if ($user) {
            $token = random_token(24);
            db_exec(
                'UPDATE ' . table('users') . ' SET reset_token = ?, reset_expires = DATE_ADD(NOW(), INTERVAL 60 MINUTE) WHERE id = ?',
                [$token, (int) $user['id']]
            );
            $link = url('reset_password.php?token=' . $token);
            $site = setting('site_name', 'BookHaven');
            $subject = $site . ' - Password reset';
            $body = "Hello {$user['name']},\n\n"
                . "We received a request to reset your password.\n"
                . "Open this link within the next 60 minutes:\n\n"
                . "$link\n\n"
                . "If you did not request this, you can ignore this email safely.\n\n"
                . "- {$site} team";
            $headers = 'From: ' . $site . ' <' . setting('support_email', 'no-reply@localhost') . ">\r\n"
                . "Content-Type: text/plain; charset=UTF-8\r\n";
            @mail($email, $subject, $body, $headers);
            log_activity('password_reset_request', 'user', (int) $user['id'], 'Reset link requested');
        }
        // Always show the same message (no account enumeration).
        $sent = true;
    }
}

require __DIR__ . '/includes/site_header.php';
?>

<section class="container py-5" style="max-width:520px">
  <div class="bh-card p-4 p-md-5 bh-card-static">
    <div class="text-center mb-4">
      <div class="display-6">🔐</div>
      <h1 class="h3 fw-bold mb-1">Forgot your password?</h1>
      <p class="bh-muted small mb-0">We will email you a secure reset link</p>
    </div>

    <?php if ($sent): ?>
      <div class="alert alert-success">
        <strong>Check your inbox.</strong> If an account exists for <code><?= e($email) ?></code>,
        a reset link is on its way (valid for 60 minutes). Also check your spam folder.
      </div>
      <a href="<?= e(url('login.php')) ?>" class="btn btn-outline-primary w-100">Back to sign in</a>
    <?php else: ?>
      <?php if ($error): ?><div class="alert alert-danger py-2"><?= e($error) ?></div><?php endif; ?>
      <form method="post" action="forgot.php">
        <?= csrf_field() ?>
        <div class="mb-3">
          <label class="form-label fw-semibold" for="email">Email address</label>
          <input class="form-control" type="email" id="email" name="email" value="<?= e($email) ?>" required autofocus>
        </div>
        <button class="btn btn-primary w-100 fw-semibold py-2" type="submit">Send reset link</button>
      </form>
      <hr class="my-4">
      <p class="text-center small mb-0"><a href="<?= e(url('login.php')) ?>" class="fw-semibold">Back to sign in</a></p>
    <?php endif; ?>
  </div>
</section>

<?php require __DIR__ . '/includes/site_footer.php'; ?>
