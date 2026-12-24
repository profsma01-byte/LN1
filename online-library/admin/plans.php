<?php
/**
 * BookHaven - Admin: subscription plan CRUD.
 */
require __DIR__ . '/../includes/bootstrap.php';
require_admin();

$PAGE_TITLE = 'Plans — Admin · ' . setting('site_name', 'BookHaven');
$BH_ACTIVE = 'plans';

$editId = (int) get('edit', '0');
$editing = $editId > 0 ? db_one('SELECT * FROM ' . table('plans') . ' WHERE id = ?', [$editId]) : null;

if (is_post()) {
    verify_csrf();
    $action = post('action');

    if ($action === 'save') {
        $id = (int) post('plan_id');
        $data = [
            'name'              => post('name'),
            'slug'              => slugify(post('slug') !== '' ? post('slug') : post('name')),
            'price'             => round((float) str_replace([',', ' '], '', post('price', '0')), 2),
            'duration_days'     => max(0, (int) post('duration_days', '30')),
            'max_searches_day'  => max(0, (int) post('max_searches_day', '0')),
            'max_borrows_month' => max(0, (int) post('max_borrows_month', '0')),
            'description'       => post('description'),
            'features'          => post('features'),
            'is_default'        => isset($_POST['is_default']) ? 1 : 0,
            'is_active'         => isset($_POST['is_active']) ? 1 : 0,
            'sort_order'        => (int) post('sort_order', '0'),
        ];
        $errors = [];
        if ($data['name'] === '') {
            $errors[] = 'Plan name is required.';
        }
        if ($data['slug'] === '' || !preg_match('/^[a-z0-9-]+$/', $data['slug'])) {
            $errors[] = 'Slug must be lowercase letters, numbers and dashes.';
        }
        $dup = db_scalar(
            'SELECT id FROM ' . table('plans') . ' WHERE slug = ? AND id <> ? LIMIT 1',
            [$data['slug'], $id]
        );
        if ($dup) {
            $errors[] = 'Another plan already uses that slug.';
        }
        if ($errors) {
            flash('danger', implode(' ', $errors));
            redirect('admin/plans.php' . ($id ? '?edit=' . $id : ''));
        }

        if ($data['is_default']) {
            db_exec('UPDATE ' . table('plans') . ' SET is_default = 0');
        }

        if ($id > 0) {
            db_exec(
                'UPDATE ' . table('plans') . '
                 SET name=?, slug=?, price=?, duration_days=?, max_searches_day=?, max_borrows_month=?,
                     description=?, features=?, is_default=?, is_active=?, sort_order=?
                 WHERE id=?',
                [
                    $data['name'], $data['slug'], $data['price'], $data['duration_days'],
                    $data['max_searches_day'], $data['max_borrows_month'], $data['description'],
                    $data['features'], $data['is_default'], $data['is_active'], $data['sort_order'], $id,
                ]
            );
            log_activity('plan_update', 'plan', $id, $data['name']);
            flash('success', 'Plan “' . $data['name'] . '” updated.');
        } else {
            $newId = (int) db_insert(
                'INSERT INTO ' . table('plans') .
                ' (name, slug, price, duration_days, max_searches_day, max_borrows_month, description, features, is_default, is_active, sort_order)
                 VALUES (?,?,?,?,?,?,?,?,?,?,?)',
                [
                    $data['name'], $data['slug'], $data['price'], $data['duration_days'],
                    $data['max_searches_day'], $data['max_borrows_month'], $data['description'],
                    $data['features'], $data['is_default'], $data['is_active'], $data['sort_order'],
                ]
            );
            log_activity('plan_create', 'plan', $newId, $data['name']);
            flash('success', 'Plan “' . $data['name'] . '” created.');
        }
        redirect('admin/plans.php');
    }

    if ($action === 'delete') {
        $id = (int) post('plan_id');
        $plan = db_one('SELECT * FROM ' . table('plans') . ' WHERE id = ?', [$id]);
        if ($plan) {
            $subs = (int) db_scalar(
                "SELECT COUNT(*) FROM " . table('subscriptions') . " WHERE plan_id = ? AND status = 'active'",
                [$id]
            );
            if ($subs > 0 || (int) $plan['is_default'] === 1) {
                flash('warning', 'Cannot delete: ' . $subs . ' active subscription(s), or it is the default plan. Deactivate it instead.');
            } else {
                db_exec('DELETE FROM ' . table('plans') . ' WHERE id = ?', [$id]);
                log_activity('plan_delete', 'plan', $id, $plan['name']);
                flash('success', 'Plan deleted.');
            }
        }
        redirect('admin/plans.php');
    }
}

