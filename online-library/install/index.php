<?php
/**
 * BookHaven - Web installer (cPanel friendly).
 * Four steps: requirements -> database -> site & admin -> install & finish.
 */

require __DIR__ . '/../includes/bootstrap.php';

// Already installed? (bootstrap fully loaded only when installed)
if (defined('APP_INSTALLED') && APP_INSTALLED) {
    // The success page must render once right after the run step redirects here.
    if (session_status() !== PHP_SESSION_ACTIVE) {
        session_name('BOOKHAVEN_INSTALL');
        session_start();
    }
    $doneFile = __DIR__ . '/.last.json';
    if ((int) ($_GET['step'] ?? 0) === 5 && is_file($doneFile)) {
        $done = json_decode((string) file_get_contents($doneFile), true) ?: [];
        @unlink($doneFile);
        if (empty($done['site'])) {
            $done = ['site' => 'BookHaven', 'email' => ''];
        }
        echo '<!doctype html><html lang="en"><head><meta charset="utf-8">'
            . '<meta name="viewport" content="width=device-width, initial-scale=1">'
            . '<title>Installation complete — BookHaven</title>'
            . '<link rel="stylesheet" href="' . e(url('assets/css/bootstrap.min.css')) . '"></head>'
            . '<body class="bg-dark text-light d-flex align-items-center" style="min-height:100vh">'
            . '<div class="container" style="max-width:560px"><div class="text-center py-4">'
            . '<div class="display-5">🎉</div>'
            . '<h1 class="h3 mt-2">Installation complete!</h1>'
            . '<p class="text-secondary">Your library <strong>' . e($done['site']) . '</strong> is ready.</p>'
            . '<div class="alert alert-light border text-start text-dark">'
            . '<strong>Admin sign-in</strong><br>Email: <code>' . e($done['email']) . '</code><br>'
            . 'Password: the one you chose in the previous step</div>'
            . '<a href="' . e(url('login.php')) . '" class="btn btn-primary px-4">Sign in to the admin dashboard</a>'
            . '<div class="alert alert-warning mt-4 text-start">'
            . '<strong>Security step:</strong> delete the <code>install/</code> folder from your server '
            . '(it has also been locked automatically). Then bookmark <code>' . e(url('index.php')) . '</code>.</div>'
            . '</div></div></body></html>';
        exit;
    }
    echo '<!doctype html><meta charset="utf-8"><title>Already installed</title>'
        . '<div style="font-family:system-ui;max-width:560px;margin:60px auto;text-align:center">'
        . '<h1>BookHaven is already installed</h1>'
        . '<p>For security, delete the <code>install/</code> folder from your server.</p>'
        . '<p><a href="' . e(url('login.php')) . '">Go to the sign-in page</a></p></div>';
    exit;
}

// The installer runs its own session (bootstrap returns early when not installed).
if (session_status() !== PHP_SESSION_ACTIVE) {
    session_name('BOOKHAVEN_INSTALL');
    session_start();
}

require_once APP_ROOT . '/includes/functions.php';

/* ------------------------------------------------------------- helpers --- */

function step_h(string $s): string
{
    return htmlspecialchars($s, ENT_QUOTES, 'UTF-8');
}

function step_post(string $k, string $d = ''): string
{
    return isset($_POST[$k]) && is_string($_POST[$k]) ? trim($_POST[$k]) : $d;
}

function install_fail(string $msg): void
{
    $_SESSION['install_error'] = $msg;
}

function install_take_error(): string
{
    $e = $_SESSION['install_error'] ?? '';
    unset($_SESSION['install_error']);
    return $e;
}

/**
 * Run the requirement checks.
 * @return array<int, array{name: string, ok: bool, required: bool, note: string}>
 */
