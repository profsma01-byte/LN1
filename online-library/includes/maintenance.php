<?php /** Maintenance mode page */ ?>
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>We'll be right back</title>
<link rel="stylesheet" href="<?= e(asset('css/bootstrap.min.css')) ?>">
<style>body{min-height:100vh;display:grid;place-items:center;background:#0f172a}</style>
</head>
<body>
<div class="text-center text-white p-4" style="max-width:520px">
  <div class="display-4">📚</div>
  <h1 class="h3 mt-3"><?= e(setting('site_name', 'BookHaven')) ?> is undergoing maintenance</h1>
  <p class="text-secondary">We are making the library better. Please check back shortly.</p>
  <?php if (isset($BASE_URL)): ?><a href="<?= e($BASE_URL) ?>/login.php" class="btn btn-outline-light mt-2">Administrator sign in</a><?php endif; ?>
</div>
</body>
</html>
