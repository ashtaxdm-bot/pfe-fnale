# Database Integration Report — MySQL/MariaDB

**Result:** ✅ The app now runs on **MySQL/MariaDB** (`chalet_mobile_db` @ `127.0.0.1:3306`, XAMPP). The database is the source of truth; the SQLite fallback is gone. Verified end-to-end. Nothing pushed or merged.

---

## 1. Tables imported (from `backend/chalet_mobile_dump.sql`)

| Table | Rows imported | FKs |
|---|---:|---|
| `users` | 5 | — (PK id, UNIQUE email, ENUM role) |
| `quote_requests` | 30 | `assigned_agent_id → users.id` |
| `contact_messages` | 11 | `assigned_agent_id → users.id` |
| `internal_messages` | 0 | `sender_id → users.id`, `receiver_id → users.id` |

DB created as `utf8mb4` / `utf8mb4_unicode_ci`. `SHOW TABLES`, row counts, and all 4 foreign keys verified via `information_schema`.

> The empty stray DB `chalet_mob` (seen in phpMyAdmin) is unused by the code and can be dropped.

## 2. Model ↔ schema mismatches

| Model | Issue | Fix |
|---|---|---|
| `models/contact_message.py` | DB column `assigned_agent_id` (FK→users) existed but the model lacked it | Added `assigned_agent_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)` + exposed in `to_dict()` |
| `users`, `quote_requests`, `internal_messages` | none | already match (names, types, nullability, relationships) |

No schema was altered — models were aligned to the DB.

## 3. Configuration changes

- **`backend/.env`** — `DB_HOST` `localhost → 127.0.0.1`; comments updated (MySQL required, no SQLite).
- **`backend/config.py`** — removed the SQLite fallback; URI is now always `mysql+pymysql://root:@127.0.0.1:3306/chalet_mobile_db?charset=utf8mb4`; added a **fail-fast** connectivity probe that raises a clear `RuntimeError` if MySQL is unreachable.
- **`backend/app.py`**:
  - `_init_db_safe()` no longer calls `db.create_all()` — it runs a `SELECT 1` connectivity check and an **idempotent** `_seed_admin()` (never drops/recreates tables).
  - `/init-db` no longer creates tables (seed only) and no longer leaks default passwords.
  - `/reset-db` is **disabled** (returns 403) — dropping tables would destroy the real data (also AUDIT_REPORT.md C1).

## 4. Queries tested (direct, via `mysql.exe`)

- `SELECT 1` (connectivity), `SHOW TABLES`, per-table `COUNT(*)`.
- Foreign-key listing from `information_schema.KEY_COLUMN_USAGE` (4 FKs confirmed).
- Row-level verification that an API-created quote landed in MySQL (`quote_requests` id **43**).

## 5. API tested (live, MySQL-backed)

| Endpoint | Result |
|---|---|
| `GET /health` | 200 — `db_engine: "mysql"` |
| `POST /api/auth/register` (client) | **201** → `users` +1 |
| `POST /api/auth/login` (new client) | 200 (+ `GET /api/auth/me` 200) |
| `POST /api/auth/login` (`agent@chaletmobile.dz` / `Agent123!`) | 200 |
| `GET /api/quotes` (agent token) | **200** (read) |
| `POST /api/quotes/submit` | **201** → `quote_requests` +1 (id 43) |
| `POST /api/contact` | **201** → `contact_messages` +1 |

Counts moved 30→31 (quotes), 11→12 (contacts), 5→7 (users: +seeded `agent@` on first boot, +registered client). **Foreign keys respected**; **no `backend/chalet_mobile.db` was regenerated**.

## 6. Cleanup

- Deleted `backend/chalet_mobile.db` (SQLite); confirmed it is not recreated at runtime.
- Added **`.gitignore`** (`__pycache__/`, `*.pyc`, `.env`, `*.db`/`*.sqlite*`).
- Untracked from git (kept on disk): `backend/.env`, `backend/chalet_mobile.db`, all `__pycache__/*.pyc`.
- **Kept** `backend/chalet_mobile_dump.sql` as the backup/restore source.

## 7. Remaining issues / notes

- **Admin password:** the imported `admin@chaletmobile.dz` (id 1) keeps the dump's password hash (unknown to this process). The seed only *adds* missing defaults, so it was left untouched. A known staff login exists: **`agent@chaletmobile.dz` / `Agent123!`** (seeded). If you need admin access and don't know the password, reset it (e.g. via a one-off script using `User.set_password`) — say the word and I'll add one.
- **Restore procedure:** `mysql -u root chalet_mobile_db < backend/chalet_mobile_dump.sql` (recreates tables + data). To refresh the backup: `mysqldump -u root chalet_mobile_db > backend/chalet_mobile_dump.sql`.
- **Fail-fast:** the app now refuses to start if MySQL is down (by design). Start MySQL in XAMPP first.
- **Security (unchanged, see AUDIT_REPORT.md):** secret keys are still weak/committed-in-history (rotate them — now that `.env` is untracked, set strong values), and the `login.html` client-side concerns remain. These were out of scope for DB integration.

Stopped after database integration. No push, no merge.
