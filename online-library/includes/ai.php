<?php
/**
 * BookHaven - AI engine (procedural, zero external dependencies).
 *
 * Provides: smart/typo-tolerant search with relevance scoring, synonym
 * expansion, "did you mean" suggestions, genre classification, title/author
 * extraction from book requests, extractive summaries, personalised
 * recommendations, trending analysis, and the AI librarian chat assistant.
 *
 * If an OpenAI-compatible API key is configured in Admin => Settings, the
 * assistant and enrichment can also use it (ai_mode = 'api'); otherwise the
 * built-in engine handles everything locally.
 */

/* ------------------------------------------------------------ tokenizing -- */

function ai_stopwords(): array
{
    return [
        'the', 'a', 'an', 'and', 'or', 'of', 'to', 'in', 'on', 'for', 'with',
        'is', 'are', 'was', 'were', 'be', 'been', 'it', 'this', 'that', 'by',
        'at', 'as', 'from', 'into', 'about', 'book', 'books', 'read', 'reading',
        'i', 'me', 'my', 'we', 'you', 'your', 'please', 'show', 'give', 'find',
        'get', 'need', 'want', 'can', 'could', 'would', 'do', 'does', 'how',
        'what', 'which', 'who', 'when', 'where', 'some', 'any', 'all', 'not',
    ];
}

/**
 * Lowercase word tokens without stopwords.
 * @return string[]
 */
function ai_tokenize(string $text): array
{
    $text = mb_strtolower($text);
    $text = preg_replace('/[^\p{L}\p{N}]+/u', ' ', $text) ?? '';
    $words = preg_split('/\s+/', trim($text)) ?: [];
    $stop = ai_stopwords();
    $out = [];
    foreach ($words as $w) {
        if ($w !== '' && mb_strlen($w) > 1 && !in_array($w, $stop, true)) {
            $out[] = $w;
        }
    }
    return array_values(array_unique($out));
}

/**
 * Small built-in thesaurus for query expansion.
 * @return array<string, string[]>
 */
function ai_synonym_map(): array
{
    return [
        'program'    => ['programming', 'coding', 'software', 'developer'],
        'programming'=> ['code', 'coding', 'software', 'developer'],
        'code'       => ['coding', 'programming', 'software'],
        'money'      => ['finance', 'wealth', 'investing', 'financial'],
        'invest'     => ['investing', 'finance', 'stocks', 'wealth'],
        'stocks'     => ['investing', 'finance', 'market', 'markets'],
        'startup'    => ['startups', 'business', 'entrepreneurship', 'lean'],
        'business'   => ['entrepreneurship', 'startup', 'management'],
        'ai'         => ['artificial', 'intelligence', 'machine', 'learning'],
        'intelligence'=> ['ai', 'artificial', 'learning'],
        'detective'  => ['mystery', 'crime', 'thriller', 'investigation'],
        'mystery'    => ['detective', 'crime', 'thriller'],
        'crime'      => ['mystery', 'detective', 'thriller'],
        'love'       => ['romance', 'relationship'],
        'romance'    => ['love', 'relationship'],
        'war'        => ['strategy', 'military', 'tactics'],
        'strategy'   => ['war', 'leadership', 'tactics'],
        'leadership' => ['management', 'strategy', 'business'],
        'future'     => ['science', 'fiction', 'scifi'],
        'space'      => ['science', 'fiction', 'cosmos', 'universe'],
        'psychology' => ['mind', 'behaviour', 'behavior', 'mental'],
        'health'     => ['wellness', 'medicine', 'fitness'],
        'history'    => ['historic', 'past', 'civilization'],
        'philosophy' => ['ethics', 'logic', 'thought'],
        'self'       => ['improvement', 'help', 'development'],
        'motivation' => ['success', 'self', 'improvement'],
        'kids'       => ['children', 'childrens', 'juvenile'],
        'children'   => ['kids', 'childrens', 'juvenile'],
    ];
}

/**
 * Expand tokens with synonyms (one hop).
 * @param string[] $tokens
 * @return string[]
 */
function ai_expand_tokens(array $tokens): array
{
    $map = ai_synonym_map();
    $out = $tokens;
    foreach ($tokens as $t) {
        foreach ($map[$t] ?? [] as $syn) {
            $out[] = $syn;
        }
    }
    return array_values(array_unique($out));
}

/* ------------------------------------------------- metadata from requests - */

/**
 * Keyword taxonomy used to classify a genre from free text.
 * @return array<string, string[]>
 */
