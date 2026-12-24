<?php
/**
 * BookHaven - Authentication, sessions, CSRF and plan/subscription logic.
 */

/**
 * Start the session with hardened cookie settings.
 */
function auth_start(): void
{
    if (session_status() === PHP_SESSION_ACTIVE) {
        return;
    }
    $secure = (!empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off')
        || (($_SERVER['HTTP_X_FORWARDED_PROTO'] ?? '') === 'https');
    session_name('BOOKHAVEN_SID');
    session_set_cookie_params([
        'lifetime' => 0,
        'path'     => '/',
        'domain'   => '',
        'secure'   => $secure,
        'httponly' => true,
        'samesite' => 'Lax',
    ]);
    session_start();
}

/**
 * Current logged-in user row (cached per request), or null.
 * @return array<string, mixed>|null
 */
function current_user(): ?array
{
    static $cache = false;
    if ($cache !== false) {
        return $cache;
    }
    $cache = null;
    $uid = (int) ($_SESSION['user_id'] ?? 0);
    if ($uid <= 0) {
        return null;
    }
    $user = db_one(
        'SELECT u.*, p.name AS plan_name, p.slug AS plan_slug, p.price AS plan_price,
                p.max_searches_day, p.max_borrows_month, p.duration_days
         FROM ' . table('users') . ' u
         LEFT JOIN ' . table('plans') . ' p ON p.id = u.plan_id
         WHERE u.id = ? LIMIT 1',
        [$uid]
    );
    if (!$user || $user['status'] !== 'active') {
        unset($_SESSION['user_id']);
        return null;
    }
    // Lazy subscription expiry check (no cron needed on shared hosting).
    $expired = db_one(
        "SELECT id FROM " . table('subscriptions') .
        " WHERE user_id = ? AND status = 'active' AND expires_at IS NOT NULL AND expires_at < NOW() LIMIT 1",
        [$uid]
    );
    if ($expired) {
        downgrade_to_default_plan($uid);
        $user = db_one(
            'SELECT u.*, p.name AS plan_name, p.slug AS plan_slug, p.price AS plan_price,
                    p.max_searches_day, p.max_borrows_month, p.duration_days
             FROM ' . table('users') . ' u
             LEFT JOIN ' . table('plans') . ' p ON p.id = u.plan_id
             WHERE u.id = ? LIMIT 1',
            [$uid]
        );
    }
    $cache = $user ?: null;
    return $cache;
}

function is_logged_in(): bool
{
    return current_user() !== null;
}

function is_admin(): bool
{
    $u = current_user();
    return $u !== null && $u['role'] === 'admin';
}

/**
 * Force login (redirect members area to login).
 */
function require_login(): void
{
    if (!is_logged_in()) {
        flash('warning', 'Please sign in to continue.');
        $_SESSION['login_return'] = $_SERVER['REQUEST_URI'] ?? '';
        redirect('login.php');
    }
}

/**
 * Force admin access (redirect to admin login).
 */
function require_admin(): void
{
    if (!is_logged_in()) {
        $_SESSION['login_return'] = $_SERVER['REQUEST_URI'] ?? '';
        redirect('login.php?admin=1');
    }
    if (!is_admin()) {
        http_response_code(403);
        include APP_ROOT . '/includes/403.php';
        exit;
    }
}

/* ------------------------------------------------------------------ CSRF -- */

function csrf_token(): string
{
    if (empty($_SESSION['csrf'])) {
        $_SESSION['csrf'] = bin2hex(random_bytes(32));
    }
    return $_SESSION['csrf'];
}

function csrf_field(): string
{
    return '<input type="hidden" name="csrf" value="' . e(csrf_token()) . '">';
}

/**
 * Validate the CSRF token on POST; sends a 403 and stops when invalid.
 */
function verify_csrf(): void
{
    if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
        return;
    }
    $sent = $_POST['csrf'] ?? '';
    if (!is_string($sent) || $sent === '' || !hash_equals(csrf_token(), $sent)) {
        http_response_code(403);
        die('Invalid or expired form token. Please go back, refresh the page and try again.');
    }
}

/* ------------------------------------------------------------------ login - */

function login_throttled(string $email): bool
{
    $n = db_scalar(
        'SELECT COUNT(*) FROM ' . table('login_attempts') .
        " WHERE email = ? AND created_at > DATE_SUB(NOW(), INTERVAL 15 MINUTE)",
        [$email]
    );
    return (int) $n >= 5;
}

