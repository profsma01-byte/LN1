<?php
/**
 * BookHaven - Subscription plans (paid from wallet).
 */
require __DIR__ . '/../includes/bootstrap.php';
require_login();

$user = current_user();
$uid = (int) $user['id'];
$PAGE_TITLE = 'Plans — ' . setting('site_name', 'BookHaven');
$BH_ACTIVE = 'plans';

$balance = (float) db_scalar('SELECT balance FROM ' . table('wallets') . ' WHERE user_id = ?', [$uid]);
$sub = active_subscription($uid);
$currentPlanId = (int) ($user['plan_id'] ?? 0);

$plans = db_all(
    'SELECT * FROM ' . table('plans') . ' WHERE is_active = 1 ORDER BY sort_order ASC, price ASC'
);

$errors = [];
if (is_post() && post('action') === 'subscribe') {
    verify_csrf();
    $planId = (int) post('plan_id');
    if ($planId === $currentPlanId && $sub) {
        $errors[] = 'You are already on this plan.';
    } else {
        $outcome = subscribe_plan($uid, $planId);
        if ($outcome['ok']) {
            $planName = db_scalar('SELECT name FROM ' . table('plans') . ' WHERE id = ?', [$planId]);
            flash('success', 'You are now subscribed to ' . $planName . '. Enjoy reading!');
            redirect('user/plans.php');
        }
        $errors[] = $outcome['error'];
    }
}

$usage = [
    'searches' => searches_used_today($uid),
    'search_max' => (int) ($user['max_searches_day'] ?? 0),
    'borrows' => borrows_used_month($uid),
    'borrow_max' => (int) ($user['max_borrows_month'] ?? 0),
];

require __DIR__ . '/partials/layout_top.php';
?>

<div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-4">
  <div>
    <h1 class="h3 bh-page-title mb-1">Subscription plans</h1>
    <p class="bh-muted mb-0">Pay from your wallet — fund it with a local bank transfer any time</p>
  </div>
  <div class="bh-card bh-card-static px-3 py-2">
    <span class="small bh-muted me-2">Wallet</span>
    <strong><?= e(money($balance)) ?></strong>
    <a href="<?= e(url('user/wallet.php')) ?>" class="btn btn-sm btn-warning ms-2">Top up</a>
  </div>
</div>

<?php if ($errors): ?>
  <div class="alert alert-danger py-2"><?php foreach ($errors as $err): ?><div><?= e($err) ?></div><?php endforeach; ?></div>
<?php endif; ?>

<?php if ($sub): ?>
  <div class="bh-card p-4 mb-4 bh-card-static" style="background:linear-gradient(135deg,#ecfdf5,#e0f2fe)">
    <div class="d-flex flex-wrap justify-content-between align-items-center gap-3">
      <div>
        <div class="small text-uppercase text-muted fw-bold">Current subscription</div>
        <div class="fs-5 fw-bold mt-1"><?= e($sub['plan_name']) ?> · <?= e(money($sub['amount_paid'])) ?></div>
        <div class="small bh-muted">
          <?= $sub['expires_at'] ? 'Expires ' . e(dt($sub['expires_at'])) : 'Lifetime access' ?>
          · started <?= e(dt($sub['starts_at'], false)) ?>
        </div>
      </div>
      <div class="small">
        <div>Searches today: <strong><?= $usage['search_max'] > 0 ? $usage['searches'] . '/' . $usage['search_max'] : 'unlimited' ?></strong></div>
        <div>Borrows this month: <strong><?= $usage['borrow_max'] > 0 ? $usage['borrows'] . '/' . $usage['borrow_max'] : 'unlimited' ?></strong></div>
      </div>
    </div>
  </div>
<?php endif; ?>

<div class="row g-4 justify-content-center">
  <?php foreach ($plans as $i => $plan): ?>
    <?php
      $isCurrent = (int) $plan['id'] === $currentPlanId && $sub;
      $isPopular = (int) $plan['price'] > 0 && $i === 1;
      $canAfford = $balance >= (float) $plan['price'];
      $unlimited = (int) $plan['max_searches_day'] === 0;
    ?>
    <div class="col-md-6 col-xl-3">
      <div class="bh-card p-4 h-100 position-relative d-flex flex-column <?= $isPopular ? 'bh-plan-featured' : '' ?>">
        <?php if ($isPopular): ?><span class="bh-plan-flag">Most popular</span><?php endif; ?>
        <h2 class="h5 fw-bold"><?= e($plan['name']) ?></h2>
        <div class="bh-price mt-2">
          <?= (float) $plan['price'] > 0 ? e(money($plan['price'])) : 'Free' ?>
          <small>/ <?= (int) $plan['duration_days'] > 0 ? (int) $plan['duration_days'] . ' days' : 'lifetime' ?></small>
        </div>
        <p class="small bh-muted mt-2"><?= e($plan['description'] ?? '') ?></p>

        <ul class="bh-feature-list mt-2 mb-4 flex-grow-1">
          <li><i class="bi bi-check2-circle"></i><?= $unlimited ? 'Unlimited' : (int) $plan['max_searches_day'] ?> searches per day</li>
          <li><i class="bi bi-check2-circle"></i><?= (int) $plan['max_borrows_month'] === 0 ? 'Unlimited' : (int) $plan['max_borrows_month'] ?> borrows per month</li>
          <?php foreach (array_filter(array_map('trim', explode("\n", (string) $plan['features']))) as $feat): ?>
            <li><i class="bi bi-check2-circle"></i><?= e($feat) ?></li>
          <?php endforeach; ?>
        </ul>

        <?php if ($isCurrent): ?>
          <button class="btn btn-success w-100" disabled><i class="bi bi-check2-all me-1"></i>Your current plan</button>
        <?php elseif ((float) $plan['price'] > 0 && !$canAfford): ?>
          <a href="<?= e(url('user/wallet.php')) ?>" class="btn btn-outline-warning w-100 fw-semibold">Top up <?= e(money((float) $plan['price'] - $balance)) ?> more</a>
        <?php else: ?>
          <form method="post">
            <?= csrf_field() ?>
            <input type="hidden" name="action" value="subscribe">
            <input type="hidden" name="plan_id" value="<?= (int) $plan['id'] ?>">
            <button class="btn <?= $isPopular ? 'btn-warning' : 'btn-primary' ?> w-100 fw-semibold"
                    data-confirm="Subscribe to <?= e($plan['name']) ?> for <?= e(money($plan['price'])) ?> from your wallet?">
              <?= (float) $plan['price'] > 0 ? 'Subscribe now' : 'Switch to free plan' ?>
            </button>
          </form>
        <?php endif; ?>
      </div>
    </div>
  <?php endforeach; ?>
</div>

<div class="bh-card bh-card-static p-4 mt-4 small">
  <i class="bi bi-info-circle me-1 text-primary"></i>
  <strong>How payment works:</strong> top up your wallet with a local bank transfer (authenticated by an admin),
  then subscribe instantly from this page — no card details are ever stored.
  <?php if ($sub && $sub['expires_at']): ?>Your current plan renews automatically only when you subscribe again; you keep access until <?= e(dt($sub['expires_at'])) ?>.<?php endif; ?>
</div>

<?php require __DIR__ . '/partials/layout_bottom.php'; ?>
