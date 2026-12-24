<?php
/**
 * BookHaven - Application bootstrap.
 * Include this at the top of every page:
 *   require __DIR__ . '/../includes/bootstrap.php';   (from user/, admin/, api/, install/)
 *   require __DIR__ . '/includes/bootstrap.php';      (from the site root)
 */

// --------------------------------------------------------------- base URL --
if (!defined('APP_ROOT')) {
    define('APP_ROOT', dirname(__DIR__));
}

function ol_detect_base_url(): string
{
    if (defined('FORCE_BASE_URL') && FORCE_BASE_URL !== '') {
        return rtrim(FORCE_BASE_URL, '/');
    }
    $script = $_SERVER['SCRIPT_NAME'] ?? '/index.php';
    $markers = ['/user/', '/admin/', '/api/', '/install/'];
    foreach ($markers as $marker) {
        $pos = strpos($script, $marker);
        if ($pos !== false) {
            return rtrim(substr($script, 0, $pos + 1), '/');
        }
    }
    $dir = str_replace('\\', '/', dirname($script));
    return $dir === '/' || $dir === '.' ? '' : rtrim($dir, '/');
}
$BASE_URL = ol_detect_base_url();

// -------------------------------------------------------------- installed? --
$configFile = APP_ROOT . '/includes/config.php';
if (!is_file($configFile)) {
    if (strpos($_SERVER['SCRIPT_NAME'] ?? '', '/install/') === false) {
        header('Location: ' . $BASE_URL . '/install/index.php');
        exit;
    }
    // Installer pages continue without config.
    define('APP_INSTALLED', false);
    return;
}
require $configFile;

if (!defined('APP_INSTALLED') || !APP_INSTALLED) {
    if (strpos($_SERVER['SCRIPT_NAME'] ?? '', '/install/') === false) {
        header('Location: ' . $BASE_URL . '/install/index.php');
        exit;
    }
    return;
}

// ------------------------------------------------------------------ errors --
ini_set('display_errors', defined('APP_DEBUG') && APP_DEBUG ? '1' : '0');
ini_set('log_errors', '1');
error_reporting(E_ALL);

// ---------------------------------------------------------------- includes --
require_once APP_ROOT . '/includes/functions.php';
require_once APP_ROOT . '/includes/db.php';
require_once APP_ROOT . '/includes/settings.php';
require_once APP_ROOT . '/includes/auth.php';
require_once APP_ROOT . '/includes/ai.php';

// ---------------------------------------------------------------- session ---
auth_start();

// Maintenance mode (admins always pass through).
if (setting('maintenance_mode', '0') === '1' && !is_admin()) {
    http_response_code(503);
    include APP_ROOT . '/includes/maintenance.php';
    exit;
}
