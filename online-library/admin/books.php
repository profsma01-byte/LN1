<?php
/**
 * BookHaven - Admin: book catalog CRUD (incl. reader-requested books).
 */
require __DIR__ . '/../includes/bootstrap.php';
require_admin();

$PAGE_TITLE = 'Books — Admin · ' . setting('site_name', 'BookHaven');
$BH_ACTIVE = 'books';

$editId = (int) get('edit', '0');
$editing = $editId > 0 ? db_one('SELECT * FROM ' . table('books') . ' WHERE id = ?', [$editId]) : null;

if (is_post()) {
    verify_csrf();
    $action = post('action');

    if ($action === 'save') {
        $id = (int) post('book_id');
        $data = [
            'title'         => post('title'),
            'author'        => post('author'),
            'isbn'          => post('isbn'),
            'genre'         => post('genre') !== '' ? post('genre') : 'General',
            'tags'          => post('tags'),
            'description'   => post('description'),
            'pages'         => post('pages') !== '' ? (int) post('pages') : null,
            'year_published'=> post('year_published') !== '' ? (int) post('year_published') : null,
            'publisher'     => post('publisher'),
            'language'      => post('language') !== '' ? post('language') : 'English',
            'status'        => in_array(post('status'), ['available', 'requested', 'archived'], true) ? post('status') : 'available',
        ];
        $errors = [];
        if ($data['title'] === '') {
            $errors[] = 'Title is required.';
        }
        if (mb_strlen($data['description']) > 20000) {
            $errors[] = 'Description is too long.';
        }

        // Optional cover upload.
        $cover = $_FILES['cover'] ?? null;
        $coverFile = $editing['cover_path'] ?? null;
        if ($cover && ($cover['error'] ?? UPLOAD_ERR_NO_FILE) !== UPLOAD_ERR_NO_FILE) {
            $saved = save_upload($cover, 'covers', ['image/jpeg', 'image/png', 'image/webp'], 3145728);
            if (!$saved) {
                $errors[] = 'Cover upload failed (JPG/PNG/WEBP up to 3 MB).';
            } else {
                $coverFile = $saved;
            }
        }

        // Optional reading file upload.
        $file = $_FILES['bookfile'] ?? null;
        $bookFile = $editing['file_path'] ?? null;
        if ($file && ($file['error'] ?? UPLOAD_ERR_NO_FILE) !== UPLOAD_ERR_NO_FILE) {
            if (!function_exists('finfo_open')) {
                $errors[] = 'Server fileinfo extension is required for file uploads.';
            } else {
                $tmp = $file['tmp_name'];
                $mime = (new finfo(FILEINFO_MIME_TYPE))->file($tmp);
                $allowed = ['application/pdf', 'text/plain', 'application/epub+zip', 'application/zip', 'application/x-zip-compressed'];
                if (!in_array($mime, $allowed, true)) {
                    $errors[] = 'Book file must be PDF, TXT, EPUB or ZIP.';
                } elseif ((int) $file['size'] > 52428800) {
                    $errors[] = 'Book file must be under 50 MB.';
                } else {
                    $ext = ['application/pdf' => 'pdf', 'text/plain' => 'txt', 'application/epub+zip' => 'epub',
                        'application/zip' => 'zip', 'application/x-zip-compressed' => 'zip'][$mime] ?? 'bin';
                    $dir = APP_ROOT . '/uploads/files';
                    if (!is_dir($dir)) {
                        @mkdir($dir, 0755, true);
                    }
                    $name = 'book_' . date('Ymd') . '_' . random_token(6) . '.' . $ext;
                    if (move_uploaded_file($tmp, $dir . '/' . $name)) {
                        @chmod($dir . '/' . $name, 0644);
                        $bookFile = $name;
                    } else {
                        $errors[] = 'Could not store the book file — check uploads/files permissions.';
                    }
                }
            }
        }

        if ($errors) {
            flash('danger', implode(' ', $errors));
            redirect('admin/books.php' . ($id ? '?edit=' . $id : ''));
        }

        if ($id > 0) {
            db_exec(
                'UPDATE ' . table('books') . '
                 SET title=?, author=?, isbn=?, genre=?, tags=?, description=?, pages=?,
                     year_published=?, publisher=?, language=?, status=?, cover_path=?, file_path=?
                 WHERE id=?',
                [
                    $data['title'], $data['author'], $data['isbn'] ?: null, $data['genre'], $data['tags'] ?: null,
                    $data['description'], $data['pages'], $data['year_published'], $data['publisher'] ?: null,
                    $data['language'], $data['status'], $coverFile, $bookFile, $id,
                ]
            );
            log_activity('book_update', 'book', $id, $data['title']);
            flash('success', 'Book “' . $data['title'] . '” updated.');
        } else {
            $newId = (int) db_insert(
                'INSERT INTO ' . table('books') .
                ' (title, author, isbn, genre, tags, description, pages, year_published, publisher, language, status, source, created_by, cover_path, file_path)
                 VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                [
                    $data['title'], $data['author'], $data['isbn'] ?: null, $data['genre'], $data['tags'] ?: null,
                    $data['description'], $data['pages'], $data['year_published'], $data['publisher'] ?: null,
                    $data['language'], $data['status'], 'manual', (int) current_user()['id'], $coverFile, $bookFile,
                ]
            );
            log_activity('book_create', 'book', $newId, $data['title']);
            flash('success', 'Book “' . $data['title'] . '” added to the catalog.');
        }
        redirect('admin/books.php');
    }

    if ($action === 'delete') {
        $id = (int) post('book_id');
        $book = db_one('SELECT * FROM ' . table('books') . ' WHERE id = ?', [$id]);
        if ($book) {
            db_exec('UPDATE ' . table('book_requests') . ' SET book_id = NULL WHERE book_id = ?', [$id]);
            db_exec('DELETE FROM ' . table('borrows') . ' WHERE book_id = ?', [$id]);
            db_exec('DELETE FROM ' . table('books') . ' WHERE id = ?', [$id]);
            log_activity('book_delete', 'book', $id, $book['title']);
            flash('success', 'Book deleted.');
        }
        redirect('admin/books.php');
    }
}

