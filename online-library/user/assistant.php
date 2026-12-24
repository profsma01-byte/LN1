<?php
/**
 * BookHaven - AI Librarian chat assistant.
 */
require __DIR__ . '/../includes/bootstrap.php';
require_login();

$user = current_user();
$PAGE_TITLE = 'AI librarian — ' . setting('site_name', 'BookHaven');
$BH_ACTIVE = 'assistant';

if (!isset($_SESSION['bh_chat']) || !is_array($_SESSION['bh_chat'])) {
    $_SESSION['bh_chat'] = [];
}
$chat = &$_SESSION['bh_chat'];

if (is_post() && post('action') === 'clear') {
    verify_csrf();
    $_SESSION['bh_chat'] = [];
    $chat = &$_SESSION['bh_chat'];
    redirect('user/assistant.php');
}

if (is_post()) {
    verify_csrf();
    $message = post('message');
    if ($message !== '' && mb_strlen($message) <= 600) {
        $reply = ai_assistant_reply($message, $user);
        $chat[] = ['role' => 'user', 'text' => $message];
        $chat[] = ['role' => 'ai', 'text' => $reply['reply'], 'actions' => $reply['actions']];
        // Keep the last 40 turns.
        if (count($chat) > 40) {
            $chat = array_slice($chat, -40);
        }
        log_activity('ai_chat', null, null, 'AI chat: ' . str_limit($message, 80));
    }
    redirect('user/assistant.php');
}

$suggestions = [
    'Recommend a book for me',
    'Show me finance books',
    'What is my plan?',
    'What is my wallet balance?',
    'Trending right now',
    'How do I request a missing book?',
];

require __DIR__ . '/partials/layout_top.php';
?>

<div class="d-flex flex-wrap justify-content-between align-items-center gap-2 mb-4">
  <div>
    <h1 class="h3 bh-page-title mb-1"><i class="bi bi-robot text-primary me-1"></i>AI librarian</h1>
    <p class="bh-muted mb-0">
      <?= setting('ai_mode', 'builtin') === 'api' ? 'Powered by ' . e(setting('ai_model', 'external AI')) : 'Powered by the built-in BookHaven engine' ?>
      · searches, recommendations, account help
    </p>
  </div>
  <?php if ($chat): ?>
    <form method="post">
      <?= csrf_field() ?>
      <input type="hidden" name="action" value="clear">
      <button class="btn btn-outline-secondary btn-sm"><i class="bi bi-trash3 me-1"></i>Clear chat</button>
    </form>
  <?php endif; ?>
</div>

<div class="row g-4">
  <div class="col-lg-8">
    <div class="bh-card bh-card-static d-flex flex-column" style="height:60vh;min-height:420px">
      <div class="p-3 border-bottom d-flex align-items-center gap-2">
        <span class="bh-avatar" style="width:36px;height:36px;font-size:.9rem">🤖</span>
        <div>
          <div class="small fw-bold">BookHaven AI Librarian</div>
          <div class="tiny text-success" style="font-size:.72rem">● online</div>
        </div>
      </div>

      <div class="flex-grow-1 overflow-auto p-3 bh-chat" id="bh-chat-box">
        <?php if (!$chat): ?>
          <div class="bh-msg bh-msg-ai">
            <?= ai_render_chat(setting('ai_greeting', 'Hello! I am the AI librarian. Ask me anything!')) ?>
          </div>
          <div class="d-flex flex-wrap gap-2 mt-2">
            <?php foreach ($suggestions as $s): ?>
              <a class="btn btn-sm btn-outline-primary rounded-pill" href="<?= e(url('user/assistant.php')) ?>"
                 onclick="event.preventDefault();var i=document.getElementById('bhChatInput');i.value=<?= json_encode($s) ?>;i.form.submit();">
                <?= e($s) ?>
              </a>
            <?php endforeach; ?>
          </div>
        <?php endif; ?>

        <?php foreach ($chat as $turn): ?>
          <div class="bh-msg <?= $turn['role'] === 'user' ? 'bh-msg-user' : 'bh-msg-ai' ?>">
            <?= $turn['role'] === 'ai' ? ai_render_chat($turn['text']) : e($turn['text']) ?>
          </div>
          <?php if (!empty($turn['actions'])): ?>
            <div class="d-flex flex-wrap gap-2 mb-2">
              <?php foreach ($turn['actions'] as $a): ?>
                <a class="btn btn-sm btn-outline-secondary rounded-pill" href="<?= e($a['url']) ?>"><?= e($a['label']) ?></a>
              <?php endforeach; ?>
            </div>
          <?php endif; ?>
        <?php endforeach; ?>
      </div>

      <div class="p-3 border-top">
        <form method="post" class="d-flex gap-2">
          <?= csrf_field() ?>
          <input class="form-control" id="bhChatInput" name="message" maxlength="600" autocomplete="off"
                 placeholder="Ask about books, your plan, wallet, recommendations…" required>
          <button class="btn btn-primary px-4"><i class="bi bi-send"></i></button>
        </form>
        <div class="tiny bh-muted mt-1" style="font-size:.72rem">Enter to send · The assistant can search the catalog and read your account state</div>
      </div>
    </div>
  </div>

  <div class="col-lg-4">
    <div class="bh-card p-4 mb-4 bh-card-static">
      <h2 class="h6 fw-bold mb-2">What I can do</h2>
      <ul class="small mb-0 ps-3 d-grid gap-2">
        <li>🔍 Search the catalog with natural language</li>
        <li>✨ Recommend books from your history</li>
        <li>📊 Show trending topics and popular titles</li>
        <li>💳 Explain your plan, wallet and limits</li>
        <li>📝 Guide you through requesting missing books</li>
      </ul>
    </div>
    <div class="bh-card p-4 bh-card-static small">
      <h2 class="h6 fw-bold mb-2">Try these</h2>
      <div class="d-grid gap-2">
        <?php foreach ($suggestions as $s): ?>
          <button class="btn btn-outline-secondary btn-sm text-start rounded-pill"
                  onclick="var i=document.getElementById('bhChatInput');i.value=<?= json_encode($s) ?>;i.focus();">
            “<?= e($s) ?>”
          </button>
        <?php endforeach; ?>
      </div>
    </div>
  </div>
</div>

<?php require __DIR__ . '/partials/layout_bottom.php'; ?>
