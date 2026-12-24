<?php
/**
 * BookHaven - Sign in (members and administrators share this page).
 */
require __DIR__ . '/includes/bootstrap.php';

if (is_logged_in()) {
    redirect(is_admin() ? 'admin/index.php' : 'user/index.php');
}

$isAdminRequest = get('admin') === '1';
$PAGE_TITLE = 'Sign in — ' . setting('site_name', 'BookHaven');
$error = '';
$email = '';

if (is_post()) {
    verify_csrf();
    $email = post('email');
    $password = post('password');
    $rememberNote = ''; // sessions are cookie-based; kept for UX parity

    if ($email === '' || $password === '') {
        $error = 'Please enter your email and password.';
    } else {
        $result = attempt_login($email, $password);
        if ($result === 'throttled') {
            $error = 'Too many failed attempts. Please wait a few minutes and try again.';
        } elseif ($result === 'banned') {
            $error = 'This account has been suspended. Contact support.';
        } elseif ($result === false) {
            $error = 'Incorrect email or password.';
        } else {
            flash('success', 'Welcome back, ' . explode(' ', $result['name'])[0] . '!');
            $return = $_SESSION['login_return'] ?? '';
            unset($_SESSION['login_return']);
            if ($return && strpos($return, 'http') !== 0) {
                header('Location: ' . $return);
                exit;
            }
            redirect($result['role'] === 'admin' ? 'admin/index.php' : 'user/index.php');
        }
    }
}

require __DIR__ . '/includes/site_header.php';
?>

<section class="container py-5" style="max-width:520px">
  <div class="bh-card p-4 p-md-5 bh-card-static">
    <div class="text-center mb-4">
      <div class="display-6">👋</div>
      <h1 class="h3 fw-bold mb-1"><?= $isAdminRequest ? 'Administrator sign in' : 'Welcome back' ?></h1>
      <p class="bh-muted small mb-0">Sign in to continue to your library</p>
    </div>

    <?php if ($error): ?>
      <div class="alert alert-danger py-2"><?= e($error) ?></div>
    <?php endif; ?>

    <form method="post" action="login.php" autocomplete="on">
      <?= csrf_field() ?>
      <div class="mb-3">
        <label class="form-label fw-semibold" for="email">Email address</label>
        <div class="input-group">
          <span class="input-group-text bg-light"><i class="bi bi-envelope"></i></span>
          <input class="form-control" type="email" id="email" name="email" value="<?= e($email) ?>" placeholder="you@example.com" required autofocus>
        </div>
      </div>
      <div class="mb-3">
        <label class="form-label fw-semibold" for="password">Password</label>
        <div class="input-group">
          <span class="input-group-text bg-light"><i class="bi bi-lock"></i></span>
          <input class="form-control" type="password" id="password" name="password" placeholder="••••••••" required>
        </div>
      </div>
      <div class="d-flex justify-content-between align-items-center mb-4 small">
        <a href="<?= e(url('forgot.php')) ?>">Forgot password?</a>
        <span class="bh-muted">Protected by rate limiting</span>
      </div>
      <button class="btn btn-primary w-100 fw-semibold py-2" type="submit">Sign in</button>
    </form>

    <hr class="my-4">
    <p class="text-center small mb-0">
      New here? <a href="<?= e(url('register.php')) ?>" class="fw-semibold">Create a free account</a>
    </p>
    <?php if (!$isAdminRequest): ?>
      <p class="text-center small mb-0 mt-2 bh-muted">Demo reader: <code>demo@library.test</code> / <code>demo12345</code></p>
    <?php endif; ?>
  </div>
</section>

<?php require __DIR__ . '/includes/site_footer.php'; ?>