function ai_genre_taxonomy(): array
{
    return [
        'Programming & Technology' => ['programming', 'coding', 'software', 'developer', 'javascript', 'python', 'java', 'web', 'database', 'algorithm', 'computer', 'code', 'devops', 'cyber', 'hacking', 'app', 'technology'],
        'Finance'                  => ['money', 'finance', 'invest', 'investing', 'stocks', 'stock', 'wealth', 'budget', 'market', 'markets', 'trading', 'banking', 'crypto', 'accounting', 'economy'],
        'Entrepreneurship'         => ['startup', 'business', 'entrepreneur', 'marketing', 'sales', 'management', 'lean', 'company', 'brand', 'customer'],
        'Science Fiction'          => ['sci-fi', 'scifi', 'spaceship', 'robot', 'dystopia', 'alien', 'time travel', 'cyberpunk', 'future', 'galaxy', 'mars'],
        'Mystery & Thriller'       => ['mystery', 'detective', 'crime', 'thriller', 'murder', 'suspense', 'investigation', 'whodunit', 'noir'],
        'Romance'                  => ['romance', 'love', 'relationship', 'wedding', 'heartbreak', 'passion'],
        'Philosophy'               => ['philosophy', 'ethics', 'socrates', 'plato', 'metaphysics', 'logic', 'existential', 'meaning of life'],
        'Strategy'                 => ['strategy', 'war', 'tactics', 'military', 'sun tzu', 'art of war', 'competition'],
        'Politics'                 => ['politics', 'government', 'power', 'statecraft', 'democracy', 'election', 'policy'],
        'History'                  => ['history', 'historical', 'civilization', 'ancient', 'world war', 'colonial', 'empire'],
        'Biography'                => ['biography', 'memoir', 'autobiography', 'life story', 'diary'],
        'Self-Help'                => ['self-help', 'self improvement', 'motivation', 'habits', 'productivity', 'mindset', 'success', 'confidence'],
        'Psychology'               => ['psychology', 'behaviour', 'behavior', 'cognitive', 'therapy', 'mental', 'emotions'],
        'Science'                  => ['physics', 'cosmos', 'universe', 'quantum', 'biology', 'chemistry', 'astronomy', 'space', 'scientist'],
        'African Literature'       => ['african', 'nigeria', 'nigerian', 'igbo', 'achebe', 'africa', 'lagos'],
        'Classic'                  => ['classic', 'victorian', 'regency', '19th century', 'literature'],
        'Religion & Spirituality'  => ['god', 'faith', 'bible', 'quran', 'religion', 'spiritual', 'theology', 'christian', 'islam'],
        'Health & Wellness'        => ['health', 'fitness', 'diet', 'nutrition', 'wellness', 'medicine', 'yoga'],
        'Poetry'                   => ['poetry', 'poem', 'verse', 'sonnet', 'haiku'],
        'Education'                => ['education', 'learning', 'study', 'school', 'exam', 'teaching', 'curriculum'],
    ];
}

/**
 * Classify the most likely genre from free text.
 */
function ai_classify_genre(string $text): string
{
    $text = ' ' . mb_strtolower($text) . ' ';
    $best = '';
    $bestScore = 0;
    foreach (ai_genre_taxonomy() as $genre => $keywords) {
        $score = 0;
        foreach ($keywords as $kw) {
            if (mb_strpos($text, ' ' . $kw) !== false || mb_strpos($text, $kw . ' ') !== false) {
                $score += (mb_strlen($kw) > 4) ? 2 : 1;
            }
        }
        if ($score > $bestScore) {
            $bestScore = $score;
            $best = $genre;
        }
    }
    return $best !== '' ? $best : 'General';
}

/**
 * Extract a probable author from "by Author Name" patterns.
 */
function ai_guess_author(string $text): ?string
{
    if (preg_match('/\bby\s+([A-Z][\p{L}\'’.\-]+(?:\s+(?:de|van|von|da)\s+)?[A-Z][\p{L}\'’.\-]+(?:\s+[A-Z][\p{L}\'’.\-]+){0,3})/u', $text, $m)) {
        $name = trim($m[1]);
        if (mb_strlen($name) <= 120 && !preg_match('/^(the|and|or|of|to|in|for)$/i', $name)) {
            return $name;
        }
    }
    return null;
}

/**
 * Build a clean book title from the original search query.
 */
