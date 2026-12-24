<?php
/**
 * BookHaven - Admin: site, banking and AI settings.
 */
require __DIR__ . '/../includes/bootstrap.php';
require_admin();

$PAGE_TITLE = 'Settings — Admin · ' . setting('site_name', 'BookHaven');
$BH_ACTIVE = 'settings';

if (is_post()) {
    verify_csrf();
    $section = post('section');

    if ($section === 'general') {
        save_setting('site_name', post('site_name') !== '' ? post('site_name') : 'BookHaven');
        save_setting('site_tagline', post('site_tagline'));
        save_setting('currency_symbol', post('currency_symbol') !== '' ? post('currency_symbol') : '₦');
        save_setting('currency_code', strtoupper(post('currency_code')) !== '' ? strtoupper(post('currency_code')) : 'NGN');
        save_setting('support_email', post('support_email'));
        save_setting('registration_open', isset($_POST['registration_open']) ? '1' : '0');
        save_setting('maintenance_mode', isset($_POST['maintenance_mode']) ? '1' : '0');
        $defaultPlan = (int) post('default_plan_id');
        if ($defaultPlan > 0 && db_scalar('SELECT id FROM ' . table('plans') . ' WHERE id = ?', [$defaultPlan])) {
            save_setting('default_plan_id', (string) $defaultPlan);
        }
        log_activity('settings', 'settings', null, 'General settings updated');
        flash('success', 'General settings saved.');
        redirect('admin/settings.php');
    }

    if ($section === 'banking') {
        save_setting('bank_name', post('bank_name'));
        save_setting('bank_account_name', post('bank_account_name'));
        save_setting('bank_account_number', post('bank_account_number'));
        save_setting('transfer_instructions', post('transfer_instructions'));
        log_activity('settings', 'settings', null, 'Banking settings updated');
        flash('success', 'Banking details saved — members see them on the wallet page.');
        redirect('admin/settings.php');
    }

    if ($section === 'ai') {
        $mode = post('ai_mode') === 'api' ? 'api' : 'builtin';
        save_setting('ai_mode', $mode);
        save_setting('ai_api_key', post('ai_api_key'));
        save_setting('ai_model', post('ai_model') !== '' ? post('ai_model') : 'gpt-4o-mini');
        save_setting('ai_base_url', post('ai_base_url') !== '' ? rtrim(post('ai_base_url'), '/') : 'https://api.openai.com/v1');
        save_setting('ai_greeting', post('ai_greeting') !== '' ? post('ai_greeting') : 'Hello! I am the AI librarian.');
        log_activity('settings', 'settings', null, 'AI settings updated (mode: ' . $mode . ')');
        flash('success', 'AI settings saved.');
        redirect('admin/settings.php');
    }
}

$plans = db_all('SELECT id, name FROM ' . table('plans') . ' ORDER BY sort_order');

require __DIR__ . '/partials/chrome_top.php';
?>

<div class="mb-4">
  <h1 class="h3 bh-page-title mb-1">Settings</h1>
  <p class="bh-muted mb-0">Site identity, local bank details and the AI engine</p>
</div>