function record_login_attempt(string $email): void
{
    db_insert(
        'INSERT INTO ' . table('login_attempts') . ' (email, ip) VALUES (?,?)',
        [$email, client_ip()]
    );
    // Opportunistic cleanup.
    db_exec('DELETE FROM ' . table('login_attempts') . " WHERE created_at < DATE_SUB(NOW(), INTERVAL 1 DAY)");
}

function clear_login_attempts(string $email): void
{
    db_exec('DELETE FROM ' . table('login_attempts') . ' WHERE email = ?', [$email]);
}

/**
 * Authenticate a user. Returns the user row on success, false on bad
 * credentials, or the strings 'throttled' / 'banned' for those cases.
 * @return array<string, mixed>|string|false
 */
function attempt_login(string $email, string $password): array|string|false
{
    $email = strtolower(trim($email));
    if ($email === '' || $password === '') {
        return false;
    }
    if (login_throttled($email)) {
        return 'throttled';
    }
    $user = db_one('SELECT * FROM ' . table('users') . ' WHERE email = ? LIMIT 1', [$email]);
    if (!$user || !password_verify($password, $user['password'])) {
        record_login_attempt($email);
        return false;
    }
    if ($user['status'] !== 'active') {
        return 'banned';
    }
    clear_login_attempts($email);
    session_regenerate_id(true);
    $_SESSION['user_id'] = (int) $user['id'];
    db_exec('UPDATE ' . table('users') . ' SET last_login_at = NOW() WHERE id = ?', [(int) $user['id']]);
    log_activity('login', 'user', (int) $user['id'], 'Signed in');
    return $user;
}

function logout_user(): void
{
    $u = current_user();
    if ($u) {
        log_activity('logout', 'user', (int) $u['id'], 'Signed out');
    }
    $_SESSION = [];
    if (ini_get('session.use_cookies')) {
        $p = session_get_cookie_params();
        setcookie(session_name(), '', time() - 42000, $p['path'], $p['domain'], $p['secure'], $p['httponly']);
    }
    session_destroy();
}

/* ------------------------------------------------------- subscriptions ---- */

/**
 * The user's currently active subscription row (null when none/expired).
 * @return array<string, mixed>|null
 */
function active_subscription(int $userId): ?array
{
    return db_one(
        "SELECT s.*, p.name AS plan_name, p.slug AS plan_slug, p.max_searches_day,
                p.max_borrows_month, p.duration_days, p.features
         FROM " . table('subscriptions') . " s
         JOIN " . table('plans') . " p ON p.id = s.plan_id
         WHERE s.user_id = ? AND s.status = 'active'
           AND (s.expires_at IS NULL OR s.expires_at > NOW())
         ORDER BY s.expires_at IS NOT NULL, s.expires_at DESC, s.id DESC
         LIMIT 1",
        [$userId]
    );
}

/**
 * Move a user back to the default (free) plan after expiry.
 */