function ai_guess_title(string $query, string $fallback = ''): string
{
    $q = trim(preg_replace('/\s+/', ' ', $query));
    if ($q === '') {
        $q = trim($fallback);
    }
    $q = preg_replace('/^(show|me|the|a|an|book|books|about|on|called|named)\s+/i', '', $q) ?? $q;
    $q = trim($q, " \t.,;:!?-");
    if ($q === '') {
        return 'Untitled Request';
    }
    // Title-case if the query is mostly lowercase.
    $letters = preg_replace('/[^A-Za-z]/', '', $q);
    if ($letters !== '' && strtolower($letters) === $letters) {
        $q = mb_convert_case($q, MB_CASE_TITLE, 'UTF-8');
    }
    return mb_substr($q, 0, 250);
}

/**
 * Extractive summary: rank sentences by word frequency, keep the order.
 */
function ai_summarize(string $text, int $maxSentences = 3): string
{
    $text = trim(preg_replace('/\s+/', ' ', $text));
    if ($text === '') {
        return '';
    }
    $sentences = preg_split('/(?<=[.!?])\s+/', $text) ?: [$text];
    if (count($sentences) <= $maxSentences) {
        return $text;
    }
    $stop = ai_stopwords();
    $freq = [];
    foreach (ai_tokenize($text) as $w) {
        $freq[$w] = ($freq[$w] ?? 0) + 1;
    }
    $scored = [];
    foreach ($sentences as $i => $s) {
        $words = ai_tokenize($s);
        if (!$words) {
            $scored[] = [$i, 0];
            continue;
        }
        $sum = 0;
        foreach ($words as $w) {
            $sum += $freq[$w] ?? 0;
        }
        $scored[] = [$i, $sum / pow(count($words) + 1, 0.6)];
    }
    usort($scored, fn($a, $b) => $b[1] <=> $a[1]);
    $keep = array_slice($scored, 0, $maxSentences);
    $keep = array_column($keep, 0);
    sort($keep);
    $out = [];
    foreach ($keep as $i) {
        $out[] = trim($sentences[$i]);
    }
    return implode(' ', $out);
}

/**
 * Suggest up to 5 topic tags from free text.
 * @return string[]
 */
function ai_extract_tags(string $text, int $max = 5): array
{
    $tokens = ai_expand_tokens(ai_tokenize($text));
    $stop = ai_stopwords();
    $counts = [];
    foreach ($tokens as $t) {
        if (!in_array($t, $stop, true) && mb_strlen($t) > 2) {
            $counts[$t] = ($counts[$t] ?? 0) + 1;
        }
    }
    arsort($counts);
    $tags = array_slice(array_keys($counts), 0, $max);
    return $tags;
}

/* ------------------------------------------------------------ searching --- */

/**
 * Score a book against a query. Higher = better match.
 */
function ai_score_book(array $book, array $tokens, string $rawQuery): float
{
    $score = 0.0;
    $title = mb_strtolower($book['title'] ?? '');
    $author = mb_strtolower($book['author'] ?? '');
    $genre = mb_strtolower($book['genre'] ?? '');
    $tags = mb_strtolower($book['tags'] ?? '');
    $desc = mb_strtolower($book['description'] ?? '');
    $raw = mb_strtolower(trim($rawQuery));

    if ($raw !== '' && mb_strpos($title, $raw) !== false) {
        $score += 45;
    }
    $titleHits = 0;
    foreach ($tokens as $t) {
        if (mb_strpos($title, $t) !== false) {
            $score += 9;
            $titleHits++;
        }
        if (mb_strpos($author, $t) !== false) {
            $score += 7;
        }
        if ($genre === $t || mb_strpos($genre, $t) !== false) {
            $score += 6;
        }
        if (in_array($t, explode(',', $tags), true) || mb_strpos($tags, $t) !== false) {
            $score += 5;
        }
        if (mb_strpos($desc, $t) !== false) {
            $score += 2;
        }
    }
    if ($tokens && $titleHits === count($tokens)) {
        $score += 15; // every token appears in the title
    }
    if ($raw !== '' && mb_strpos($desc, $raw) !== false) {
        $score += 6;
    }

    // Popularity & freshness nudges.
    $score += min(8.0, log10((int) ($book['search_count'] ?? 0) + 1) * 2.5);
    $score += min(10.0, log10((int) ($book['borrow_count'] ?? 0) + 1) * 3.5);

    if (($book['status'] ?? '') === 'available') {
        $score += 4;
    } elseif (($book['status'] ?? '') === 'requested') {
        $score -= 6; // still show, but rank below in-stock books
    }
    return round($score, 2);
}

