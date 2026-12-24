<?php
/**
 * BookHaven - Procedural MySQL (mysqli) data layer.
 * Every query in the application goes through these helpers.
 */

if (!function_exists('mysqli_connect')) {
    die('The mysqli PHP extension is required. Please enable it in cPanel => Select PHP Version.');
}

/**
 * Open (and reuse) the MySQL connection.
 * @return mysqli
 */
function db()
{
    static $conn = null;
    if ($conn instanceof mysqli) {
        return $conn;
    }

    mysqli_report(MYSQLI_REPORT_OFF);
    $conn = @mysqli_connect(DB_HOST, DB_USER, DB_PASS, DB_NAME, (int) DB_PORT);
    if (!$conn) {
        if (defined('APP_DEBUG') && APP_DEBUG) {
            die('Database connection failed: ' . htmlspecialchars(mysqli_connect_error()));
        }
        http_response_code(500);
        die('Could not connect to the database. Please check includes/config.php and try again.');
    }
    mysqli_set_charset($conn, 'utf8mb4');
    return $conn;
}

/**
 * Build the parameter type string for bind_param().
 */
function db_types(array $params): string
{
    $types = '';
    foreach ($params as $p) {
        if (is_int($p)) {
            $types .= 'i';
        } elseif (is_float($p)) {
            $types .= 'd';
        } else {
            $types .= 's';
        }
    }
    return $types;
}

/**
 * Run a query. Parameters are interpolated with strict typing + escaping and
 * the statement is sent through the text protocol.
 *
 * NOTE: we deliberately avoid mysqli prepared statements here. Besides being
 * unnecessary for this app's query shapes, the text protocol is the most
 * portable path across exotic/embedded SAPIs (some wasm builds have known
 * mysqlnd prepared-statement bugs), and escaping is applied with
 * mysqli_real_escape_string so safety is equivalent for these queries.
 * @return mysqli_result|bool
 */
function db_run(string $sql, array $params = [])
{
    $db = db();
    if (!$params) {
        return mysqli_query($db, $sql);
    }
    $i = 0;
    $n = count($params);
    $sql2 = preg_replace_callback('/\?/', function () use (&$i, $n, $params, $db) {
        if ($i >= $n) {
            return '?';
        }
        $v = $params[$i++];
        if ($v === null) {
            return 'NULL';
        }
        if (is_int($v)) {
            return (string) $v;
        }
        if (is_float($v)) {
            return sprintf('%.16G', $v);
        }
        if (is_bool($v)) {
            return $v ? '1' : '0';
        }
        return "'" . mysqli_real_escape_string($db, (string) $v) . "'";
    }, $sql);
    return mysqli_query($db, $sql2);
}

/**
 * Fetch all rows of a SELECT as associative arrays.
 * @return array<int, array<string, mixed>>
 */
function db_all(string $sql, array $params = []): array
{
    $res = db_run($sql, $params);
    if ($res === false) {
        if (defined('APP_DEBUG') && APP_DEBUG) {
            die('Query error: ' . htmlspecialchars(mysqli_error(db())) . ' | SQL: ' . htmlspecialchars($sql));
        }
        return [];
    }
    if ($res === true) { // non-result query passed by mistake
        return [];
    }
    $rows = [];
    if ($res instanceof mysqli_stmt) {
        // Prepared statements need mysqlnd (standard on all cPanel PHP builds).
        $result = mysqli_stmt_get_result($res);
        if ($result === false) {
            mysqli_stmt_close($res);
            die('PHP was built without the mysqlnd driver. Please enable it in cPanel > Select PHP Version.');
        }
        while ($row = mysqli_fetch_assoc($result)) {
            $rows[] = $row;
        }
        mysqli_free_result($result);
        mysqli_stmt_close($res);
    } else {
        while ($row = mysqli_fetch_assoc($res)) {
            $rows[] = $row;
        }
        mysqli_free_result($res);
    }
    return $rows;
}

/**
 * Fetch a single row (or null).
 * @return array<string, mixed>|null
 */
function db_one(string $sql, array $params = []): ?array
{
    $rows = db_all($sql, $params);
    return $rows ? $rows[0] : null;
}

/**
 * Fetch the first column of the first row (or null).
 */
function db_scalar(string $sql, array $params = [])
{
    $row = db_one($sql, $params);
    if ($row === null) {
        return null;
    }
    return reset($row);
}

/**
 * Execute a write query. Returns affected rows, or false on failure.
 * @return int|bool
 */
function db_exec(string $sql, array $params = [])
{
    $res = db_run($sql, $params);
    if ($res === false) {
        if (defined('APP_DEBUG') && APP_DEBUG) {
            die('Query error: ' . htmlspecialchars(mysqli_error(db())) . ' | SQL: ' . htmlspecialchars($sql));
        }
        return false;
    }
    $affected = ($res instanceof mysqli_stmt) ? mysqli_stmt_affected_rows($res) : mysqli_affected_rows(db());
    if ($res instanceof mysqli_stmt) {
        mysqli_stmt_close($res);
    }
    return (int) $affected;
}

/**
 * Execute an INSERT. Returns the new insert id, or false on failure.
 * @return int|bool
 */
function db_insert(string $sql, array $params = [])
{
    $res = db_run($sql, $params);
    if ($res === false) {
        if (defined('APP_DEBUG') && APP_DEBUG) {
            die('Query error: ' . htmlspecialchars(mysqli_error(db())) . ' | SQL: ' . htmlspecialchars($sql));
        }
        return false;
    }
    $id = mysqli_insert_id(db());
    if ($res instanceof mysqli_stmt) {
        mysqli_stmt_close($res);
    }
    return (int) $id;
}

/**
 * Escape a string for literal SQL use (only where a placeholder is impractical).
 */
function db_escape(string $value): string
{
    return mysqli_real_escape_string(db(), $value);
}

/**
 * Run several statements separated by ';' (used by the installer to import database.sql).
 * @return array{ok: bool, error: string}
 */
function db_multi(string $sql): array
{
    $db = db();
    // Strip comment lines so mysqli_query handles the script cleanly.
    $sql = preg_replace('/^\s*--.*$/m', '', $sql);
    if (mysqli_multi_query($db, $sql)) {
        do {
            if ($res = mysqli_store_result($db)) {
                mysqli_free_result($res);
            }
        } while (mysqli_more_results($db) && mysqli_next_result($db));
        if (mysqli_errno($db)) {
            return ['ok' => false, 'error' => mysqli_error($db)];
        }
        return ['ok' => true, 'error' => ''];
    }
    return ['ok' => false, 'error' => mysqli_error($db)];
}

/**
 * Return table name with the configured prefix (TABLE_PREFIX).
 */
function table(string $name): string
{
    return TABLE_PREFIX . $name;
}
