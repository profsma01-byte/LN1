# BookHaven — Online Library Script

A complete, installable online library web script for shared/cPanel hosting.
Procedural PHP + procedural MySQL (mysqli), Bootstrap 5 frontend, zero build
steps, fully offline assets.

## Features

- **Web installer** — upload, browse to `/install`, follow the 5-step wizard
  (requirements → database → site & admin → install → done). Idempotent: safe
  to re-run; it replaces its own tables.
- **Reader registration & subscriptions** — Free (default), Scholar, Premium,
  Lifetime plans with daily search limits, monthly borrow limits and durations.
  Lazy expiry: expired subscriptions downgrade automatically on next visit.
- **Library search** — LIKE search with scoring, live suggestions (`/api/suggest.php`),
  search history saved for every query.
- **Missing-book requests** — when a search finds nothing, the reader is asked
  *"What is the book all about?"*; on save the system **automatically creates
  the book** (status `requested`), files the request, saves the search to
  history and notifies the requester. Admin approval flips the book to
  *available* and notifies the reader.
- **Wallet & bank-transfer top-ups** — readers submit amount, sender bank and
  transfer reference (optional proof image). Admin verifies and approves; the
  credit is applied atomically (locked row + ledger entry in
  `transactions`). Rejection requires a reason.
- **AI librarian** — built-in engine (no API key needed) for search refinement,
  recommendations, trending searches, summaries and a chat assistant; or switch
  to an external OpenAI-compatible API from Admin → Settings.
- **Admin dashboard** — KPIs, full user management (view, ban, credit wallet,
  change plan), books, requests, top-ups, subscriptions, plans, site settings
  (general / banking / AI), admin profile/password and a filterable activity
  log of every action.
- **Member area** — dashboard, search, book page with borrowing, wallet with
  transaction history, plans, borrowing history, notifications, profile,
  AI assistant chat.

## Requirements (shared hosting)

- PHP **8.0 or newer** with `mysqli` (mysqlnd) — standard on all cPanel builds
- MySQL 5.7+ / MariaDB 10.3+
- Apache with `mod_rewrite` (for pretty URLs; the script also works without it)
- No Composer, no Node, no CLI access needed

## Installation (cPanel)

1. In cPanel → **File Manager**, upload `bookhaven.zip` into the folder the
   site should live in (e.g. `public_html` or an addon domain's folder).
2. Right-click the zip → **Extract**.
3. (Optional but recommended) In cPanel → **MySQL Databases**, create a
   database + user and grant all privileges to it.
4. Open `https://yourdomain.com/install/` in the browser and follow the
   wizard:
   - **Database** — host usually `localhost`; enter the database name, user
     and password created in step 3.
   - **Site & Admin** — site name, currency, admin name, email and password.
   - **Install** — creates all tables, seeds starter plans & books, creates
     your admin account and writes `includes/config.php`.
5. When you see **Installation complete**, sign in at `/login.php` and delete
   the `install/` folder (it is also locked automatically).

Demo data (seeded automatically):

| What | Value |
| --- | --- |
| Demo reader | `demo@library.test` / `demo12345` |
| Plans | Free Reader (default), Scholar ₦1,500, Premium ₦3,500, Lifetime ₦15,000 |
| Books | 15 starter titles across genres |

> The admin credentials are the ones you entered in the wizard — no default
> password is shipped.

## After installing

- **HTTPS**: uncomment the HTTPS block in the root `.htaccess` after installing
  an SSL certificate (cPanel → Let's Encrypt / AutoSSL).
- **Uploads**: `uploads/` is writable out of the box; every subfolder contains
  an `.htaccess` that denies script execution, and uploaded files are validated
  (MIME via `finfo`) and renamed to random names.
- **Configuration**: all settings live in `includes/config.php` (generated) and
  in Admin → Settings (site name, banking details for top-ups, AI mode/key).
- **Backups**: export the database from cPanel → *phpMyAdmin* and copy the
  `uploads/` folder.

## Folder structure

```
online-library/
├── index.php              # public landing page
├── login.php / register.php / logout.php
├── forgot.php / reset_password.php
├── 404.html               # custom error page (wired in .htaccess)
├── database.sql           # schema + seeds (used by the installer)
├── install/               # web installer (delete after install)
├── includes/              # bootstrap, db, auth, functions, settings, AI…
├── user/                  # member area (search, wallet, plans, assistant…)
├── admin/                 # admin dashboard (users, books, top-ups, settings…)
├── api/                   # JSON endpoints (search suggestions)
├── assets/                # offline Bootstrap 5.3, icons, theme css/js
└── uploads/               # top-up proofs, covers, book files (execution denied)
```

## Security notes

- Passwords hashed with `password_hash()` (bcrypt).
- CSRF tokens on every state-changing form; sessions use hardened cookie
  settings (`HttpOnly`, `SameSite=Lax`, secure flag when on HTTPS).
- All SQL goes through prepared/escaped helpers in `includes/db.php`.
- Login throttling, account ban support, and an application secret
  (`APP_SECRET`) generated at install time.

---

BookHaven · procedural PHP + MySQL · built for cPanel
