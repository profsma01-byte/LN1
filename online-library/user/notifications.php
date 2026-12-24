<?php
/**
 * BookHaven - In-app notifications.
 */
require __DIR__ . '/../includes/bootstrap.php';
require_login();

$user = current_user();
$uid = (int) $user['id'];
$PAGE_TITLE = 'Notifications — ' . setting('site_name', 'BookHaven');
$BH_ACTIVE = 'notifications';

// Open a single notification.
if (($readId = (int) get('read', '0')) > 0) {
    db_exec(
        'UPDATE ' . table('notifications') . ' SET is_read = 1 WHERE id = ? AND user_id = ?',
        [$readId, $uid]
    );
    $link = db_scalar(
        'SELECT link FROM ' . table('notifications') . ' WHERE id = ? AND user_id = ?',
        [$readId, $uid]
    );
    if ($link) {
        redirect(ltrim((string) $link, '/'));
    }
    redirect('user/notifications.php');
}

// Mark all read.
if (is_post() && post('action') === 'read_all') {
    verify_csrf();
    db_exec('UPDATE ' . table('notifications') . ' SET is_read = 1 WHERE user_id = ?', [$uid]);
    flash('success', 'All notifications marked as read.');
    redirect('user/notifications.php');
}

$notifications = db_all(
    'SELECT * FROM ' . table('notifications') . ' WHERE user_id = ? ORDER BY id DESC LIMIT 50',
    [$uid]
);
$unread = (int) db_scalar(
    'SELECT COUNT(*) FROM ' . table('notifications') . ' WHERE user_id = ? AND is_read = 0',
    [$uid]
);

require __DIR__ . '/partials/layout_top.php';
?>

<div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-4">
  <div>
    <h1 class="h3 bh-page-title mb-1">Notifications</h1>
    <p class="bh-muted mb-0"><?= $unread ?> unread · updates about requests, top-ups, plans and the library</p>
  </div>
  <?php if ($unread > 0): ?>
    <form method="post">
      <?= csrf_field() ?>
      <input type="hidden" name="action" value="read_all">
      <button class="btn btn-outline-primary btn-sm"><i class="bi bi-check2-all me-1"></i>Mark all read</button>
    </form>
  <?php endif; ?>
</div>

<?php if (!$notifications): ?>
  <div class="bh-empty">
    <i class="bi bi-bell"></i>
    <h2 class="h5 fw-bold mb-2">You are all caught up</h2>
    <p class="mb-0">Request updates, top-up verdicts and plan alerts will land here.</p>
  </div>
<?php else: ?>
  <div class="bh-card bh-card-static overflow-hidden">
    <?php foreach ($notifications as $n): ?>
      <a class="d-flex gap-3 p-3 border-bottom text-body <?= $n['is_read'] ? '' : 'bg-primary-subtle' ?>"
         href="<?= e(url('user/notifications.php?read=' . (int) $n['id'])) ?>">
        <span class="bh-avatar" style="width:38px;height:38px;font-size:.9rem;background:<?= $n['is_read'] ? '#cbd5e1' : '' ?>">
          <i class="bi <?= $n['is_read'] ? 'bi-envelope-open' : 'bi-envelope-plus' ?>"></i>
        </span>
        <span class="flex-grow-1">
          <span class="d-flex justify-content-between gap-2">
            <strong class="small"><?= e($n['title']) ?></strong>
            <span class="tiny bh-muted" style="font-size:.72rem;white-space:nowrap"><?= e(time_ago($n['created_at'])) ?></span>
          </span>
          <span class="small bh-muted d-block"><?= e($n['message']) ?></span>
        </span>
      </a>
    <?php endforeach; ?>
  </div>
<?php endif; ?>

<?php require __DIR__ . '/partials/layout_bottom.php'; ?>
