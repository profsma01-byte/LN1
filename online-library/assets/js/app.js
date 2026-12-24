/* BookHaven - shared front-end behaviours (no dependencies) */
(function () {
  'use strict';

  // Auto-dismiss flash messages after 6s.
  document.querySelectorAll('.bh-flash .alert').forEach(function (el) {
    setTimeout(function () {
      try {
        var alert = bootstrap.Alert.getOrCreateInstance(el);
        alert.close();
      } catch (e) { /* bootstrap may not be present */ }
    }, 6000);
  });

  // Confirm destructive actions: data-confirm="message"
  document.querySelectorAll('form[data-confirm]').forEach(function (form) {
    form.addEventListener('submit', function (ev) {
      if (!window.confirm(form.getAttribute('data-confirm') || 'Are you sure?')) {
        ev.preventDefault();
      }
    });
  });

  // Tooltips
  if (window.bootstrap) {
    document.querySelectorAll('[data-bs-toggle="tooltip"]').forEach(function (el) {
      bootstrap.Tooltip.getOrCreateInstance(el);
    });
  }

  // Keep-alive helper for the AI chat page (auto-scroll to latest message).
  var chatBox = document.getElementById('bh-chat-box');
  if (chatBox) {
    chatBox.scrollTop = chatBox.scrollHeight;
  }
})();
