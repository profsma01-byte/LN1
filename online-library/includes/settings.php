<?php
/**
 * BookHaven - Settings loader (key/value table).
 */

/**
 * All settings as an associative array (loaded once per request).
 * @return array<string, string|null>
 */
function settings_all(bool $reload = false): array
{
    static $cache = null;
    if ($reload) {
        $cache = null;
    }
    if ($cache !== null) {
        return $cache;
    }
    $cache = [];
    $rows = db_all('SELECT k, v FROM ' . table('settings'));
    foreach ($rows as $row) {
        $cache[$row['k']] = $row['v'];
    }
    return $cache;
}

/**
 * Persist a setting value (upsert) and refresh the request cache.
 */
function save_setting(string $key, ?string $value): void
{
    db_insert(
        'INSERT INTO ' . table('settings') . ' (k, v) VALUES (?,?) ON DUPLICATE KEY UPDATE v = VALUES(v)',
        [$key, $value]
    );
    settings_all(true);
}
