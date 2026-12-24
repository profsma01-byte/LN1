<?php
/**
 * BookHaven - Global helper functions.
 */

/* ---------------------------------------------------------------- output -- */

/**
 * HTML-escape for safe output.
 */
function e($value): string
{
    return htmlspecialchars((string) $value, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}

/**
 * Build an application URL: url('user/search.php') -> /subdir/user/search.php
 */
function url(string $path = ''): string
{
    global $BASE_URL;
    $base = isset($BASE_URL) ? $BASE_URL : '';
    if ($path === '') {
        return $base === '' ? '/' : $base . '/';
    }
    if (preg_match('#^(https?:)?//#', $path) || strpos($path, 'mailto:') === 0) {
        return $path;
    }
    return $base . '/' . ltrim($path, '/');
}

/**
 * Asset URL under /assets.
 */
function asset(string $path): string
{
    return url('assets/' . ltrim($path, '/'));
}

/**
 * Redirect and stop execution.
 */
function redirect(string $path): void
{
    header('Location: ' . url($path));
    exit;
}

/**
 * Current request is POST?
 */
function is_post(): bool
{
    return ($_SERVER['REQUEST_METHOD'] ?? 'GET') === 'POST';
}

/**
 * Read a POST field (trimmed).
 */
function post(string $key, $default = ''): string
{
    $v = $_POST[$key] ?? $default;
    return is_string($v) ? trim($v) : $default;
}

/**
 * Read a GET field (trimmed).
 */
function get(string $key, $default = ''): string
{
    $v = $_GET[$key] ?? $default;
    return is_string($v) ? trim($v) : $default;
}

/**
 * Send a JSON response and stop.
 */
function json_out($data, int $status = 200): void
{
    http_response_code($status);
    header('Content-Type: application/json; charset=utf-8');
    echo json_encode($data, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    exit;
}

/* --------------------------------------------------------------- strings -- */

/**
 * URL-friendly slug.
 */
function slugify(string $text): string
{
    $text = strtolower(trim($text));
    $text = preg_replace('/[^a-z0-9]+/', '-', $text);
    return trim($text, '-');
}

/**
 * Truncate with ellipsis.
 */
function str_limit(string $text, int $limit = 120): string
{
    $text = trim($text);
    if (mb_strlen($text) <= $limit) {
        return $text;
    }
    return rtrim(mb_substr($text, 0, $limit)) . '…';
}

/**
 * First letters of words (avatar badge).
 */
function initials(string $name): string
{
    $parts = preg_split('/\s+/', trim($name));
    $out = '';
    foreach (array_slice($parts, 0, 2) as $p) {
        $out .= mb_strtoupper(mb_substr($p, 0, 1));
    }
    return $out !== '' ? $out : '?';
}

/**
 * Random URL-safe token.
 */
function random_token(int $bytes = 32): string
{
    return bin2hex(random_bytes($bytes));
}

/**
 * Validate an email address.
 */
function is_email(string $email): bool
{
    return (bool) filter_var($email, FILTER_VALIDATE_EMAIL);
}

/* --------------------------------------------------------------- formats -- */

/**
 * Format money using site currency settings.
 */
function money($amount): string
{
    $symbol = setting('currency_symbol', '₦');
    return $symbol . number_format((float) $amount, 2);
}

/**
 * Format a datetime for display.
 */
function dt(?string $datetime, bool $withTime = true): string
{
    if (!$datetime) {
        return '—';
    }
    $ts = strtotime($datetime);
    if ($ts === false) {
        return '—';
    }
    return date($withTime ? 'M j, Y g:i A' : 'M j, Y', $ts);
}

/**
 * Human "time ago".
 */
function time_ago(?string $datetime): string
{
    if (!$datetime) {
        return '—';
    }
    $diff = time() - strtotime($datetime);
    if ($diff < 0) {
        $diff = 0;
    }
    $units = [
        31536000 => 'year',
        2592000  => 'month',
        604800   => 'week',
        86400    => 'day',
        3600     => 'hour',
        60       => 'minute',
    ];
    foreach ($units as $secs => $label) {
        if ($diff >= $secs) {
            $n = (int) floor($diff / $secs);
            return $n . ' ' . $label . ($n > 1 ? 's' : '') . ' ago';
        }
    }
    return 'just now';
}

/* --------------------------------------------------------------- flash ---- */

/**
 * Queue a flash message for the next page load.
 */
function flash(string $type, string $message): void
{
    $_SESSION['flash'][] = ['type' => $type, 'message' => $message];
}

/**
 * Pull and clear all flash messages.
 * @return array<int, array{type: string, message: string}>
 */
function pull_flashes(): array
{
    $items = $_SESSION['flash'] ?? [];
    unset($_SESSION['flash']);
    return $items;
}

/* --------------------------------------------------------------- logging -- */

/**
 * Record an activity-log entry (powers the admin dashboard).
 */
function log_activity(string $action, ?string $entity = null, ?int $entityId = null, ?string $details = null): void
{
    $user = function_exists('current_user') ? current_user() : null;
    $sql = 'INSERT INTO ' . table('activity_logs') .
        ' (user_id, actor_name, role, action, entity, entity_id, details, ip, user_agent) VALUES (?,?,?,?,?,?,?,?,?)';
    db_insert($sql, [
        $user['id'] ?? null,
        $user['name'] ?? 'guest',
        $user['role'] ?? null,
        $action,
        $entity,
        $entityId,
        $details !== null ? mb_substr($details, 0, 490) : null,
        client_ip(),
        mb_substr($_SERVER['HTTP_USER_AGENT'] ?? '', 0, 250),
    ]);
}

/**
 * Queue an in-app notification for a user.
 */
function notify(int $userId, string $title, string $message, ?string $link = null): void
{
    db_insert(
        'INSERT INTO ' . table('notifications') . ' (user_id, title, message, link) VALUES (?,?,?,?)',
        [$userId, mb_substr($title, 0, 185), mb_substr($message, 0, 490), $link]
    );
}

function client_ip(): string
{
    return substr($_SERVER['REMOTE_ADDR'] ?? '0.0.0.0', 0, 45);
}

function user_agent(): string
{
    return substr($_SERVER['HTTP_USER_AGENT'] ?? '', 0, 250);
}

/* ------------------------------------------------------------- settings --- */

/**
 * Get a setting value (settings are loaded in settings.php).
 */
function setting(string $key, string $default = ''): string
{
    $all = settings_all();
    return array_key_exists($key, $all) && $all[$key] !== null && $all[$key] !== ''
        ? (string) $all[$key]
        : $default;
}

/* ------------------------------------------------------------- upload ----- */

/**
 * Save an uploaded file (image/PDF proof, cover). Returns stored filename or null.
 * @param array<string, mixed> $file entry from $_FILES
 */
function save_upload(array $file, string $subdir, array $allowedMimes, int $maxBytes = 3145728): ?string
{
    if (!isset($file['error']) || is_array($file['error'])) {
        return null;
    }
    if ($file['error'] !== UPLOAD_ERR_OK) {
        return null;
    }
    if ((int) $file['size'] <= 0 || (int) $file['size'] > $maxBytes) {
        return null;
    }
    $tmp = $file['tmp_name'];
    if (!is_uploaded_file($tmp)) {
        return null;
    }
    $mime = function_exists('finfo_open')
        ? (new finfo(FILEINFO_MIME_TYPE))->file($tmp)
        : (function_exists('mime_content_type') ? mime_content_type($tmp) : '');
    if (!in_array($mime, $allowedMimes, true)) {
        return null;
    }
    $ext = [
        'image/jpeg' => 'jpg',
        'image/png'  => 'png',
        'image/webp' => 'webp',
        'application/pdf' => 'pdf',
    ][$mime] ?? 'bin';
    $dir = APP_ROOT . '/uploads/' . $subdir;
    if (!is_dir($dir)) {
        @mkdir($dir, 0755, true);
    }
    $name = date('Ymd') . '_' . random_token(8) . '.' . $ext;
    if (!move_uploaded_file($tmp, $dir . '/' . $name)) {
        return null;
    }
    @chmod($dir . '/' . $name, 0644);
    return $name;
}

/* ------------------------------------------------------------- pagination - */

/**
 * Render Bootstrap pagination links.
 */
function paginate_html(int $page, int $pages, string $queryString): string
{
    if ($pages <= 1) {
        return '';
    }
    $html = '<nav aria-label="Page navigation"><ul class="pagination pagination-sm justify-content-center mb-0">';
    $mk = function (int $p, string $label, bool $disabled = false, bool $active = false) use ($queryString) {
        $cls = 'page-item' . ($disabled ? ' disabled' : '') . ($active ? ' active' : '');
        $href = $disabled ? '#' : '?' . str_replace(['%page%', '{page}'], (string) $p, $queryString);
        return '<li class="' . $cls . '"><a class="page-link" href="' . e($href) . '">' . $label . '</a></li>';
    };
    $html .= $mk(max(1, $page - 1), '&laquo;', $page <= 1);
    $start = max(1, $page - 2);
    $end = min($pages, $page + 2);
    if ($start > 1) {
        $html .= $mk(1, '1');
        if ($start > 2) {
            $html .= '<li class="page-item disabled"><span class="page-link">…</span></li>';
        }
    }
    for ($p = $start; $p <= $end; $p++) {
        $html .= $mk($p, (string) $p, false, $p === $page);
    }
    if ($end < $pages) {
        if ($end < $pages - 1) {
            $html .= '<li class="page-item disabled"><span class="page-link">…</span></li>';
        }
        $html .= $mk($pages, (string) $pages);
    }
    $html .= $mk(min($pages, $page + 1), '&raquo;', $page >= $pages);
    $html .= '</ul></nav>';
    return $html;
}

/* ------------------------------------------------------------- misc ------- */

/**
 * Status badge HTML.
 */
function status_badge(string $status): string
{
    $map = [
        'active'   => 'success',
        'available'=> 'success',
        'approved' => 'success',
        'completed'=> 'success',
        'pending'  => 'warning',
        'requested'=> 'info',
        'expired'  => 'secondary',
        'rejected' => 'danger',
        'banned'   => 'danger',
        'cancelled'=> 'secondary',
        'archived' => 'secondary',
    ];
    $color = $map[$status] ?? 'secondary';
    return '<span class="badge text-bg-' . $color . '">' . e(ucfirst($status)) . '</span>';
}
