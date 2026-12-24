-- ============================================================================
--  BookHaven Online Library - Database Schema & Seed Data
--  Procedural MySQL script for cPanel / MySQL 5.7+ / MariaDB 10.3+
--  Table prefix: ol_
-- ============================================================================

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------------------------------------------------------
-- Users
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS ol_users (
  id            INT UNSIGNED NOT NULL AUTO_INCREMENT,
  role          VARCHAR(10)  NOT NULL DEFAULT 'user',
  name          VARCHAR(120) NOT NULL,
  email         VARCHAR(190) NOT NULL,
  password      VARCHAR(255) NOT NULL,
  phone         VARCHAR(30)  DEFAULT NULL,
  status        VARCHAR(10)  NOT NULL DEFAULT 'active',
  plan_id       INT UNSIGNED DEFAULT NULL,
  reset_token   VARCHAR(64)  DEFAULT NULL,
  reset_expires DATETIME     DEFAULT NULL,
  last_login_at DATETIME     DEFAULT NULL,
  created_at    DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at    DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  UNIQUE KEY uq_users_email (email),
  KEY idx_users_status (status),
  KEY idx_users_created (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- Subscription plans
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS ol_plans (
  id                  INT UNSIGNED NOT NULL AUTO_INCREMENT,
  name                VARCHAR(80)  NOT NULL,
  slug                VARCHAR(80)  NOT NULL,
  price               DECIMAL(12,2) NOT NULL DEFAULT 0.00,
  duration_days       INT UNSIGNED NOT NULL DEFAULT 30,
  max_searches_day    INT UNSIGNED NOT NULL DEFAULT 0,
  max_borrows_month   INT UNSIGNED NOT NULL DEFAULT 0,
  description         VARCHAR(255) DEFAULT NULL,
  features            TEXT,
  is_default          TINYINT(1)   NOT NULL DEFAULT 0,
  is_active           TINYINT(1)   NOT NULL DEFAULT 1,
  sort_order          INT          NOT NULL DEFAULT 0,
  created_at          DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  UNIQUE KEY uq_plans_slug (slug),
  KEY idx_plans_active (is_active)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- Wallets (one per user)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS ol_wallets (
  user_id    INT UNSIGNED NOT NULL,
  balance    DECIMAL(12,2) NOT NULL DEFAULT 0.00,
  updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (user_id),
  KEY idx_wallets_balance (balance)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- Wallet transactions (ledger)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS ol_transactions (
  id            INT UNSIGNED NOT NULL AUTO_INCREMENT,
  user_id       INT UNSIGNED NOT NULL,
  type          VARCHAR(20)  NOT NULL,
  amount        DECIMAL(12,2) NOT NULL,
  balance_after DECIMAL(12,2) NOT NULL,
  status        VARCHAR(12)  NOT NULL DEFAULT 'completed',
  reference     VARCHAR(120) DEFAULT NULL,
  note          VARCHAR(255) DEFAULT NULL,
  admin_id      INT UNSIGNED DEFAULT NULL,
  created_at    DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  KEY idx_tx_user (user_id, created_at),
  KEY idx_tx_type (type),
  KEY idx_tx_status (status),
  KEY idx_tx_created (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- Bank-transfer top-up requests (authenticated/approved by admin)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS ol_topup_requests (
  id                INT UNSIGNED NOT NULL AUTO_INCREMENT,
  user_id           INT UNSIGNED NOT NULL,
  amount            DECIMAL(12,2) NOT NULL,
  bank_name         VARCHAR(120) NOT NULL,
  sender_account    VARCHAR(120) DEFAULT NULL,
  transfer_reference VARCHAR(160) NOT NULL,
  proof_file        VARCHAR(255) DEFAULT NULL,
  status            VARCHAR(12)  NOT NULL DEFAULT 'pending',
  admin_note        VARCHAR(255) DEFAULT NULL,
  reviewed_by       INT UNSIGNED DEFAULT NULL,
  reviewed_at       DATETIME     DEFAULT NULL,
  created_at        DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  KEY idx_topup_user (user_id, created_at),
  KEY idx_topup_status (status, created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- Subscriptions
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS ol_subscriptions (
  id          INT UNSIGNED NOT NULL AUTO_INCREMENT,
  user_id     INT UNSIGNED NOT NULL,
  plan_id     INT UNSIGNED NOT NULL,
  starts_at   DATETIME NOT NULL,
  expires_at  DATETIME DEFAULT NULL,
  status      VARCHAR(12) NOT NULL DEFAULT 'active',
  amount_paid DECIMAL(12,2) NOT NULL DEFAULT 0.00,
  created_at  DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  KEY idx_sub_user (user_id, status),
  KEY idx_sub_expires (expires_at),
  KEY idx_sub_plan (plan_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- Books catalog
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS ol_books (
  id            INT UNSIGNED NOT NULL AUTO_INCREMENT,
  title         VARCHAR(255) NOT NULL,
  author        VARCHAR(190) NOT NULL DEFAULT '',
  isbn          VARCHAR(40)  DEFAULT NULL,
  genre         VARCHAR(80)  NOT NULL DEFAULT 'General',
  tags          VARCHAR(255) DEFAULT NULL,
  description   TEXT,
  cover_path    VARCHAR(255) DEFAULT NULL,
  file_path     VARCHAR(255) DEFAULT NULL,
  pages         INT UNSIGNED DEFAULT NULL,
  year_published SMALLINT    DEFAULT NULL,
  publisher     VARCHAR(190) DEFAULT NULL,
  language      VARCHAR(40)  NOT NULL DEFAULT 'English',
  status        VARCHAR(12)  NOT NULL DEFAULT 'available',
  source        VARCHAR(12)  NOT NULL DEFAULT 'manual',
  created_by    INT UNSIGNED DEFAULT NULL,
  search_count  INT UNSIGNED NOT NULL DEFAULT 0,
  borrow_count  INT UNSIGNED NOT NULL DEFAULT 0,
  created_at    DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at    DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  KEY idx_books_status (status),
  KEY idx_books_genre (genre),
  KEY idx_books_title (title(64)),
  KEY idx_books_author (author(64)),
  KEY idx_books_popular (borrow_count)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- Book requests (user could not find a book -> describes it -> book auto-created)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS ol_book_requests (
  id          INT UNSIGNED NOT NULL AUTO_INCREMENT,
  user_id     INT UNSIGNED NOT NULL,
  query_text  VARCHAR(255) NOT NULL,
  title_guess VARCHAR(255) DEFAULT NULL,
  description TEXT,
  author_guess VARCHAR(190) DEFAULT NULL,
  genre       VARCHAR(80)  DEFAULT NULL,
  isbn        VARCHAR(40)  DEFAULT NULL,
  status      VARCHAR(12)  NOT NULL DEFAULT 'pending',
  book_id     INT UNSIGNED DEFAULT NULL,
  admin_note  VARCHAR(255) DEFAULT NULL,
  reviewed_by INT UNSIGNED DEFAULT NULL,
  reviewed_at DATETIME     DEFAULT NULL,
  created_at  DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  KEY idx_breq_user (user_id, created_at),
  KEY idx_breq_status (status, created_at),
  KEY idx_breq_book (book_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- Search history (every search, powers AI trending + recommendations)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS ol_search_history (
  id             INT UNSIGNED NOT NULL AUTO_INCREMENT,
  user_id        INT UNSIGNED NOT NULL,
  query          VARCHAR(255) NOT NULL,
  results_count  INT UNSIGNED NOT NULL DEFAULT 0,
  clicked_book_id INT UNSIGNED DEFAULT NULL,
  created_at     DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  KEY idx_sh_user (user_id, created_at),
  KEY idx_sh_query (query(64)),
  KEY idx_sh_created (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- Borrows / reads
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS ol_borrows (
  id          INT UNSIGNED NOT NULL AUTO_INCREMENT,
  user_id     INT UNSIGNED NOT NULL,
  book_id     INT UNSIGNED NOT NULL,
  borrowed_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  returned_at DATETIME DEFAULT NULL,
  PRIMARY KEY (id),
  KEY idx_borrow_user (user_id, borrowed_at),
  KEY idx_borrow_book (book_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- In-app notifications
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS ol_notifications (
  id         INT UNSIGNED NOT NULL AUTO_INCREMENT,
  user_id    INT UNSIGNED NOT NULL,
  title      VARCHAR(190) NOT NULL,
  message    VARCHAR(500) NOT NULL,
  link       VARCHAR(255) DEFAULT NULL,
  is_read    TINYINT(1) NOT NULL DEFAULT 0,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  KEY idx_notif_user (user_id, is_read, created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- Activity log (every user/admin action for the dashboard)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS ol_activity_logs (
  id         INT UNSIGNED NOT NULL AUTO_INCREMENT,
  user_id    INT UNSIGNED DEFAULT NULL,
  actor_name VARCHAR(120) DEFAULT NULL,
  role       VARCHAR(10)  DEFAULT NULL,
  action     VARCHAR(60)  NOT NULL,
  entity     VARCHAR(40)  DEFAULT NULL,
  entity_id  INT UNSIGNED DEFAULT NULL,
  details    VARCHAR(500) DEFAULT NULL,
  ip         VARCHAR(45)  DEFAULT NULL,
  user_agent VARCHAR(255) DEFAULT NULL,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  KEY idx_act_user (user_id, created_at),
  KEY idx_act_action (action, created_at),
  KEY idx_act_created (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- Settings (key/value)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS ol_settings (
  k VARCHAR(64) NOT NULL,
  v TEXT,
  PRIMARY KEY (k)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- ----------------------------------------------------------------------------
-- Login attempts (brute-force throttling)
-- ----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS ol_login_attempts (
  id         INT UNSIGNED NOT NULL AUTO_INCREMENT,
  email      VARCHAR(190) NOT NULL,
  ip         VARCHAR(45)  NOT NULL,
  created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  KEY idx_la_email (email, created_at),
  KEY idx_la_ip (ip, created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

SET FOREIGN_KEY_CHECKS = 1;

-- ============================================================================
--  SEED DATA
-- ============================================================================

INSERT INTO ol_settings (k, v) VALUES
('site_name',        'BookHaven'),
('site_tagline',     'Your intelligent online library'),
('currency_code',    'NGN'),
('currency_symbol',  '₦'),
('bank_name',        'First Bank of Nigeria'),
('bank_account_name','BookHaven Digital Ltd'),
('bank_account_number','0123456789'),
('transfer_instructions', 'Transfer the amount to the account above, then submit your top-up request with the exact transaction reference. An administrator will verify the transfer and credit your wallet.'),
('default_plan_id',  '1'),
('registration_open','1'),
('maintenance_mode','0'),
('support_email',    'support@bookhaven.test'),
('ai_mode',          'builtin'),
('ai_api_key',       ''),
('ai_model',         'gpt-4o-mini'),
('ai_base_url',      'https://api.openai.com/v1'),
('ai_greeting',      'Hello! I am the BookHaven AI librarian. Ask me for book recommendations, help finding a title, or anything about your account.')
ON DUPLICATE KEY UPDATE k = k;

INSERT INTO ol_plans (id, name, slug, price, duration_days, max_searches_day, max_borrows_month, description, features, is_default, is_active, sort_order) VALUES
(1, 'Free Reader', 'free', 0.00, 3650, 10, 2, 'Get started and explore the library at no cost.',
 'Browse the full catalog|10 searches per day|2 book borrows per month|AI librarian (basic)|Book request submissions', 1, 1, 1),
(2, 'Scholar', 'scholar', 1500.00, 30, 0, 0, 'For avid readers who want unlimited access for a month.',
 'Unlimited searches|Unlimited borrows|AI librarian & smart recommendations|Priority book requests|Read on any device', 0, 1, 2),
(3, 'Premium', 'premium', 3500.00, 90, 0, 0, 'Three months of unlimited, uninterrupted reading.',
 'Everything in Scholar|90 days of unlimited access|Priority request processing|AI reading insights|Early access to new arrivals', 0, 1, 3),
(4, 'Lifetime', 'lifetime', 15000.00, 0, 0, 0, 'One payment. Lifetime unlimited access to the library.',
 'Everything in Premium|Lifetime unlimited access|Lifetime request priority|Founding member badge', 0, 1, 4);

INSERT INTO ol_books (title, author, isbn, genre, tags, description, pages, year_published, publisher, status, source, search_count, borrow_count) VALUES
('Pride and Prejudice', 'Jane Austen', '9780141439518', 'Classic', 'romance,society,england,courtship', 'Sharp, witty and deeply moving, Elizabeth Bennet navigates love, class and first impressions in Regency England.', 432, 1813, 'Penguin Classics', 'available', 'manual', 142, 87),
('The Art of War', 'Sun Tzu', '9781590302255', 'Strategy', 'war,leadership,philosophy,tactics', 'A timeless treatise on strategy, leadership and the art of winning without fighting.', 68, -500, 'Shambhala', 'available', 'manual', 130, 95),
('Things Fall Apart', 'Chinua Achebe', '9780385474542', 'African Literature', 'africa,icbo,culture,colonialism', 'Okonkwo''s rise and fall in a Nigerian village as colonialism reshapes Igbo society.', 209, 1958, 'Anchor Books', 'available', 'manual', 118, 74),
('The Republic', 'Plato', '9780140455113', 'Philosophy', 'justice,ethics,politics,socrates', 'Socrates explores justice, the ideal state and the nature of truth in this foundation of Western thought.', 416, -380, 'Penguin Classics', 'available', 'manual', 96, 52),
('The Great Gatsby', 'F. Scott Fitzgerald', '9780743273565', 'Classic', 'america,wealth,dream,1920s', 'Jay Gatsby''s obsessive pursuit of wealth and love in the dazzling Jazz Age.', 180, 1925, 'Scribner', 'available', 'manual', 151, 103),
('The Diary of a Young Girl', 'Anne Frank', '9780553577129', 'Biography', 'wwii,holocaust,diary,coming-of-age', 'The moving diary of a Jewish girl hiding from the Nazis in Amsterdam.', 283, 1947, 'Bantam Books', 'available', 'manual', 88, 61),
('The Prince', 'Niccolò Machiavelli', '9780140449150', 'Politics', 'power,leadership,statecraft,italy', 'The controversial manual on acquiring and keeping political power.', 140, 1532, 'Penguin Classics', 'available', 'manual', 92, 47),
('The Count of Monte Cristo', 'Alexandre Dumas', '9780140449266', 'Adventure', 'revenge,escape,france,treasure', 'Edmond Dantès escapes prison and exacts an elaborate revenge as a mysterious count.', 1243, 1844, 'Penguin Classics', 'available', 'manual', 77, 58),
('Frankenstein', 'Mary Shelley', '9780141439471', 'Science Fiction', 'gothic,science,monsters,romanticism', 'Victor Frankenstein''s ambition unleashes a creature that will haunt him forever.', 280, 1818, 'Penguin Classics', 'available', 'manual', 101, 66),
('The Adventures of Sherlock Holmes', 'Arthur Conan Doyle', '9780140621945', 'Mystery', 'detective,london,crime,deduction', 'Twelve brilliant cases featuring the world''s most famous consulting detective.', 374, 1892, 'Penguin Classics', 'available', 'manual', 139, 98),
('Rich Dad Poor Dad', 'Robert Kiyosaki', '9781612680194', 'Finance', 'money,investing,wealth,education', 'What the rich teach their kids about money that the poor and middle class do not.', 336, 1997, 'Plata Publishing', 'available', 'manual', 112, 79),
('The Time Machine', 'H. G. Wells', '9780141439976', 'Science Fiction', 'time travel,victorian,england,future', 'A Victorian inventor travels to the year 802,701 and finds humanity split in two.', 118, 1895, 'Penguin Classics', 'available', 'manual', 69, 44),
('A Brief History of Time', 'Stephen Hawking', '9780553380163', 'Science', 'cosmos,physics,universe,big bang', 'From the Big Bang to black holes, explained for the curious non-scientist.', 212, 1988, 'Bantam Books', 'available', 'manual', 94, 63),
('The Intelligent Investor', 'Benjamin Graham', '9780060555665', 'Finance', 'stocks,value investing,markets,warren buffett', 'Benjamin Graham''s timeless principles of value investing, revised with commentary.', 640, 1949, 'HarperBusiness', 'available', 'manual', 73, 49),
('The Lean Startup', 'Eric Ries', '9780307887894', 'Entrepreneurship', 'startups,innovation,business,product', 'How constant innovation creates radically successful businesses.', 336, 2011, 'Crown Business', 'requested', 'manual', 41, 12);

-- Demo reader account (email: demo@library.test / password: demo12345)
INSERT INTO ol_users (id, role, name, email, password, phone, status, plan_id, last_login_at) VALUES
(1, 'user', 'Demo Reader', 'demo@library.test', '$2b$10$tbsnge4PedPzjl8pV6xofu.lvNkvhx8JKoQSp2VTTU8GQ3rxwCeg.', '08012345678', 'active', 2, NULL);

INSERT INTO ol_wallets (user_id, balance) VALUES (1, 5000.00);

INSERT INTO ol_transactions (user_id, type, amount, balance_after, status, reference, note) VALUES
(1, 'topup', 5000.00, 5000.00, 'completed', 'SEED-DEMO', 'Opening balance for demo account');

INSERT INTO ol_subscriptions (user_id, plan_id, starts_at, expires_at, status, amount_paid) VALUES
(1, 2, NOW(), DATE_ADD(NOW(), INTERVAL 30 DAY), 'active', 1500.00);

INSERT INTO ol_book_requests (user_id, query_text, title_guess, description, author_guess, genre, status, book_id) VALUES
(1, 'lean startup', 'The Lean Startup', 'A book about building startups with validated learning, MVPs and rapid experimentation to avoid wasting time and money.', 'Eric Ries', 'Entrepreneurship', 'pending', NULL);

INSERT INTO ol_notifications (user_id, title, message, link) VALUES
(1, 'Welcome to BookHaven', 'Your demo account is ready with a ₦5,000 wallet balance and an active Scholar plan.', '/online-library/user/index.php');
