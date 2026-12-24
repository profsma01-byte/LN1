<?php
/**
 * BookHaven - Wallet: balance, bank-transfer top-ups (admin-authenticated), ledger.
 */
require __DIR__ . '/../includes/bootstrap.php';
require_login();

$user = current_user();
$uid = (int) $user['id'];
$PAGE_TITLE = 'Wallet — ' . setting('site_name', 'BookHaven');
$BH_ACTIVE = 'wallet';

$balance = (float) db_scalar('SELECT balance FROM ' . table('wallets') . ' WHERE user_id = ?', [$uid]);

$errors = [];
$amount = '';
$senderBank = '';
$senderAccount = '';
$reference = '';

if (is_post() && post('action') === 'topup') {
    verify_csrf();

    $amount = post('amount');
    $senderBank = post('sender_bank');
    $senderAccount = post('sender_account');
    $reference = post('transfer_reference');
    $proof = $_FILES['proof'] ?? null;

    $amountNum = (float) str_replace([',', ' '], '', $amount);
    if ($amountNum < 100) {
        $errors[] = 'Minimum top-up amount is ' . money(100) . '.';
    }
    if ($amountNum > 5000000) {
        $errors[] = 'Maximum top-up amount is ' . money(5000000) . '.';
    }
    if ($reference === '' || mb_strlen($reference) < 4) {
        $errors[] = 'Enter the transaction reference / narration from your transfer.';
    }
    if ($senderBank === '') {
        $errors[] = 'Enter the bank you transferred from.';
    }

    $proofFile = null;
    if ($proof && ($proof['error'] ?? UPLOAD_ERR_NO_FILE) !== UPLOAD_ERR_NO_FILE) {
        $proofFile = save_upload($proof, 'topups', ['image/jpeg', 'image/png', 'image/webp', 'application/pdf'], 3145728);
        if (!$proofFile) {
            $errors[] = 'Proof upload failed — use a JPG, PNG, WEBP or PDF under 3 MB.';
        }
    }

    if (!$errors) {
        $requestId = (int) db_insert(
            'INSERT INTO ' . table('topup_requests') .
            ' (user_id, amount, bank_name, sender_account, transfer_reference, proof_file, status)
             VALUES (?,?,?,?,?,?,\'pending\')',
            [
                $uid,
                round($amountNum, 2),
                mb_substr($senderBank, 0, 120),
                $senderAccount !== '' ? mb_substr($senderAccount, 0, 120) : null,
                mb_substr($reference, 0, 160),
                $proofFile,
            ]
        );
        notify($uid, 'Top-up submitted',
            money($amountNum) . ' top-up with reference "' . $reference . '" is pending admin verification.',
            url('user/wallet.php'));
        log_activity('topup_request', 'topup_request', $requestId, 'Requested top-up of ' . money($amountNum));

        flash('success', 'Top-up request submitted! An administrator will verify your transfer and credit your wallet shortly.');
        redirect('user/wallet.php');
    }
}

$topups = db_all(
    'SELECT * FROM ' . table('topup_requests') . ' WHERE user_id = ? ORDER BY id DESC LIMIT 10',
    [$uid]
);
$transactions = db_all(
    'SELECT * FROM ' . table('transactions') . ' WHERE user_id = ? ORDER BY id DESC LIMIT 15',
    [$uid]
);

require __DIR__ . '/partials/layout_top.php';
?>

<div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-4">
  <div>
    <h1 class="h3 bh-page-title mb-1">Wallet</h1>
    <p class="bh-muted mb-0">Top up with a local bank transfer — an admin authenticates every payment</p>
  </div>
</div>

<div class="row g-4">
  <div class="col-lg-5">
    <!-- Balance card -->
    <div class="bh-card p-4 mb-4 text-white bh-card-static" style="background:linear-gradient(135deg,#0f172a,#312e81);border-radius:16px">
      <div class="d-flex justify-content-between align-items-start">
        <div>
          <div class="small text-white-50 text-uppercase" style="letter-spacing:1px">Available balance</div>
          <div class="display-6 fw-bold mt-1"><?= e(money($balance)) ?></div>
        </div>
        <i class="bi bi-wallet2 fs-2 text-warning"></i>
      </div>
      <div class="d-flex gap-3 mt-3 small text-white-50">
        <span><i class="bi bi-shield-check me-1 text-success"></i>Admin-verified transfers</span>
        <span><i class="bi bi-receipt me-1"></i>Full ledger</span>
      </div>
    </div>

    <!-- Top-up form -->
    <div class="bh-card p-4 bh-card-static">
      <h2 class="h5 fw-bold mb-1">Top up by bank transfer</h2>
      <p class="small bh-muted">Transfer to the account below, then submit the details for verification.</p>

      <div class="alert alert-light border p-3 small">
        <div class="row g-2">
          <div class="col-6"><span class="bh-muted">Bank</span><br><strong><?= e(setting('bank_name', '—')) ?></strong></div>
          <div class="col-6"><span class="bh-muted">Account name</span><br><strong><?= e(setting('bank_account_name', '—')) ?></strong></div>
          <div class="col-12"><span class="bh-muted">Account number</span><br>
            <strong class="fs-5 letter-spacing" style="letter-spacing:2px"><?= e(setting('bank_account_number', '—')) ?></strong>
          </div>
        </div>
        <hr class="my-2">
        <div class="text-muted"><?= e(setting('transfer_instructions', '')) ?></div>
      </div>

      <?php if ($errors): ?>
        <div class="alert alert-danger py-2 small">
          <ul class="mb-0 ps-3"><?php foreach ($errors as $err): ?><li><?= e($err) ?></li><?php endforeach; ?></ul>
        </div>
      <?php endif; ?>

      <form method="post" enctype="multipart/form-data">
        <?= csrf_field() ?>
        <input type="hidden" name="action" value="topup">
        <div class="row g-3">
          <div class="col-sm-6">
            <label class="form-label fw-semibold" for="amount">Amount (<?= e(setting('currency_code', 'NGN')) ?>)</label>
            <input class="form-control" id="amount" name="amount" inputmode="decimal"
                   value="<?= e($amount) ?>" placeholder="5000" required>
          </div>
          <div class="col-sm-6">
            <label class="form-label fw-semibold" for="sender_bank">Your bank</label>
            <input class="form-control" id="sender_bank" name="sender_bank" value="<?= e($senderBank) ?>" placeholder="e.g. GTBank" required>
          </div>
          <div class="col-sm-6">
            <label class="form-label fw-semibold" for="sender_account">Your account / phone</label>
            <input class="form-control" id="sender_account" name="sender_account" value="<?= e($senderAccount) ?>" placeholder="Source of the transfer">
          </div>
          <div class="col-sm-6">
            <label class="form-label fw-semibold" for="transfer_reference">Transaction reference</label>
            <input class="form-control" id="transfer_reference" name="transfer_reference" value="<?= e($reference) ?>" placeholder="e.g. T1234567890" required>
          </div>
          <div class="col-12">
            <label class="form-label fw-semibold" for="proof">Payment proof (optional)</label>
            <input class="form-control" type="file" id="proof" name="proof" accept=".jpg,.jpeg,.png,.webp,.pdf">
            <div class="form-text">Screenshot or receipt — JPG, PNG, WEBP or PDF up to 3 MB.</div>
          </div>
          <div class="col-12">
            <button class="btn btn-warning fw-semibold px-4" type="submit">
              <i class="bi bi-send me-1"></i>Submit for admin verification
            </button>
          </div>
        </div>
      </form>
    </div>
  </div>

  <div class="col-lg-7">
    <!-- Top-up requests -->
    <h2 class="h5 fw-bold mb-3">Top-up requests</h2>
    <?php if ($topups): ?>
      <div class="bh-card bh-card-static overflow-hidden mb-4">
        <div class="table-responsive">
          <table class="table table-hover align-middle mb-0 table-bh">
            <thead class="table-light">
              <tr><th>Amount</th><th>Reference</th><th>Status</th><th class="d-none d-md-table-cell">Submitted</th></tr>
            </thead>
            <tbody>
              <?php foreach ($topups as $t): ?>
                <tr>
                  <td class="fw-semibold"><?= e(money($t['amount'])) ?></td>
                  <td class="small">
                    <?= e($t['transfer_reference']) ?>
                    <?php if ($t['proof_file']): ?>
                      <a class="d-block small" href="<?= e(url('uploads/topups/' . $t['proof_file'])) ?>" target="_blank" rel="noopener">
                        <i class="bi bi-paperclip"></i>proof
                      </a>
                    <?php endif; ?>
                    <?php if ($t['admin_note']): ?>
                      <div class="small text-muted"><?= e($t['admin_note']) ?></div>
                    <?php endif; ?>
                  </td>
                  <td><?= status_badge($t['status']) ?></td>
                  <td class="d-none d-md-table-cell small bh-muted"><?= e(dt($t['created_at'])) ?></td>
                </tr>
              <?php endforeach; ?>
            </tbody>
          </table>
        </div>
      </div>
    <?php else: ?>
      <div class="bh-empty py-4 mb-4"><i class="bi bi-arrow-left-right"></i>No top-ups yet — your requests will appear here.</div>
    <?php endif; ?>

    <!-- Ledger -->
    <h2 class="h5 fw-bold mb-3">Transaction history</h2>
    <div class="bh-card bh-card-static overflow-hidden">
      <?php if ($transactions): ?>
        <div class="table-responsive">
          <table class="table table-hover align-middle mb-0 table-bh">
            <thead class="table-light">
              <tr><th>Type</th><th>Amount</th><th>Balance</th><th class="d-none d-sm-table-cell">Note</th><th>Date</th></tr>
            </thead>
            <tbody>
              <?php foreach ($transactions as $tx): ?>
                <tr>
                  <td><span class="badge text-bg-<?= $tx['type'] === 'subscription' ? 'primary' : ($tx['amount'] < 0 ? 'danger' : 'success') ?>">
                    <?= e(ucfirst($tx['type'])) ?></span></td>
                  <td class="fw-semibold <?= $tx['amount'] < 0 ? 'text-danger' : 'text-success' ?>">
                    <?= ($tx['amount'] < 0 ? '−' : '+') . e(money(abs((float) $tx['amount']))) ?>
                  </td>
                  <td class="small"><?= e(money($tx['balance_after'])) ?></td>
                  <td class="d-none d-sm-table-cell small bh-muted"><?= e(str_limit((string) $tx['note'], 46)) ?></td>
                  <td class="small bh-muted"><?= e(dt($tx['created_at'])) ?></td>
                </tr>
              <?php endforeach; ?>
            </tbody>
          </table>
        </div>
      <?php else: ?>
        <div class="p-4 small bh-muted text-center">No transactions yet.</div>
      <?php endif; ?>
    </div>
  </div>
</div>

<?php require __DIR__ . '/partials/layout_bottom.php'; ?>
