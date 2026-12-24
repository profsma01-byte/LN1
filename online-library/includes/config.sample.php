<?php
/**
 * BookHaven - Configuration sample.
 * The web installer (install/index.php) generates includes/config.php for you.
 * Copy this file to config.php for manual/command-line installs.
 */

// --- Database (MySQL / MariaDB on your cPanel host) ---
define('DB_HOST', 'localhost');
define('DB_PORT', 3306);
define('DB_NAME', 'your_cpanel_db');
define('DB_USER', 'your_cpanel_user');
define('DB_PASS', 'your_cpanel_password');
define('TABLE_PREFIX', 'ol_');

// --- Application ---
define('APP_INSTALLED', true);          // set by installer
define('APP_SECRET', 'change-me-to-a-long-random-string');
define('APP_DEBUG', false);             // true only while troubleshooting

// Optional: force the base URL if auto-detection fails (no trailing slash)
// e.g. 'https://yourdomain.com/library'
// define('FORCE_BASE_URL', '');
