<?php /** 403 Forbidden */ ?>
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>403 - Access denied</title>
<link rel="stylesheet" href="<?= e(asset('css/bootstrap.min.css')) ?>">
<style>body{min-height:100vh;display:grid;place-items:center;background:#0f172a}</style>
</head>
<body>
<div class="text-center text-white p-4">
  <div class="display-1 fw-bold text-warning">403</div>
  <h1 class="h4 mt-2">You do not have permission to view this page.</h1>
  <p class="text-secondary">This area is restricted to administrators.</p>
  <a href="<?= e(url('index.php')) ?>" class="btn btn-warning mt-2">Back to home</a>
</div>
</body>
</html>