$plans = db_all(
    "SELECT p.*,
            (SELECT COUNT(*) FROM " . table('subscriptions') . " s WHERE s.plan_id = p.id) AS total_subs,
            (SELECT COUNT(*) FROM " . table('subscriptions') . " s WHERE s.plan_id = p.id AND s.status = 'active' AND (s.expires_at IS NULL OR s.expires_at > NOW())) AS active_subs
     FROM " . table('plans') . " p
     ORDER BY p.sort_order ASC, p.price ASC"
);

require __DIR__ . '/partials/chrome_top.php';
?>

<div class="mb-4">
  <h1 class="h3 bh-page-title mb-1">Subscription plans</h1>
  <p class="bh-muted mb-0">Pricing, durations and usage limits members see at checkout</p>
</div>

<div class="row g-4">
  <div class="col-lg-5 order-lg-2">
    <!-- Form -->
    <div class="bh-card bh-card-static p-4 position-sticky" style="top:84px">
      <h2 class="h6 fw-bold mb-3"><?= $editing ? 'Edit: ' . e($editing['name']) : 'Create a plan' ?></h2>
      <form method="post">
        <?= csrf_field() ?>
        <input type="hidden" name="action" value="save">
        <input type="hidden" name="plan_id" value="<?= (int) ($editing['id'] ?? 0) ?>">
        <div class="row g-3">
          <div class="col-sm-8">
            <label class="form-label small fw-semibold">Name *</label>
            <input class="form-control" name="name" value="<?= e($editing['name'] ?? '') ?>" required>
          </div>
          <div class="col-sm-4">
            <label class="form-label small fw-semibold">Sort</label>
            <input class="form-control" name="sort_order" value="<?= (int) ($editing['sort_order'] ?? 0) ?>">
          </div>
          <div class="col-sm-6">
            <label class="form-label small fw-semibold">Price (<?= e(setting('currency_code', 'NGN')) ?>)</label>
            <input class="form-control" name="price" inputmode="decimal" value="<?= e((string) ($editing['price'] ?? '0')) ?>">
          </div>
          <div class="col-sm-6">
            <label class="form-label small fw-semibold">Duration (days, 0 = lifetime)</label>
            <input class="form-control" name="duration_days" value="<?= (int) ($editing['duration_days'] ?? 30) ?>">
          </div>
          <div class="col-sm-6">
            <label class="form-label small fw-semibold">Searches/day (0 = ∞)</label>
            <input class="form-control" name="max_searches_day" value="<?= (int) ($editing['max_searches_day'] ?? 0) ?>">
          </div>
          <div class="col-sm-6">
            <label class="form-label small fw-semibold">Borrows/month (0 = ∞)</label>
            <input class="form-control" name="max_borrows_month" value="<?= (int) ($editing['max_borrows_month'] ?? 0) ?>">
          </div>
          <div class="col-12">
            <label class="form-label small fw-semibold">Short description</label>
            <input class="form-control" name="description" value="<?= e($editing['description'] ?? '') ?>">
          </div>
          <div class="col-12">
            <label class="form-label small fw-semibold">Features (one per line)</label>
            <textarea class="form-control" name="features" rows="4"><?= e($editing['features'] ?? '') ?></textarea>
          </div>
          <div class="col-12 d-flex gap-4">
            <div class="form-check">
              <input class="form-check-input" type="checkbox" name="is_default" id="is_default" <?= !empty($editing['is_default']) ? 'checked' : '' ?>>
              <label class="form-check-label small" for="is_default">Default (new sign-ups)</label>
            </div>
            <div class="form-check">
              <input class="form-check-input" type="checkbox" name="is_active" id="is_active" <?= !isset($editing['is_active']) || !empty($editing['is_active']) ? 'checked' : '' ?>>
              <label class="form-check-label small" for="is_active">Active</label>
            </div>
          </div>
          <div class="col-12 d-flex gap-2">
            <button class="btn btn-primary fw-semibold"><?= $editing ? 'Save changes' : 'Create plan' ?></button>
            <?php if ($editing): ?>
              <a href="<?= e(url('admin/plans.php')) ?>" class="btn btn-outline-secondary">Cancel</a>
            <?php endif; ?>
          </div>
        </div>
      </form>
    </div>
  </div>

  <div class="col-lg-7 order-lg-1">
    <div class="bh-card bh-card-static overflow-hidden">
      <div class="table-responsive">
        <table class="table table-hover align-middle mb-0 table-bh">
          <thead class="table-light">
            <tr>
              <th>Plan</th><th>Price</th><th>Duration</th><th>Limits</th><th>Subs</th><th>Status</th><th class="text-end">Actions</th>
            </tr>
          </thead>
          <tbody>
            <?php foreach ($plans as $p): ?>
              <tr class="<?= (int) ($editing['id'] ?? 0) === (int) $p['id'] ? 'table-primary' : '' ?>">
                <td>
                  <strong><?= e($p['name']) ?></strong>
                  <?php if ($p['is_default']): ?><span class="badge text-bg-info ms-1">default</span><?php endif; ?>
                  <div class="small bh-muted">/<?= e($p['slug']) ?></div>
                </td>
                <td class="fw-semibold"><?= (float) $p['price'] > 0 ? e(money($p['price'])) : 'Free' ?></td>
                <td class="small"><?= (int) $p['duration_days'] > 0 ? (int) $p['duration_days'] . ' d' : 'lifetime' ?></td>
                <td class="small">
                  <?= (int) $p['max_searches_day'] > 0 ? (int) $p['max_searches_day'] : '∞' ?> searches/day<br>
                  <?= (int) $p['max_borrows_month'] > 0 ? (int) $p['max_borrows_month'] : '∞' ?> borrows/mo
                </td>
                <td class="small"><?= (int) $p['active_subs'] ?> active<br><span class="bh-muted"><?= (int) $p['total_subs'] ?> total</span></td>
                <td><?= $p['is_active'] ? status_badge('active') : status_badge('cancelled') ?></td>
                <td class="text-end">
                  <div class="btn-group btn-group-sm">
                    <a class="btn btn-outline-primary" href="?edit=<?= (int) $p['id'] ?>"><i class="bi bi-pencil"></i></a>
                    <form method="post" class="d-inline" data-confirm="Delete plan <?= e($p['name']) ?>?">
                      <?= csrf_field() ?>
                      <input type="hidden" name="action" value="delete">
                      <input type="hidden" name="plan_id" value="<?= (int) $p['id'] ?>">
                      <button class="btn btn-outline-danger"><i class="bi bi-trash3"></i></button>
                    </form>
                  </div>
                </td>
              </tr>
            <?php endforeach; ?>
            <?php if (!$plans): ?>
              <tr><td colspan="7" class="text-center py-4 bh-muted">No plans yet — create the first one.</td></tr>
            <?php endif; ?>
          </tbody>
        </table>
      </div>
    </div>
    <div class="alert alert-light border small mt-3 mb-0">
      <i class="bi bi-info-circle me-1"></i>Members subscribe from their wallet. Limits of <strong>0</strong> mean unlimited.
      Changing a plan does not affect existing subscriptions until they renew.
    </div>
  </div>
</div>

<?php require __DIR__ . '/partials/chrome_bottom.php'; ?>