/**
 * Smart search across the catalog.
 *
 * @param array{genres?: string[], year_from?: int, year_to?: int, limit?: int, user_id?: int} $opts
 * @return array{books: array<int, array<string, mixed>>, total: int, did_you_mean: ?string, tokens: string[]}
 */
function ai_search_books(string $query, array $opts = []): array
{
    $limit = (int) ($opts['limit'] ?? 60);
    $limit = max(1, min(200, $limit));
    $tokens = ai_tokenize($query);
    $expanded = ai_expand_tokens($tokens);
    $raw = trim($query);

    if ($raw === '' && !$tokens) {
        return ['books' => [], 'total' => 0, 'did_you_mean' => null, 'tokens' => []];
    }

    // Phrase match first, then token fallback (keeps LIKE queries index-friendly).
    $where = "b.status IN ('available','requested')";
    $params = [];
    if ($raw !== '') {
        $where .= ' AND (b.title LIKE ? OR b.author LIKE ? OR b.genre LIKE ? OR b.tags LIKE ? OR b.description LIKE ? OR b.isbn LIKE ?)';
        $like = '%' . $raw . '%';
        $params = [$like, $like, $like, $like, $like, $like];
    } elseif ($tokens) {
        $parts = [];
        foreach ($tokens as $t) {
            $parts[] = '(b.title LIKE ? OR b.author LIKE ? OR b.tags LIKE ?)';
            $like = '%' . $t . '%';
            $params[] = $like;
            $params[] = $like;
            $params[] = $like;
        }
        $where .= ' AND (' . implode(' OR ', $parts) . ')';
    }

    if (!empty($opts['genres'])) {
        $in = implode(',', array_fill(0, count($opts['genres']), '?'));
        $where .= " AND b.genre IN ($in)";
        foreach ($opts['genres'] as $g) {
            $params[] = $g;
        }
    }
    if (!empty($opts['year_from'])) {
        $where .= ' AND b.year_published >= ?';
        $params[] = (int) $opts['year_from'];
    }
    if (!empty($opts['year_to'])) {
        $where .= ' AND b.year_published <= ?';
        $params[] = (int) $opts['year_to'];
    }

    $sql = 'SELECT b.* FROM ' . table('books') . " b WHERE $where ORDER BY b.status = 'available' DESC, b.borrow_count DESC LIMIT $limit";
    $books = db_all($sql, $params);

    // Second chance: relaxed per-token search when the phrase found nothing.
    if (!$books && count($expanded) > 1 && $raw !== '') {
        $parts = [];
        $params2 = [];
        foreach ($expanded as $t) {
            $parts[] = '(b.title LIKE ? OR b.author LIKE ? OR b.genre LIKE ? OR b.tags LIKE ?)';
            $like = '%' . $t . '%';
            $params2[] = $like;
            $params2[] = $like;
            $params2[] = $like;
            $params2[] = $like;
        }
        $where2 = "b.status IN ('available','requested') AND (" . implode(' OR ', $parts) . ')';
        $books = db_all(
            'SELECT b.* FROM ' . table('books') . " b WHERE $where2 ORDER BY b.status = 'available' DESC, b.borrow_count DESC LIMIT $limit",
            $params2
        );
    }

    $scoreTokens = array_merge($tokens, array_slice($expanded, 0, 12));
    foreach ($books as &$book) {
        $book['_score'] = ai_score_book($book, $scoreTokens, $raw);
    }
    unset($book);
    usort($books, fn($a, $b) => $b['_score'] <=> $a['_score']);

    // Counters for analytics / trending.
    if ($books) {
        $topIds = array_slice(array_map(fn($b) => (int) $b['id'], $books), 0, 10);
        foreach ($topIds as $bid) {
            db_exec('UPDATE ' . table('books') . ' SET search_count = search_count + 1 WHERE id = ?', [$bid]);
        }
    }

    return [
        'books'        => $books,
        'total'        => count($books),
        'did_you_mean' => $books ? null : ai_did_you_mean($query),
        'tokens'       => $tokens,
    ];
}

/**
 * "Did you mean ...?" via nearest title/genre/tag in the catalog.
 */