function requirement_checks(): array
{
    $checks = [];

    $phpOk = version_compare(PHP_VERSION, '8.0.0', '>=');
    $checks[] = [
        'name' => 'PHP 8.0 or newer', 'ok' => $phpOk, 'required' => true,
        'note' => 'Running PHP ' . PHP_VERSION . '. (cPanel > Select PHP Version)',
    ];
    foreach (['mysqli', 'json', 'mbstring', 'fileinfo', 'session'] as $ext) {
        $checks[] = [
            'name' => 'PHP extension: ' . $ext,
            'ok' => extension_loaded($ext),
            'required' => true,
            'note' => extension_loaded($ext) ? 'Loaded' : 'Enable it in cPanel > Select PHP Version > Extensions',
        ];
    }
    $checks[] = [
        'name' => 'PHP extension: curl (optional)',
        'ok' => extension_loaded('curl'),
        'required' => false,
        'note' => extension_loaded('curl') ? 'Loaded' : 'Needed only for the optional external AI provider',
    ];
    $checks[] = [
        'name' => 'Folder writable: includes/',
        'ok' => is_writable(APP_ROOT . '/includes'),
        'required' => true,
        'note' => 'The installer writes includes/config.php here',
    ];
    $checks[] = [
        'name' => 'Folder writable: uploads/',
        'ok' => is_writable(APP_ROOT . '/uploads'),
        'required' => true,
        'note' => 'Used for payment proofs and book covers',
    ];
    $checks[] = [
        'name' => 'Schema file: database.sql',
        'ok' => is_readable(APP_ROOT . '/database.sql'),
        'required' => true,
        'note' => 'Contains all tables and starter data',
    ];
    $checks[] = [
        'name' => 'Apache .htaccess (optional)',
        'ok' => function_exists('apache_get_modules') ? in_array('mod_rewrite', apache_get_modules()) : true,
        'required' => false,
        'note' => 'Recommended for protecting includes/ and uploads/',
    ];
    return $checks;
}

/**
 * Try connecting to MySQL with the given credentials.
 * @return array{ok: bool, error: string, databases?: string[]}
 */
function install_try_connect(string $host, int $port, string $user, string $pass, string $dbname): array
{
    mysqli_report(MYSQLI_REPORT_OFF);
    $db = @mysqli_connect($host, $user, $pass, '', $port);
    if (!$db) {
        return ['ok' => false, 'error' => mysqli_connect_error() ?: 'Connection failed'];
    }
    if ($dbname !== '' && !@mysqli_select_db($db, $dbname)) {
        $err = mysqli_error($db);
        mysqli_close($db);
        return ['ok' => false, 'error' => 'Cannot use database "' . $dbname . '": ' . $err];
    }
    mysqli_set_charset($db, 'utf8mb4');
    mysqli_close($db);
    return ['ok' => true, 'error' => ''];
}

/**
 * Import database.sql through an open connection.
 * @return array{ok: bool, error: string}
 */
function install_import(mysqli $db, string $prefix): array
{
    $sql = file_get_contents(APP_ROOT . '/database.sql');
    if ($sql === false) {
        return ['ok' => false, 'error' => 'Could not read database.sql'];
    }
    // Strip SQL comments, then apply the table prefix.
    $sql = preg_replace('/^\s*--.*$/m', '', $sql);
    $sql = preg_replace('/\bol_/', $prefix, $sql);

    if (!mysqli_multi_query($db, $sql)) {
        return ['ok' => false, 'error' => mysqli_error($db)];
    }
    do {
        if ($res = mysqli_store_result($db)) {
            mysqli_free_result($res);
        }
        if (mysqli_errno($db)) {
            return ['ok' => false, 'error' => mysqli_error($db)];
        }
    } while (mysqli_more_results($db) && mysqli_next_result($db));
    if (mysqli_errno($db)) {
        return ['ok' => false, 'error' => mysqli_error($db)];
    }
    return ['ok' => true, 'error' => ''];
}

/**
 * Write includes/config.php.
 * @return array{ok: bool, error: string}
 */