// List + filters.
$q = get('q');
$statusFilter = get('status');
$genreFilter = get('genre');
$page = max(1, (int) get('page', '1'));
$perPage = 15;

$where = '1=1';
$params = [];
if ($q !== '') {
    $where .= ' AND (title LIKE ? OR author LIKE ? OR isbn LIKE ? OR tags LIKE ?)';
    $like = '%' . $q . '%';
    $params[] = $like;
    $params[] = $like;
    $params[] = $like;
    $params[] = $like;
}
if (in_array($statusFilter, ['available', 'requested', 'archived'], true)) {
    $where .= ' AND status = ?';
    $params[] = $statusFilter;
}
if ($genreFilter !== '') {
    $where .= ' AND genre = ?';
    $params[] = $genreFilter;
}

$total = (int) db_scalar('SELECT COUNT(*) FROM ' . table('books') . ' WHERE ' . $where, $params);
$pages = max(1, (int) ceil($total / $perPage));
$page = min($page, $pages);
$books = db_all(
    'SELECT * FROM ' . table('books') . ' WHERE ' . $where . ' ORDER BY id DESC LIMIT ' . $perPage .
    ' OFFSET ' . (($page - 1) * $perPage),
    $params
);
$genreList = array_column(db_all('SELECT DISTINCT genre FROM ' . table('books') . ' ORDER BY genre'), 'genre');

require __DIR__ . '/partials/chrome_top.php';
?>

<div class="mb-4">
  <h1 class="h3 bh-page-title mb-1">Book catalog</h1>
  <p class="bh-muted mb-0"><?= number_format($total) ?> title<?= $total === 1 ? '' : 's' ?> · manage availability, covers and reading files</p>
</div>