function ai_did_you_mean(string $query): ?string
{
    $tokens = ai_tokenize($query);
    if (!$tokens) {
        return null;
    }
    $candidates = db_all(
        'SELECT title, genre, tags FROM ' . table('books') . " WHERE status IN ('available','requested') LIMIT 400"
    );
    $best = null;
    $bestDist = PHP_INT_MAX;
    foreach ($candidates as $row) {
        $haystacks = [$row['title'], $row['genre']];
        foreach (explode(',', (string) $row['tags']) as $t) {
            $haystacks[] = trim($t);
        }
        foreach ($haystacks as $cand) {
            $cand = trim($cand);
            if ($cand === '') {
                continue;
            }
            foreach ($tokens as $t) {
                $d = levenshtein(mb_strtolower($t), mb_strtolower($cand));
                if ($d < $bestDist && $d <= max(1, (int) floor(mb_strlen($t) / 3))) {
                    $bestDist = $d;
                    $best = $cand;
                }
            }
        }
    }
    return $best;
}

/* ------------------------------------------------- recommendations ------- */

/**
 * Personalised recommendations: blends recent search genres/tags, borrow
 * history and popularity. Falls back to trending books for new users.
 *
 * @return array<int, array<string, mixed>>
 */
function ai_recommendations(?int $userId, int $limit = 6): array
{
    $limit = max(1, min(24, $limit));
    $exclude = [];
    $genreHints = [];
    $tagHints = [];

    if ($userId) {
        $recent = db_all(
            'SELECT query FROM ' . table('search_history') . ' WHERE user_id = ? ORDER BY id DESC LIMIT 25',
            [$userId]
        );
        foreach ($recent as $r) {
            foreach (ai_classify_candidates($r['query']) as $g) {
                $genreHints[$g] = ($genreHints[$g] ?? 0) + 1;
            }
            foreach (ai_extract_tags($r['query'], 4) as $t) {
                $tagHints[$t] = ($tagHints[$t] ?? 0) + 1;
            }
        }
        $borrowed = db_all(
            'SELECT book_id, genre FROM ' . table('borrows') . ' bo
             JOIN ' . table('books') . ' b ON b.id = bo.book_id
             WHERE bo.user_id = ? ORDER BY bo.id DESC LIMIT 20',
            [$userId]
        );
        foreach ($borrowed as $b) {
            $exclude[(int) $b['book_id']] = true;
            if (!empty($b['genre'])) {
                $genreHints[$b['genre']] = ($genreHints[$b['genre']] ?? 0) + 2;
            }
        }
        // Books the user already requested.
        $req = db_all('SELECT book_id FROM ' . table('book_requests') . ' WHERE user_id = ? AND book_id IS NOT NULL', [$userId]);
        foreach ($req as $r) {
            $exclude[(int) $r['book_id']] = true;
        }
    }

    arsort($genreHints);
    $topGenres = array_slice(array_keys($genreHints), 0, 4);
    $candidates = [];

    if ($topGenres) {
        $in = implode(',', array_fill(0, count($topGenres), '?'));
        $candidates = db_all(
            "SELECT * FROM " . table('books') . " b WHERE b.status = 'available' AND b.genre IN ($in) ORDER BY b.borrow_count DESC LIMIT 40",
            $topGenres
        );
    }

    if (count($candidates) < $limit) {
        $extra = db_all(
            "SELECT * FROM " . table('books') . " b WHERE b.status = 'available' ORDER BY b.borrow_count DESC, b.search_count DESC LIMIT 30"
        );
        $seen = [];
        foreach ($candidates as $c) {
            $seen[(int) $c['id']] = true;
        }
        foreach ($extra as $row) {
            if (!isset($seen[(int) $row['id']])) {
                $candidates[] = $row;
            }
        }
    }

    // Score: genre affinity + tag overlap + popularity.
    $out = [];
    foreach ($candidates as $book) {
        if (isset($exclude[(int) $book['id']])) {
            continue;
        }
        $score = min(20.0, log10((int) $book['borrow_count'] + 1) * 6);
        if (isset($genreHints[$book['genre']])) {
            $score += 15;
        }
        $bookTags = array_map('trim', explode(',', (string) $book['tags']));
        foreach ($bookTags as $t) {
            if (isset($tagHints[mb_strtolower($t)])) {
                $score += 4;
            }
        }
        $book['_score'] = $score;
        $out[] = $book;
    }
    usort($out, fn($a, $b) => $b['_score'] <=> $a['_score']);
    return array_slice($out, 0, $limit);
}

/**
 * Which catalog genres best match a free-text query? (helper for recs)
 * @return string[]
 */