function downgrade_to_default_plan(int $userId): void
{
    db_exec(
        "UPDATE " . table('subscriptions') .
        " SET status = 'expired' WHERE user_id = ? AND status = 'active' AND expires_at IS NOT NULL AND expires_at < NOW()",
        [$userId]
    );
    $defaultId = (int) setting('default_plan_id', '0');
    if ($defaultId <= 0) {
        $defaultId = (int) db_scalar(
            'SELECT id FROM ' . table('plans') . ' WHERE is_default = 1 AND is_active = 1 LIMIT 1'
        );
    }
    if ($defaultId > 0) {
        db_exec('UPDATE ' . table('users') . ' SET plan_id = ? WHERE id = ?', [$defaultId, $userId]);
        // Free plans are always "active" with a far-future expiry.
        $free = db_one(
            'SELECT duration_days FROM ' . table('plans') . ' WHERE id = ? LIMIT 1',
            [$defaultId]
        );
        $expires = ($free && (int) $free['duration_days'] > 0)
            ? date('Y-m-d H:i:s', time() + (int) $free['duration_days'] * 86400)
            : null;
        db_insert(
            'INSERT INTO ' . table('subscriptions') . ' (user_id, plan_id, starts_at, expires_at, status, amount_paid)
             VALUES (?,?,NOW(),?, \'active\', 0)',
            [$userId, $defaultId, $expires]
        );
    }
    notify($userId, 'Subscription ended', 'Your subscription period has ended. Renew a plan to keep unlimited access.', url('user/plans.php'));
}

/**
 * Subscribe the user to a plan, debiting the wallet for paid plans.
 * @return array{ok: bool, error: string}
 */
function subscribe_plan(int $userId, int $planId): array
{
    $plan = db_one('SELECT * FROM ' . table('plans') . ' WHERE id = ? AND is_active = 1 LIMIT 1', [$planId]);
    if (!$plan) {
        return ['ok' => false, 'error' => 'Plan not found.'];
    }
    $price = (float) $plan['price'];
    $duration = (int) $plan['duration_days'];

    $db = db();
    mysqli_query($db, 'START TRANSACTION');
    try {
        // Lock the wallet row to prevent double-spend.
        $wallet = db_one('SELECT balance FROM ' . table('wallets') . ' WHERE user_id = ? FOR UPDATE', [$userId]);
        $balance = $wallet ? (float) $wallet['balance'] : 0.0;
        if ($price > 0 && $balance < $price) {
            mysqli_query($db, 'ROLLBACK');
            return ['ok' => false, 'error' => 'Insufficient wallet balance. Please top up first.'];
        }

        if ($price > 0) {
            $newBalance = round($balance - $price, 2);
            db_exec('UPDATE ' . table('wallets') . ' SET balance = ? WHERE user_id = ?', [$newBalance, $userId]);
            db_insert(
                'INSERT INTO ' . table('transactions') . ' (user_id, type, amount, balance_after, status, note)
                 VALUES (?,?,?,?,?,?)',
                [$userId, 'subscription', -$price, $newBalance, 'completed', 'Plan purchase: ' . $plan['name']]
            );
        }

        // End any current paid subscriptions, then activate the new one.
        db_exec(
            "UPDATE " . table('subscriptions') .
            " SET status = 'cancelled' WHERE user_id = ? AND status = 'active'",
            [$userId]
        );
        $expires = $duration > 0 ? date('Y-m-d H:i:s', time() + $duration * 86400) : null;
        db_insert(
            'INSERT INTO ' . table('subscriptions') . ' (user_id, plan_id, starts_at, expires_at, status, amount_paid)
             VALUES (?,?,NOW(),?,?,?)',
            [$userId, $planId, $expires, 'active', $price]
        );
        db_exec('UPDATE ' . table('users') . ' SET plan_id = ? WHERE id = ?', [$planId, $userId]);

        mysqli_query($db, 'COMMIT');
    } catch (Throwable $ex) {
        mysqli_query($db, 'ROLLBACK');
        return ['ok' => false, 'error' => 'Could not complete the subscription. Please try again.'];
    }

    log_activity('subscribe', 'plan', $planId, 'Subscribed to ' . $plan['name'] . ' for ' . money($price));
    notify($userId, 'Subscription active', 'You are now on the ' . $plan['name'] . ' plan.', url('user/index.php'));
    return ['ok' => true, 'error' => ''];
}

/* -------------------------------------------------------------- limits ---- */

/**
 * Searches used by the user today (0 = unlimited plan).
 */
function searches_used_today(int $userId): int
{
    return (int) db_scalar(
        'SELECT COUNT(*) FROM ' . table('search_history') .
        ' WHERE user_id = ? AND created_at >= CURDATE()',
        [$userId]
    );
}

/**
 * Borrows used by the user this month (0 = unlimited plan).
 */
function borrows_used_month(int $userId): int
{
    return (int) db_scalar(
        'SELECT COUNT(*) FROM ' . table('borrows') .
        ' WHERE user_id = ? AND borrowed_at >= DATE_FORMAT(NOW(), "%Y-%m-01")',
        [$userId]
    );
}

/**
 * Can the user perform one more search today?
 */
function can_search(?array $user): bool
{
    if (!$user) {
        return false;
    }
    $max = (int) ($user['max_searches_day'] ?? 0);
    if ($max <= 0) {
        return true;
    }
    return searches_used_today((int) $user['id']) < $max;
}

/**
 * Can the user borrow one more book this month?
 */
function can_borrow(?array $user): bool
{
    if (!$user) {
        return false;
    }
    $max = (int) ($user['max_borrows_month'] ?? 0);
    if ($max <= 0) {
        return true;
    }
    return borrows_used_month((int) $user['id']) < $max;
}