function install_write_config(array $dbCfg): array
{
    $secret = bin2hex(random_bytes(32));
    $content = "<?php\n"
        . "/** Generated by the BookHaven installer on " . date('Y-m-d H:i:s') . " */\n"
        . "define('DB_HOST', " . var_export($dbCfg['host'], true) . ");\n"
        . "define('DB_PORT', " . (int) $dbCfg['port'] . ");\n"
        . "define('DB_NAME', " . var_export($dbCfg['name'], true) . ");\n"
        . "define('DB_USER', " . var_export($dbCfg['user'], true) . ");\n"
        . "define('DB_PASS', " . var_export($dbCfg['pass'], true) . ");\n"
        . "define('TABLE_PREFIX', " . var_export($dbCfg['prefix'], true) . ");\n"
        . "define('APP_INSTALLED', true);\n"
        . "define('APP_SECRET', " . var_export($secret, true) . ");\n"
        . "define('APP_DEBUG', false);\n";
    $file = APP_ROOT . '/includes/config.php';
    if (file_put_contents($file, $content) === false) {
        return ['ok' => false, 'error' => 'Could not write includes/config.php — check folder permissions (chmod 644/755).'];
    }
    @chmod($file, 0644);
    return ['ok' => true, 'error' => ''];
}

/* ------------------------------------------------------------ wizard ------ */

$step = isset($_GET['step']) ? max(1, min(5, (int) $_GET['step'])) : (int) ($_SESSION['install_step'] ?? 1);
$error = install_take_error();