function ai_classify_candidates(string $text): array
{
    $text = ' ' . mb_strtolower($text) . ' ';
    $hits = [];
    foreach (ai_genre_taxonomy() as $genre => $keywords) {
        foreach ($keywords as $kw) {
            if (mb_strpos($text, $kw) !== false) {
                $hits[] = $genre;
                break;
            }
        }
    }
    return $hits;
}

/**
 * Trending searches over the last 7 days.
 * @return array<int, array{query: string, count: int}>
 */
function ai_trending_searches(int $limit = 8): array
{
    return db_all(
        'SELECT query, COUNT(*) AS c FROM ' . table('search_history') .
        ' WHERE created_at >= DATE_SUB(NOW(), INTERVAL 7 DAY) GROUP BY query ORDER BY c DESC, MAX(id) DESC LIMIT ' . (int) $limit
    );
}

/**
 * Most borrowed books.
 * @return array<int, array<string, mixed>>
 */
function ai_popular_books(int $limit = 6): array
{
    return db_all(
        "SELECT * FROM " . table('books') . " WHERE status = 'available' ORDER BY borrow_count DESC, search_count DESC LIMIT " . (int) $limit
    );
}

/* ------------------------------------------------------------- AI chat ---- */

/**
 * Optional OpenAI-compatible chat completion (Admin => Settings).
 */
function ai_llm_chat(string $systemPrompt, string $userMessage, float $temperature = 0.6): ?string
{
    if (setting('ai_mode', 'builtin') !== 'api') {
        return null;
    }
    $apiKey = setting('ai_api_key', '');
    $baseUrl = rtrim(setting('ai_base_url', 'https://api.openai.com/v1'), '/');
    if ($apiKey === '' || !function_exists('curl_init')) {
        return null;
    }
    $payload = json_encode([
        'model'       => setting('ai_model', 'gpt-4o-mini'),
        'temperature' => $temperature,
        'max_tokens'  => 500,
        'messages'    => [
            ['role' => 'system', 'content' => $systemPrompt],
            ['role' => 'user', 'content' => $userMessage],
        ],
    ], JSON_UNESCAPED_UNICODE);

    $ch = curl_init($baseUrl . '/chat/completions');
    curl_setopt_array($ch, [
        CURLOPT_POST           => true,
        CURLOPT_POSTFIELDS     => $payload,
        CURLOPT_HTTPHEADER     => ['Content-Type: application/json', 'Authorization: Bearer ' . $apiKey],
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_TIMEOUT        => 25,
        CURLOPT_CONNECTTIMEOUT => 8,
    ]);
    $resp = curl_exec($ch);
    curl_close($ch);
    if (!$resp) {
        return null;
    }
    $data = json_decode($resp, true);
    $content = $data['choices'][0]['message']['content'] ?? null;
    return is_string($content) ? trim($content) : null;
}

/**
 * The AI Librarian chatbot.
 *
 * @param array<string, mixed>|null $user
 * @return array{reply: string, actions: array<int, array{label: string, url: string}>}
 */