<div class="row g-4">
  <!-- GENERAL -->
  <div class="col-lg-6">
    <div class="bh-card bh-card-static p-4 mb-4">
      <h2 class="h6 fw-bold mb-3"><i class="bi bi-globe me-1 text-primary"></i>General</h2>
      <form method="post">
        <?= csrf_field() ?>
        <input type="hidden" name="section" value="general">
        <div class="row g-3">
          <div class="col-sm-7">
            <label class="form-label small fw-semibold">Site name</label>
            <input class="form-control" name="site_name" value="<?= e(setting('site_name', 'BookHaven')) ?>">
          </div>
          <div class="col-sm-5">
            <label class="form-label small fw-semibold">Support email</label>
            <input class="form-control" type="email" name="support_email" value="<?= e(setting('support_email', '')) ?>">
          </div>
          <div class="col-12">
            <label class="form-label small fw-semibold">Tagline</label>
            <input class="form-control" name="site_tagline" value="<?= e(setting('site_tagline', '')) ?>">
          </div>
          <div class="col-sm-4">
            <label class="form-label small fw-semibold">Currency symbol</label>
            <input class="form-control" name="currency_symbol" value="<?= e(setting('currency_symbol', '₦')) ?>">
          </div>
          <div class="col-sm-4">
            <label class="form-label small fw-semibold">Currency code</label>
            <input class="form-control" name="currency_code" value="<?= e(setting('currency_code', 'NGN')) ?>" maxlength="6">
          </div>
          <div class="col-sm-4">
            <label class="form-label small fw-semibold">Default plan</label>
            <select class="form-select" name="default_plan_id">
              <?php foreach ($plans as $p): ?>
                <option value="<?= (int) $p['id'] ?>" <?= setting('default_plan_id', '0') === (string) $p['id'] ? 'selected' : '' ?>><?= e($p['name']) ?></option>
              <?php endforeach; ?>
            </select>
          </div>
          <div class="col-12 d-flex gap-4">
            <div class="form-check">
              <input class="form-check-input" type="checkbox" name="registration_open" id="reg_open" <?= setting('registration_open', '1') === '1' ? 'checked' : '' ?>>
              <label class="form-check-label small" for="reg_open">Open registration</label>
            </div>
            <div class="form-check">
              <input class="form-check-input" type="checkbox" name="maintenance_mode" id="maint" <?= setting('maintenance_mode', '0') === '1' ? 'checked' : '' ?>>
              <label class="form-check-label small" for="maint">Maintenance mode</label>
            </div>
          </div>
          <div class="col-12">
            <button class="btn btn-primary fw-semibold">Save general settings</button>
          </div>
        </div>
      </form>
    </div>
  </div>

  <!-- BANKING -->
  <div class="col-lg-6">
    <div class="bh-card bh-card-static p-4 mb-4">
      <h2 class="h6 fw-bold mb-3"><i class="bi bi-bank me-1 text-success"></i>Local bank transfer</h2>
      <p class="small bh-muted">Shown to members on the wallet page when they top up.</p>
      <form method="post">
        <?= csrf_field() ?>
        <input type="hidden" name="section" value="banking">
        <div class="row g-3">
          <div class="col-sm-6">
            <label class="form-label small fw-semibold">Bank name</label>
            <input class="form-control" name="bank_name" value="<?= e(setting('bank_name', '')) ?>" placeholder="First Bank of Nigeria">
          </div>
          <div class="col-sm-6">
            <label class="form-label small fw-semibold">Account name</label>
            <input class="form-control" name="bank_account_name" value="<?= e(setting('bank_account_name', '')) ?>">
          </div>
          <div class="col-sm-6">
            <label class="form-label small fw-semibold">Account number</label>
            <input class="form-control" name="bank_account_number" value="<?= e(setting('bank_account_number', '')) ?>">
          </div>
          <div class="col-12">
            <label class="form-label small fw-semibold">Transfer instructions</label>
            <textarea class="form-control" name="transfer_instructions" rows="3"><?= e(setting('transfer_instructions', '')) ?></textarea>
          </div>
          <div class="col-12">
            <button class="btn btn-success fw-semibold">Save banking details</button>
          </div>
        </div>
      </form>
    </div>

    <!-- AI -->
    <div class="bh-card bh-card-static p-4">
      <h2 class="h6 fw-bold mb-3"><i class="bi bi-robot me-1 text-danger"></i>AI engine</h2>
      <form method="post">
        <?= csrf_field() ?>
        <input type="hidden" name="section" value="ai">
        <div class="row g-3">
          <div class="col-12">
            <label class="form-label small fw-semibold">Mode</label>
            <select class="form-select" name="ai_mode">
              <option value="builtin" <?= setting('ai_mode', 'builtin') === 'builtin' ? 'selected' : '' ?>>
                Built-in engine (search, recommendations, chat — no key needed)</option>
              <option value="api" <?= setting('ai_mode', 'builtin') === 'api' ? 'selected' : '' ?>>
                External OpenAI-compatible API (enhanced answers)</option>
            </select>
          </div>
          <div class="col-sm-7">
            <label class="form-label small fw-semibold">API key (only for API mode)</label>
            <input class="form-control" name="ai_api_key" type="password" value="<?= e(setting('ai_api_key', '')) ?>" autocomplete="off" placeholder="sk-…">
          </div>
          <div class="col-sm-5">
            <label class="form-label small fw-semibold">Model</label>
            <input class="form-control" name="ai_model" value="<?= e(setting('ai_model', 'gpt-4o-mini')) ?>">
          </div>
          <div class="col-12">
            <label class="form-label small fw-semibold">API base URL</label>
            <input class="form-control" name="ai_base_url" value="<?= e(setting('ai_base_url', 'https://api.openai.com/v1')) ?>">
          </div>
          <div class="col-12">
            <label class="form-label small fw-semibold">Assistant greeting</label>
            <textarea class="form-control" name="ai_greeting" rows="2"><?= e(setting('ai_greeting', '')) ?></textarea>
          </div>
          <div class="col-12">
            <button class="btn btn-danger fw-semibold">Save AI settings</button>
          </div>
        </div>
      </form>
    </div>
  </div>
</div>

<div class="alert alert-light border small">
  <i class="bi bi-info-circle me-1"></i>
  The built-in engine handles smart search, typo tolerance, genre classification, summaries, recommendations,
  trending analysis and the chat assistant with <strong>zero external services</strong> — ideal for shared cPanel hosting.
  Switch to API mode only if you want LLM-generated chat answers as well.
</div>

<?php require __DIR__ . '/partials/chrome_bottom.php'; ?>