// Handle POSTs.
if (is_post()) {
    $action = step_post('action');

    if ($action === 'database') {
        $dbCfg = [
            'host'   => step_post('db_host', 'localhost'),
            'port'   => (int) (step_post('db_port', '3306') ?: 3306),
            'name'   => step_post('db_name'),
            'user'   => step_post('db_user'),
            'pass'   => step_post('db_pass'),
            'prefix' => step_post('db_prefix', 'ol_'),
        ];
        if ($dbCfg['name'] === '' || $dbCfg['user'] === '') {
            install_fail('Database name and username are required.');
        } elseif (!preg_match('/^[a-z][a-z0-9_]*$/', $dbCfg['prefix'])) {
            install_fail('Table prefix must contain only lowercase letters, numbers and underscores.');
        } else {
            $test = install_try_connect($dbCfg['host'], $dbCfg['port'], $dbCfg['user'], $dbCfg['pass'], $dbCfg['name']);
            if (!$test['ok']) {
                install_fail('Database connection failed: ' . $test['error']);
            } else {
                $_SESSION['install_db'] = $dbCfg;
                $_SESSION['install_step'] = 3;
                header('Location: index.php?step=3');
                exit;
            }
        }
        $step = 2;
    }

    if ($action === 'site') {
        $siteName = step_post('site_name', 'BookHaven');
        $currencySymbol = step_post('currency_symbol', '₦');
        $currencyCode = step_post('currency_code', 'NGN');
        $adminName = step_post('admin_name');
        $adminEmail = step_post('admin_email');
        $adminPass = step_post('admin_pass');
        $adminPass2 = step_post('admin_pass2');

        if ($siteName === '' || $adminName === '' || $adminEmail === '') {
            install_fail('Site name, admin name and admin email are required.');
        } elseif (!filter_var($adminEmail, FILTER_VALIDATE_EMAIL)) {
            install_fail('Please enter a valid admin email address.');
        } elseif (strlen($adminPass) < 8) {
            install_fail('Admin password must be at least 8 characters.');
        } elseif ($adminPass !== $adminPass2) {
            install_fail('Admin passwords do not match.');
        } elseif (empty($_SESSION['install_db'])) {
            install_fail('Session expired — please complete the database step again.');
            $step = 2;
        } else {
            $dbCfg = $_SESSION['install_db'];
            $_SESSION['install_site'] = [
                'site_name' => $siteName,
                'currency_symbol' => $currencySymbol,
                'currency_code' => strtoupper($currencyCode),
                'admin_name' => $adminName,
                'admin_email' => strtolower($adminEmail),
                'admin_pass' => $adminPass,
            ];
            $_SESSION['install_step'] = 4;
            header('Location: index.php?step=4');
            exit;
        }
        $step = 3;
    }

    if ($action === 'run') {
        $dbCfg = $_SESSION['install_db'] ?? null;
        $site = $_SESSION['install_site'] ?? null;
        if (!$dbCfg || !$site) {
            install_fail('Session expired — please start the installation again.');
            unset($_SESSION['install_step']);
            $step = 1;
        } else {
            mysqli_report(MYSQLI_REPORT_OFF);
            $db = @mysqli_connect($dbCfg['host'], $dbCfg['user'], $dbCfg['pass'], $dbCfg['name'], $dbCfg['port']);
            if (!$db) {
                install_fail('Could not reconnect to the database: ' . mysqli_connect_error());
                $step = 4;
            } else {
                mysqli_set_charset($db, 'utf8mb4');
                // Idempotency: drop previously created tables on re-run.
                $existing = [];
                $res = mysqli_query($db, 'SHOW TABLES');
                while ($res && ($row = mysqli_fetch_row($res))) {
                    $existing[] = $row[0];
                }
                foreach ($existing as $t) {
                    mysqli_query($db, 'DROP TABLE `' . str_replace('`', '', $t) . '`');
                }

                $import = install_import($db, $dbCfg['prefix']);
                if (!$import['ok']) {
                    mysqli_close($db);
                    install_fail('Schema import failed: ' . $import['error']);
                    $step = 4;
                } else {
                    $prefix = $dbCfg['prefix'];
                    // Site settings from step 3.
                    $settings = [
                        'site_name' => $site['site_name'],
                        'currency_symbol' => $site['currency_symbol'],
                        'currency_code' => $site['currency_code'],
                        'support_email' => $site['admin_email'],
                    ];
                    $stmt = mysqli_prepare($db, 'INSERT INTO `' . $prefix . 'settings` (k, v) VALUES (?,?) ON DUPLICATE KEY UPDATE v = VALUES(v)');
                    foreach ($settings as $k => $v) {
                        mysqli_stmt_bind_param($stmt, 'ss', $k, $v);
                        mysqli_stmt_execute($stmt);
                    }
                    mysqli_stmt_close($stmt);

                    // Admin account.
                    $name = $site['admin_name'];
                    $email = strtolower($site['admin_email']);
                    $hash = password_hash($site['admin_pass'], PASSWORD_DEFAULT);
                    $role = 'admin';
                    $status = 'active';
                    $stmt = mysqli_prepare(
                        $db,
                        'INSERT INTO `' . $prefix . 'users` (role, name, email, password, status) VALUES (?,?,?,?,?)'
                    );
                    mysqli_stmt_bind_param($stmt, 'sssss', $role, $name, $email, $hash, $status);
                    $ok = mysqli_stmt_execute($stmt);
                    mysqli_stmt_close($stmt);
                    if (!$ok) {
                        $err = mysqli_error($db);
                        mysqli_close($db);
                        install_fail('Could not create the admin account: ' . $err);
                        $step = 4;
                    } else {
                        $adminId = (int) mysqli_insert_id($db);
                        // Activity record.
                        $ip = substr($_SERVER['REMOTE_ADDR'] ?? '', 0, 45);
                        $ua = substr($_SERVER['HTTP_USER_AGENT'] ?? '', 0, 250);
                        $actionName = 'install';
                        $details = 'Application installed; admin account #' . $adminId . ' created';
                        $actor = mysqli_real_escape_string($db, $name);
                        $actorRole = 'admin';
                        $actionEsc = mysqli_real_escape_string($db, $actionName);
                        $detailsEsc = mysqli_real_escape_string($db, $details);
                        $ipEsc = mysqli_real_escape_string($db, (string) $ip);
                        $uaEsc = mysqli_real_escape_string($db, (string) $ua);
                        mysqli_query(
                            $db,
                            'INSERT INTO `' . $prefix . 'activity_logs` (user_id, actor_name, role, action, details, ip, user_agent) VALUES ('
                            . (int) $adminId . ",'" . $actor . "','" . $actorRole . "','" . $actionEsc . "','"
                            . $detailsEsc . "','" . $ipEsc . "','" . $uaEsc . "')"
                        );
                        mysqli_close($db);

                        $cfg = install_write_config($dbCfg);
                        if (!$cfg['ok']) {
                            install_fail($cfg['error'] . ' (Everything else was installed — re-run will clean up.)');
                            $step = 4;
                        } else {
                            // Lock the installer.
                            if (is_file(APP_ROOT . '/install/.htaccess.lock') && !is_file(APP_ROOT . '/install/.htaccess')) {
                                @rename(APP_ROOT . '/install/.htaccess.lock', APP_ROOT . '/install/.htaccess');
                            }
                            $_SESSION['install_done'] = [
                                'email' => $site['admin_email'],
                                'site' => $site['site_name'],
                            ];
                            // One-shot marker so the success page can render on the
                            // next request (the session name changes once installed).
                            @file_put_contents(
                                APP_ROOT . '/install/.last.json',
                                json_encode(['email' => $site['admin_email'], 'site' => $site['site_name']])
                            );
                            unset($_SESSION['install_step'], $_SESSION['install_db'], $_SESSION['install_site']);
                            header('Location: index.php?step=5');
                            exit;
                        }
                    }
                }
            }
        }
    }
}