function ai_assistant_reply(string $message, ?array $user): array
{
    $msg = trim($message);
    $low = mb_strtolower($msg);
    $actions = [];
    if ($msg === '') {
        return ['reply' => 'Ask me anything about the library — try "recommend a book", "show me finance books", or "what is my plan?"', 'actions' => $actions];
    }

    // 1) Account / plan / wallet intents.
    if ($user) {
        if (preg_match('/\b(my\s+)?(plan|subscription)\b/', $low)) {
            $sub = active_subscription((int) $user['id']);
            $txt = 'You are on the **' . ($user['plan_name'] ?? 'Free Reader') . '** plan';
            if ($sub && $sub['expires_at']) {
                $txt .= ', valid until ' . dt($sub['expires_at'], false) . '.';
            } elseif ($sub) {
                $txt .= ' (lifetime access).';
            } else {
                $txt .= '.';
            }
            $actions[] = ['label' => 'View plans', 'url' => url('user/plans.php')];
            return ['reply' => $txt, 'actions' => $actions];
        }
        if (preg_match('/\b(wallet|balance|top\s?up|topup|fund)\b/', $low)) {
            $balance = (float) db_scalar('SELECT balance FROM ' . table('wallets') . ' WHERE user_id = ?', [(int) $user['id']]);
            $txt = 'Your wallet balance is **' . money($balance) . '**. To top up, transfer to our bank account and submit the reference for admin verification.';
            $actions[] = ['label' => 'Top up wallet', 'url' => url('user/wallet.php')];
            return ['reply' => $txt, 'actions' => $actions];
        }
    } else {
        if (preg_match('/\b(sign in|login|register|account|plan|wallet)\b/', $low)) {
            return [
                'reply' => 'You need an account to see plans, wallet and personalised features. Registration takes under a minute.',
                'actions' => [
                    ['label' => 'Create account', 'url' => url('register.php')],
                    ['label' => 'Sign in', 'url' => url('login.php')],
                ],
            ];
        }
    }

    // 2) Greeting / identity.
    if (preg_match('/^\s*(hi|hello|hey|good (morning|afternoon|evening))\b/', $low)) {
        $name = $user ? ' ' . explode(' ', $user['name'])[0] : '';
        return ['reply' => 'Hello' . $name . '! ' . setting('ai_greeting', 'I am the AI librarian. How can I help you today?'), 'actions' => $actions];
    }
    if (preg_match('/\b(who|what)\s+are\s+you\b/', $low) || preg_match('/\bai\s+librarian\b/', $low)) {
        return ['reply' => 'I am the **BookHaven AI librarian** — I can search the catalog, recommend books based on your reading history, explain your plan and wallet, and help you request books we do not have yet.', 'actions' => $actions];
    }

    // 3) Help / how-to.
    if (preg_match('/\b(help|how do i|how can i|how to)\b/', $low)) {
        return [
            'reply' => 'Here is what I can do for you:' . "\n" .
                '- **Find books** — "show me books on African history"' . "\n" .
                '- **Recommend** — "recommend something to read"' . "\n" .
                '- **Request a missing book** — search first; if it is not there, describe it and submit a request' . "\n" .
                '- **Account** — "what is my plan?", "what is my wallet balance?"' . "\n" .
                '- **Top up** — transfer locally, then submit the reference for admin verification.',
            'actions' => [
                ['label' => 'Search the library', 'url' => url('user/search.php')],
                ['label' => 'My wallet', 'url' => url('user/wallet.php')],
            ],
        ];
    }

    // 4) Recommendations.
    if (preg_match('/\b(recommend|suggest|what should i read|something to read|surprise me)\b/', $low)) {
        $recs = ai_recommendations($user ? (int) $user['id'] : null, 4);
        if ($recs) {
            $lines = ['Here are picks I think you will enjoy:'];
            foreach ($recs as $i => $b) {
                $lines[] = '- **' . $b['title'] . '** by ' . $b['author'] . ' (' . $b['genre'] . ')';
                $actions[] = ['label' => 'Open: ' . str_limit($b['title'], 28), 'url' => url('user/book.php?id=' . (int) $b['id'])];
            }
            return ['reply' => implode("\n", $lines), 'actions' => $actions];
        }
        return ['reply' => 'The catalog is still small — search for a topic and I will shortlist titles for you.', 'actions' => [['label' => 'Browse catalog', 'url' => url('user/search.php')]]];
    }

    // 5) Trending / popular.
    if (preg_match('/\b(trending|popular|most read|hot right now)\b/', $low)) {
        $trend = ai_trending_searches(5);
        $pop = ai_popular_books(4);
        $lines = [];
        if ($trend) {
            $lines[] = 'Trending searches: ' . implode(', ', array_map(fn($t) => '"' . $t['query'] . '" (' . $t['c'] . ')', $trend));
        }
        if ($pop) {
            $lines[] = 'Popular books: ' . implode(', ', array_map(fn($b) => '**' . $b['title'] . '**', $pop));
        }
        return ['reply' => $lines ? implode("\n", $lines) : 'Not enough activity yet to spot trends — be the first!', 'actions' => [['label' => 'Browse catalog', 'url' => url('user/search.php')]]];
    }

    // 6) Search / find intent.
    if (preg_match('/\b(show|find|search|looking for|give me|any books? on|books? about|read on)\b/', $low) || mb_strlen($low) > 2) {
        $q = $msg;
        $q = preg_replace('/^\s*(show me|find|search for|looking for|i want|i need|give me|any|some|books? about|books? on|read about)\s*/i', '', $q) ?? $q;
        $q = preg_replace('/\s+(books?|novels?|stories|guides?)\s*$/i', '', $q) ?? $q;
        $q = trim($q, " \t.,;:!?");
        if ($q !== '') {
            $result = ai_search_books($q, ['limit' => 5, 'user_id' => $user ? (int) $user['id'] : 0]);
            if ($result['total'] > 0) {
                $lines = ['I found **' . $result['total'] . '** match' . ($result['total'] === 1 ? '' : 'es') . ' for *' . $q . '*:'];
                foreach (array_slice($result['books'], 0, 4) as $b) {
                    $lines[] = '- **' . $b['title'] . '** by ' . $b['author'] . ' — ' . $b['genre'] .
                        ($b['status'] === 'requested' ? ' *(coming soon)*' : '');
                    $actions[] = ['label' => 'Open: ' . str_limit($b['title'], 28), 'url' => url('user/book.php?id=' . (int) $b['id'])];
                }
                if ($result['total'] > 4) {
                    $lines[] = 'View the full list for more.';
                    $actions[] = ['label' => 'See all results', 'url' => url('user/search.php?q=' . rawurlencode($q))];
                }
                return ['reply' => implode("\n", $lines), 'actions' => $actions];
            }
            // Nothing found -> guide to the request flow.
            $lines = ['I could not find *' . $q . '* in the catalog yet. You can tell me what the book is all about and submit a request — the book will be added to the library for you.'];
            $actions[] = ['label' => 'Request this book', 'url' => url('user/request.php?q=' . rawurlencode($q))];
            if ($result['did_you_mean']) {
                $lines[] = 'Did you mean **' . $result['did_you_mean'] . '**? Try searching that.';
                $actions[] = ['label' => 'Search "' . $result['did_you_mean'] . '"', 'url' => url('user/search.php?q=' . rawurlencode($result['did_you_mean']))];
            }
            return ['reply' => implode("\n", $lines), 'actions' => $actions];
        }
    }

    // 7) Fallback: LLM when configured, otherwise helpful default.
    $llm = ai_llm_chat(
        'You are the BookHaven AI librarian. Answer briefly and warmly using markdown. If the question is about a specific book or account detail you cannot know, suggest the relevant page of the library.',
        $msg
    );
    if ($llm !== null) {
        return ['reply' => $llm, 'actions' => $actions];
    }

    return [
        'reply' => 'I can help you search the catalog, get recommendations, check your plan or wallet, and request missing books. Try: *"recommend a book"* or *"show me philosophy books"*.',
        'actions' => [['label' => 'Search the library', 'url' => url('user/search.php')]],
    ];
}

