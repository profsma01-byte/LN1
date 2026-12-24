<?php
/**
 * BookHaven - Registration.
 */
require __DIR__ . '/includes/bootstrap.php';

if (is_logged_in()) {
    redirect(is_admin() ? 'admin/index.php' : 'user/index.php');
}

if (setting('registration_open', '1') !== '1') {
    $PAGE_TITLE = 'Registration closed';
    require __DIR__ . '/includes/site_header.php';
    echo '<section class="container py-5"><div class="bh-empty" style="max-width:560px;margin:0 auto">
        <i class="bi bi-door-closed"></i>
        <h1 class="h4 fw-bold mb-2">Registration is currently closed</h1>
        <p class="mb-3">The administrator has paused new sign-ups. Please check back soon.</p>
        <a class="btn btn-primary" href="' . e(url('login.php')) . '">Sign in instead</a>
    </div></section>';
    require __DIR__ . '/includes/site_footer.php';
    exit;
}

$PAGE_TITLE = 'Create account — ' . setting('site_name', 'BookHaven');
$errors = [];
$old = ['name' => '', 'email' => '', 'phone' => ''];

if (is_post()) {
    verify_csrf();
    $old['name'] = post('name');
    $old['email'] = strtolower(post('email'));
    $old['phone'] = post('phone');
    $password = post('password');
    $password2 = post('password2');
    $terms = isset($_POST['terms']);

    if (mb_strlen($old['name']) < 2) {
        $errors[] = 'Please enter your full name.';
    }
    if (!is_email($old['email'])) {
        $errors[] = 'Please enter a valid email address.';
    }
    if (strlen($password) < 8) {
        $errors[] = 'Password must be at least 8 characters.';
    }
    if ($password !== $password2) {
        $errors[] = 'Passwords do not match.';
    }
    if (!$terms) {
        $errors[] = 'Please accept the terms to continue.';
    }

    if (!$errors) {
        $exists = db_scalar('SELECT id FROM ' . table('users') . ' WHERE email = ?', [$old['email']]);
        if ($exists) {
            $errors[] = 'An account with this email already exists.';
        }
    }

    if (!$errors) {
        $defaultPlanId = (int) setting('default_plan_id', '0');
        if ($defaultPlanId <= 0) {
            $defaultPlanId = (int) db_scalar('SELECT id FROM ' . table('plans') . ' WHERE is_default = 1 AND is_active = 1 LIMIT 1');
        }
        $plan = db_one('SELECT duration_days FROM ' . table('plans') . ' WHERE id = ? LIMIT 1', [$defaultPlanId]);
        $hash = password_hash($password, PASSWORD_DEFAULT);
        $role = 'user';
        $status = 'active';
        $phone = $old['phone'] !== '' ? $old['phone'] : null;

        $userId = db_insert(
            'INSERT INTO ' . table('users') . ' (role, name, email, password, phone, status, plan_id) VALUES (?,?,?,?,?,?,?)',
            [$role, $old['name'], $old['email'], $hash, $phone, $status, $defaultPlanId ?: null]
        );
        if (!$userId) {
            $errors[] = 'Could not create your account. Please try again.';
        } else {
            db_insert('INSERT INTO ' . table('wallets') . ' (user_id, balance) VALUES (?, 0)', [$userId]);
            if ($defaultPlanId) {
                $expires = $plan && (int) $plan['duration_days'] > 0
                    ? date('Y-m-d H:i:s', time() + (int) $plan['duration_days'] * 86400)
                    : null;
                db_insert(
                    'INSERT INTO ' . table('subscriptions') . ' (user_id, plan_id, starts_at, expires_at, status, amount_paid)
                     VALUES (?,?,NOW(),?,?,0)',
                    [$userId, $defaultPlanId, $expires, 'active']
                );
            }
            notify($userId, 'Welcome to ' . setting('site_name', 'BookHaven'),
                'Your account is ready. Explore the catalog, top up your wallet and subscribe to a plan when you are set.',
                url('user/index.php'));
            log_activity('register', 'user', $userId, 'New registration: ' . $old['email']);

            session_regenerate_id(true);
            $_SESSION['user_id'] = (int) $userId;
            flash('success', 'Welcome aboard, ' . explode(' ', $old['name'])[0] . '! Your free account is ready.');
            redirect('user/index.php');
        }
    }
}

require __DIR__ . '/includes/site_header.php';
?>

<section class="container py-5" style="max-width:560px">
  <div class="bh-card p-4 p-md-5 bh-card-static">
    <div class="text-center mb-4">
      <div class="display-6">🌱</div>
      <h1 class="h3 fw-bold mb-1">Create your free account</h1>
      <p class="bh-muted small mb-0">Join <?= e(setting('site_name', 'BookHaven')) ?> in under a minute</p>
    </div>

    <?php if ($errors): ?>
      <div class="alert alert-danger py-2">
        <ul class="mb-0 ps-3">
          <?php foreach ($errors as $err): ?><li><?= e($err) ?></li><?php endforeach; ?>
        </ul>
      </div>
    <?php endif; ?>

    <form method="post" action="register.php">
      <?= csrf_field() ?>
      <div class="mb-3">
        <label class="form-label fw-semibold" for="name">Full name</label>
        <input class="form-control" id="name" name="name" value="<?= e($old['name']) ?>" placeholder="Ada Obi" required>
      </div>
      <div class="mb-3">
        <label class="form-label fw-semibold" for="email">Email address</label>
        <input class="form-control" type="email" id="email" name="email" value="<?= e($old['email']) ?>" placeholder="you@example.com" required>
      </div>
      <div class="mb-3">
        <label class="form-label fw-semibold" for="phone">Phone (optional)</label>
        <input class="form-control" id="phone" name="phone" value="<?= e($old['phone']) ?>" placeholder="08012345678">
      </div>
      <div class="row g-3">
        <div class="col-sm-6">
          <label class="form-label fw-semibold" for="password">Password</label>
          <input class="form-control" type="password" id="password" name="password" minlength="8" placeholder="At least 8 characters" required>
        </div>
        <div class="col-sm-6">
          <label class="form-label fw-semibold" for="password2">Confirm password</label>
          <input class="form-control" type="password" id="password2" name="password2" minlength="8" required>
        </div>
      </div>
      <div class="form-check my-3">
        <input class="form-check-input" type="checkbox" id="terms" name="terms" required>
        <label class="form-check-label small" for="terms">I agree to use this library responsibly and accept the terms of service.</label>
      </div>
      <button class="btn btn-primary w-100 fw-semibold py-2" type="submit">Create account</button>
    </form>

    <hr class="my-4">
    <p class="text-center small mb-0">
      Already registered? <a href="<?= e(url('login.php')) ?>" class="fw-semibold">Sign in</a>
    </p>
  </div>
</section>

<?php require __DIR__ . '/includes/site_footer.php'; ?>
