<?php
/**
 * BookHaven - Search suggestions (JSON) for the live search box.
 */
require __DIR__ . '/../includes/bootstrap.php';

if (!is_logged_in()) {
    json_out(['items' => []], 401);
}

$q = get('q');
if (mb_strlen($q) < 2) {
    json_out(['items' => []]);
}

// Neutralise LIKE wildcards typed by the user (placeholders handle escaping).
$like = '%' . str_replace(['\\', '%', '_'], ['\\\\', '\\%', '\\_'], $q) . '%';

$titles = db_all(
    "SELECT title FROM " . table('books') . "
     WHERE status IN ('available','requested') AND title LIKE ?
     ORDER BY borrow_count DESC, title ASC LIMIT 6",
    [$like]
);
$authors = db_all(
    "SELECT DISTINCT author FROM " . table('books') . "
     WHERE author LIKE ? AND author <> ''
     ORDER BY author ASC LIMIT 3",
    [$like]
);

$items = [];
foreach (array_merge($titles, $authors) as $row) {
    $val = reset($row);
    if ($val && !in_array($val, $items, true)) {
        $items[] = $val;
    }
}

json_out(['items' => $items]);