/**
 * Build the book record created automatically from a submitted request.
 *
 * @param array<string, mixed> $input
 * @return array<string, mixed>
 */
function ai_build_book_from_request(array $input, string $queryText): array
{
    $desc = trim((string) ($input['description'] ?? ''));
    $combined = $queryText . ' ' . $desc . ' ' . (string) ($input['author'] ?? '');
    $title = ai_guess_title((string) ($input['title'] ?? ''), $queryText);
    $author = ai_guess_author($desc) ?: trim((string) ($input['author'] ?? ''));
    $genre = trim((string) ($input['genre'] ?? ''));
    if ($genre === '' || $genre === 'auto') {
        $genre = ai_classify_genre($combined);
    }
    $tags = implode(',', ai_extract_tags($combined, 6));
    $summary = ai_summarize($desc, 2);
    return [
        'title'       => $title,
        'author'      => $author !== '' ? $author : 'Unknown author',
        'genre'       => $genre,
        'tags'        => $tags,
        'description' => $desc !== '' ? $desc : $summary,
        'isbn'        => trim((string) ($input['isbn'] ?? '')),
    ];
}

/**
 * Render markdown-ish chat text (**bold**, *italic*, - bullets, newlines).
 */
function ai_render_chat(string $text): string
{
    $html = e($text);
    $html = preg_replace('/\*\*(.+?)\*\*/s', '<strong>$1</strong>', $html);
    $html = preg_replace('/\*([^*\n]+?)\*/s', '<em>$1</em>', $html);
    $lines = explode("\n", $html);
    $out = [];
    $inList = false;
    foreach ($lines as $line) {
        if (preg_match('/^-\s+(.*)$/', $line, $m)) {
            if (!$inList) {
                $out[] = '<ul class="mb-2">';
                $inList = true;
            }
            $out[] = '<li>' . $m[1] . '</li>';
        } else {
            if ($inList) {
                $out[] = '</ul>';
                $inList = false;
            }
            if (trim($line) !== '') {
                $out[] = '<p class="mb-1">' . $line . '</p>';
            }
        }
    }
    if ($inList) {
        $out[] = '</ul>';
    }
    return implode("\n", $out);
}