<div class="row g-4">
  <div class="col-lg-5 order-lg-2">
    <div class="bh-card bh-card-static p-4 position-sticky" style="top:84px">
      <h2 class="h6 fw-bold mb-3"><?= $editing ? 'Edit: ' . e(str_limit($editing['title'], 40)) : 'Add a book' ?></h2>
      <form method="post" enctype="multipart/form-data">
        <?= csrf_field() ?>
        <input type="hidden" name="action" value="save">
        <input type="hidden" name="book_id" value="<?= (int) ($editing['id'] ?? 0) ?>">
        <div class="row g-3">
          <div class="col-12">
            <label class="form-label small fw-semibold">Title *</label>
            <input class="form-control" name="title" value="<?= e($editing['title'] ?? '') ?>" required>
          </div>
          <div class="col-sm-7">
            <label class="form-label small fw-semibold">Author</label>
            <input class="form-control" name="author" value="<?= e($editing['author'] ?? '') ?>">
          </div>
          <div class="col-sm-5">
            <label class="form-label small fw-semibold">ISBN</label>
            <input class="form-control" name="isbn" value="<?= e($editing['isbn'] ?? '') ?>">
          </div>
          <div class="col-sm-6">
            <label class="form-label small fw-semibold">Genre</label>
            <input class="form-control" name="genre" list="genreList" value="<?= e($editing['genre'] ?? 'General') ?>">
            <datalist id="genreList">
              <?php foreach (array_keys(ai_genre_taxonomy()) as $g): ?><option value="<?= e($g) ?>"><?php endforeach; ?>
            </datalist>
          </div>
          <div class="col-sm-6">
            <label class="form-label small fw-semibold">Language</label>
            <input class="form-control" name="language" value="<?= e($editing['language'] ?? 'English') ?>">
          </div>
          <div class="col-12">
            <label class="form-label small fw-semibold">Tags (comma separated)</label>
            <input class="form-control" name="tags" value="<?= e($editing['tags'] ?? '') ?>" placeholder="money,investing,wealth">
          </div>
          <div class="col-12">
            <label class="form-label small fw-semibold">Description</label>
            <textarea class="form-control" name="description" rows="4"><?= e($editing['description'] ?? '') ?></textarea>
          </div>
          <div class="col-4">
            <label class="form-label small fw-semibold">Pages</label>
            <input class="form-control" name="pages" value="<?= e((string) ($editing['pages'] ?? '')) ?>">
          </div>
          <div class="col-4">
            <label class="form-label small fw-semibold">Year</label>
            <input class="form-control" name="year_published" value="<?= e((string) ($editing['year_published'] ?? '')) ?>">
          </div>
          <div class="col-4">
            <label class="form-label small fw-semibold">Status</label>
            <select class="form-select" name="status">
              <?php foreach (['available', 'requested', 'archived'] as $s): ?>
                <option value="<?= $s ?>" <?= ($editing['status'] ?? '') === $s ? 'selected' : '' ?>><?= ucfirst($s) ?></option>
              <?php endforeach; ?>
            </select>
          </div>
          <div class="col-12">
            <label class="form-label small fw-semibold">Publisher</label>
            <input class="form-control" name="publisher" value="<?= e($editing['publisher'] ?? '') ?>">
          </div>
          <div class="col-sm-6">
            <label class="form-label small fw-semibold">Cover image</label>
            <input class="form-control form-control-sm" type="file" name="cover" accept=".jpg,.jpeg,.png,.webp">
            <?php if (!empty($editing['cover_path'])): ?>
              <div class="form-text">Currently: <?= e($editing['cover_path']) ?></div>
            <?php endif; ?>
          </div>
          <div class="col-sm-6">
            <label class="form-label small fw-semibold">Reading file (PDF/EPUB/TXT/ZIP)</label>
            <input class="form-control form-control-sm" type="file" name="bookfile">
            <?php if (!empty($editing['file_path'])): ?>
              <div class="form-text">Currently: <?= e($editing['file_path']) ?></div>
            <?php endif; ?>
          </div>
          <div class="col-12 d-flex gap-2">
            <button class="btn btn-primary fw-semibold"><?= $editing ? 'Save changes' : 'Add book' ?></button>
            <?php if ($editing): ?>
              <a class="btn btn-outline-secondary" href="?">Cancel</a>
            <?php endif; ?>
          </div>
        </div>
      </form>
    </div>
  </div>

  <div class="col-lg-7 order-lg-1">
    <div class="bh-card bh-card-static p-3 mb-3">
      <form class="row g-2" method="get">
        <div class="col-sm-5">
          <input class="form-control" name="q" value="<?= e($q) ?>" placeholder="Search title, author, ISBN…">
        </div>
        <div class="col-sm-4">
          <select class="form-select" name="status">
            <option value="">All statuses</option>
            <?php foreach (['available', 'requested', 'archived'] as $s): ?>
              <option value="<?= $s ?>" <?= $statusFilter === $s ? 'selected' : '' ?>><?= ucfirst($s) ?></option>
            <?php endforeach; ?>
          </select>
        </div>
        <div class="col-sm-3 d-grid">
          <button class="btn btn-primary"><i class="bi bi-funnel me-1"></i>Filter</button>
        </div>
      </form>
    </div>

    <div class="bh-card bh-card-static overflow-hidden">
      <div class="table-responsive">
        <table class="table table-hover align-middle mb-0 table-bh">
          <thead class="table-light">
            <tr>
              <th>Book</th><th class="d-none d-md-table-cell">Genre</th><th>Status</th>
              <th class="d-none d-lg-table-cell">Stats</th><th class="text-end">Actions</th>
            </tr>
          </thead>
          <tbody>
            <?php foreach ($books as $b): ?>
              <tr>
                <td>
                  <div class="fw-semibold"><?= e(str_limit($b['title'], 44)) ?></div>
                  <div class="small bh-muted"><?= e($b['author'] ?: '—') ?>
                    <?php if ($b['source'] === 'request'): ?><span class="badge text-bg-info ms-1">reader request</span><?php endif; ?>
                  </div>
                </td>
                <td class="d-none d-md-table-cell"><span class="bh-genre-chip"><?= e($b['genre']) ?></span></td>
                <td><?= status_badge($b['status']) ?></td>
                <td class="d-none d-lg-table-cell small bh-muted"><?= (int) $b['borrow_count'] ?> reads<br><?= (int) $b['search_count'] ?> searches</td>
                <td class="text-end">
                  <div class="btn-group btn-group-sm">
                    <a class="btn btn-outline-secondary" href="<?= e(url('user/book.php?id=' . (int) $b['id'])) ?>" target="_blank" title="Preview">
                      <i class="bi bi-eye"></i></a>
                    <a class="btn btn-outline-primary" href="?edit=<?= (int) $b['id'] ?>" title="Edit"><i class="bi bi-pencil"></i></a>
                    <form method="post" class="d-inline" data-confirm="Delete <?= e($b['title']) ?>? This also removes its borrow records.">
                      <?= csrf_field() ?>
                      <input type="hidden" name="action" value="delete">
                      <input type="hidden" name="book_id" value="<?= (int) $b['id'] ?>">
                      <button class="btn btn-outline-danger"><i class="bi bi-trash3"></i></button>
                    </form>
                  </div>
                </td>
              </tr>
            <?php endforeach; ?>
            <?php if (!$books): ?>
              <tr><td colspan="5" class="text-center py-4 bh-muted">No books match.</td></tr>
            <?php endif; ?>
          </tbody>
        </table>
      </div>
    </div>

    <?php if ($pages > 1): ?>
      <div class="mt-3"><?= paginate_html($page, $pages, 'q=' . rawurlencode($q) . '&status=' . e($statusFilter) . '&page=%page%') ?></div>
    <?php endif; ?>
  </div>
</div>

<?php require __DIR__ . '/partials/chrome_bottom.php'; ?>