$done = $_SESSION['install_done'] ?? null;
if ($step === 5 && !$done) {
    header('Location: index.php?step=1');
    exit;
}

/* ------------------------------------------------------------- markup ----- */

$steps = ['Requirements', 'Database', 'Site & Admin', 'Install'];
function render_stepper(int $current, array $steps): void
{
    echo '<div class="d-flex justify-content-center gap-2 mb-4 flex-wrap">';
    foreach ($steps as $i => $label) {
        $n = $i + 1;
        $cls = $n < $current ? 'bg-success text-white' : ($n === $current ? 'bg-primary text-white' : 'bg-body-secondary text-muted');
        $state = $n < $current ? '✓ ' : '';
        echo '<span class="badge ' . $cls . ' px-3 py-2">' . $n . '. ' . step_h($state . $label) . '</span>';
    }
    echo '</div>';
}
?>
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Install BookHaven</title>
<link rel="stylesheet" href="<?= step_h(asset('css/bootstrap.min.css')) ?>">
<style>
  body { background: linear-gradient(160deg,#0f172a 0%,#1e293b 60%,#0f172a 100%); min-height:100vh; }
  .install-card { max-width: 760px; margin: 40px auto; }
  .brand { letter-spacing:.5px; }
  pre.sql-err { max-height: 200px; overflow:auto; }
</style>
</head>
<body>
<div class="container">
  <div class="install-card card border-0 shadow-lg">
    <div class="card-body p-4 p-md-5">
      <div class="text-center mb-4">
        <div class="display-6">📚</div>
        <h1 class="h3 fw-bold brand mb-1">BookHaven Installer</h1>
        <p class="text-secondary mb-0">World-class online library — setup wizard</p>
      </div>

      <?php if ($error): ?>
        <div class="alert alert-danger"><strong>Error:</strong> <?= step_h($error) ?></div>
      <?php endif; ?>

      <?php if ($step === 5 && $done): ?>
        <?php render_stepper(5, $steps); ?>
        <div class="text-center py-3">
          <div class="display-5">🎉</div>
          <h2 class="h4 mt-2">Installation complete!</h2>
          <p class="text-secondary">Your library <strong><?= step_h($done['site']) ?></strong> is ready.</p>
          <div class="alert alert-light border text-start mx-auto" style="max-width:420px">
            <strong>Admin sign-in</strong><br>
            Email: <code><?= step_h($done['email']) ?></code><br>
            Password: the one you chose in the previous step
          </div>
          <a href="<?= step_h(url('login.php')) ?>" class="btn btn-primary px-4">Sign in to the admin dashboard</a>
          <div class="alert alert-warning mt-4 text-start">
            <strong>Security step:</strong> delete the <code>install/</code> folder from your server
            (it has also been locked automatically). Then bookmark <code><?= step_h(url('index.php')) ?></code>.
          </div>
        </div>

      <?php elseif ($step === 1): ?>
        <?php render_stepper(1, $steps); ?>
        <h2 class="h5 mb-3">Server requirements</h2>
        <div class="list-group mb-4">
          <?php foreach (requirement_checks() as $c): ?>
            <div class="list-group-item d-flex justify-content-between align-items-start">
              <div>
                <div class="fw-semibold">
                  <?php if ($c['ok']): ?><span class="text-success me-1">✔</span>
                  <?php else: ?><span class="<?= $c['required'] ? 'text-danger' : 'text-warning' ?> me-1"><?= $c['required'] ? '✘' : '!' ?></span><?php endif; ?>
                  <?= step_h($c['name']) ?>
                </div>
                <small class="text-secondary"><?= step_h($c['note']) ?></small>
              </div>
              <span class="badge <?= $c['ok'] ? 'text-bg-success' : ($c['required'] ? 'text-bg-danger' : 'text-bg-warning') ?>">
                <?= $c['ok'] ? 'OK' : ($c['required'] ? 'Required' : 'Optional') ?>
              </span>
            </div>
          <?php endforeach; ?>
        </div>
        <?php $allOk = !array_filter(requirement_checks(), fn($c) => $c['required'] && !$c['ok']); ?>
        <?php if ($allOk): ?>
          <a href="?step=2" class="btn btn-primary px-5">Continue</a>
        <?php else: ?>
          <div class="alert alert-danger mb-0">Fix the required items above, then reload this page.</div>
        <?php endif; ?>

      <?php elseif ($step === 2): ?>
        <?php render_stepper(2, $steps); ?>
        <h2 class="h5 mb-1">Database connection</h2>
        <p class="text-secondary small">Find these in cPanel &rsaquo; <strong>MySQL&reg; Databases</strong> (create a database + user, then add the user to the database).</p>
        <form method="post" action="?step=2" class="row g-3">
          <input type="hidden" name="action" value="database">
          <div class="col-md-8">
            <label class="form-label">Host</label>
            <input name="db_host" class="form-control" value="<?= step_h($_SESSION['install_db']['host'] ?? 'localhost') ?>" required>
            <div class="form-text">Most cPanel hosts: <code>localhost</code></div>
          </div>
          <div class="col-md-4">
            <label class="form-label">Port</label>
            <input name="db_port" class="form-control" value="<?= step_h((string) ($_SESSION['install_db']['port'] ?? '3306')) ?>">
          </div>
          <div class="col-md-6">
            <label class="form-label">Database name</label>
            <input name="db_name" class="form-control" placeholder="cpaneluser_library" value="<?= step_h($_SESSION['install_db']['name'] ?? '') ?>" required>
          </div>
          <div class="col-md-6">
            <label class="form-label">Username</label>
            <input name="db_user" class="form-control" placeholder="cpaneluser_library" value="<?= step_h($_SESSION['install_db']['user'] ?? '') ?>" required>
          </div>
          <div class="col-md-6">
            <label class="form-label">Password</label>
            <input name="db_pass" type="password" class="form-control" value="" autocomplete="new-password">
          </div>
          <div class="col-md-6">
            <label class="form-label">Table prefix</label>
            <input name="db_prefix" class="form-control" value="<?= step_h($_SESSION['install_db']['prefix'] ?? 'ol_') ?>" pattern="[a-z][a-z0-9_]*">
            <div class="form-text">Leave as <code>ol_</code> unless you share the database.</div>
          </div>
          <div class="col-12 d-flex gap-2">
            <button class="btn btn-primary px-4" type="submit">Test &amp; continue</button>
            <a href="?step=1" class="btn btn-outline-secondary">Back</a>
          </div>
        </form>

      <?php elseif ($step === 3): ?>
        <?php render_stepper(3, $steps); ?>
        <h2 class="h5 mb-1">Site &amp; administrator</h2>
        <p class="text-secondary small">These details can be changed later in the admin dashboard.</p>
        <form method="post" action="?step=3" class="row g-3">
          <input type="hidden" name="action" value="site">
          <div class="col-md-6">
            <label class="form-label">Site name</label>
            <input name="site_name" class="form-control" value="<?= step_h($_SESSION['install_site']['site_name'] ?? 'BookHaven') ?>" required>
          </div>
          <div class="col-md-3">
            <label class="form-label">Currency symbol</label>
            <input name="currency_symbol" class="form-control" value="<?= step_h($_SESSION['install_site']['currency_symbol'] ?? '₦') ?>">
          </div>
          <div class="col-md-3">
            <label class="form-label">Currency code</label>
            <input name="currency_code" class="form-control" value="<?= step_h($_SESSION['install_site']['currency_code'] ?? 'NGN') ?>" maxlength="6">
          </div>
          <div class="col-12"><hr class="text-secondary"></div>
          <div class="col-md-6">
            <label class="form-label">Admin full name</label>
            <input name="admin_name" class="form-control" value="<?= step_h($_SESSION['install_site']['admin_name'] ?? '') ?>" required>
          </div>
          <div class="col-md-6">
            <label class="form-label">Admin email</label>
            <input name="admin_email" type="email" class="form-control" value="<?= step_h($_SESSION['install_site']['admin_email'] ?? '') ?>" required>
          </div>
          <div class="col-md-6">
            <label class="form-label">Admin password</label>
            <input name="admin_pass" type="password" class="form-control" minlength="8" autocomplete="new-password" required>
            <div class="form-text">At least 8 characters</div>
          </div>
          <div class="col-md-6">
            <label class="form-label">Confirm password</label>
            <input name="admin_pass2" type="password" class="form-control" minlength="8" autocomplete="new-password" required>
          </div>
          <div class="col-12 d-flex gap-2">
            <button class="btn btn-primary px-4" type="submit">Continue</button>
            <a href="?step=2" class="btn btn-outline-secondary">Back</a>
          </div>
        </form>

      <?php else: /* step 4 */ ?>
        <?php render_stepper(4, $steps); ?>
        <h2 class="h5 mb-2">Ready to install</h2>
        <p class="text-secondary">The wizard will now create all tables, seed starter books &amp; plans, create your admin account and write <code>includes/config.php</code>.</p>
        <div class="alert alert-light border">
          <div class="row small">
            <div class="col-6"><strong>Database:</strong> <?= step_h($_SESSION['install_db']['name'] ?? '—') ?></div>
            <div class="col-6"><strong>Prefix:</strong> <?= step_h($_SESSION['install_db']['prefix'] ?? 'ol_') ?></div>
            <div class="col-6"><strong>Site:</strong> <?= step_h($_SESSION['install_site']['site_name'] ?? '—') ?></div>
            <div class="col-6"><strong>Admin:</strong> <?= step_h($_SESSION['install_site']['admin_email'] ?? '—') ?></div>
          </div>
        </div>
        <form method="post" action="?step=4" class="d-flex gap-2">
          <input type="hidden" name="action" value="run">
          <button class="btn btn-success px-5" type="submit" onclick="this.disabled=true;this.textContent='Installing…';this.form.submit();">Install now</button>
          <a href="?step=3" class="btn btn-outline-secondary">Back</a>
        </form>
        <p class="text-secondary small mt-3">Note: any existing tables with the same prefix will be replaced.</p>
      <?php endif; ?>
    </div>
  </div>
  <p class="text-center text-secondary small pb-4">BookHaven installer · procedural PHP + MySQL</p>
</div>
</body>
</html>
