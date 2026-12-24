<?php
/** BookHaven - Sign out. */
require __DIR__ . '/includes/bootstrap.php';

$user = current_user();
if ($user) {
    log_activity('logout', 'user', (int) $user['id'], 'Signed out');
}

// Keep the session alive only to carry the goodbye flash message.
$_SESSION = [];
session_regenerate_id(true);
$_SESSION['flash'] = [['type' => 'success', 'message' => 'You have been signed out. See you soon!']];

header('Location: ' . url('index.php'));
exit;
