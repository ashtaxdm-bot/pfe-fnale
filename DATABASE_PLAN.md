# Database Plan — MySQL/MariaDB Integration

**Target:** MySQL via XAMPP (MariaDB 10.4.32) at `127.0.0.1:3306`, user `root`, no password.
**Database:** `chalet_mobile_db`, `utf8mb4` / `utf8mb4_unicode_ci`.
**Source of truth:** `backend/chalet_mobile_dump.sql` (data + schema).
**Goal:** make MySQL the real backing store; preserve schema, data, and behaviour. No business-logic redesign.

> Note: phpMyAdmin currently shows an empty DB named `chalet_mob` — that is **not** what the code expects. Config (`config.py`) and the dump both use `chalet_mobile_db`; that is the canonical name used here. The stray `chalet_mob` can be dropped.

---

## 1. Current state (precheck findings)

- **ORM:** Flask-SQLAlchemy (`extensions.py` → `db`), driver `PyMySQL`.
- **Config (`config.py`):** at import time it *probes* MySQL; if it can't connect it **silently falls back to SQLite** (`backend/chalet_mobile.db`). `.env` uses `DB_HOST=localhost`.
- **Init (`app.py`):** `_init_db_safe()` calls `db.create_all()` then `_seed_admin()` on startup; also exposes `/init-db` and `/reset-db`.
- **SQLite file present:** `backend/chalet_mobile.db` (to be removed once MySQL is the store).
- **MySQL reachable:** ✅ confirmed (root/no-pass). `chalet_mobile_db` does **not** exist yet.
- **`mysql.exe`:** `C:\xampp\mysql\bin\mysql.exe` (used for import).
- **No `.gitignore`** in repo.

---

## 2. Tables (from the dump)

| Table | Key columns | Notes |
|---|---|---|
| `users` | `id` PK, `email` UNIQUE, `role` ENUM('admin','agent','client'), `account_status`, `password_hash` | 5 rows (admin + agents + client). |
| `quote_requests` | `id` PK, `assigned_agent_id` FK→users, `options`/`versements` = JSON (longtext + `json_valid` CHECK) | ~30 rows. Full lifecycle columns (visite, construction, facture, paiement). |
| `contact_messages` | `id` PK, `assigned_agent_id` FK→users | 11 rows. **Has `assigned_agent_id` — the model does not (mismatch, §5).** |
| `internal_messages` | `id` PK, `sender_id` FK→users, `receiver_id` FK→users | 0 rows. |

## 3. Relations (foreign keys)

- `quote_requests.assigned_agent_id` → `users.id`
- `contact_messages.assigned_agent_id` → `users.id`
- `internal_messages.sender_id` → `users.id`
- `internal_messages.receiver_id` → `users.id`

## 4. Constraints & indexes

- **PK:** `id` AUTO_INCREMENT on every table.
- **Unique:** `users.email`.
- **Enum:** `users.role`.
- **JSON CHECK:** `json_valid(options)`, `json_valid(versements)` on `quote_requests` (MariaDB).
- **Indexes:** FK columns indexed (`assigned_agent_id`, `sender_id`, `receiver_id`).
- **Engine/charset:** InnoDB, utf8mb4 / utf8mb4_unicode_ci.

## 5. Model ↔ schema mismatch to fix (models only — no schema change)

- `models/contact_message.py` is **missing** `assigned_agent_id` (FK→users). The DB has it. → add the column to the model (nullable FK) so the ORM matches the table. All other columns/types/nullability already match across `users`, `quote_requests`, `internal_messages`.

## 6. Migration / execution order

The dump disables FK checks during load, so table order is safe. Logical FK order is: **users → quote_requests → contact_messages → internal_messages**.

Execution plan (subsequent phases):
1. `CREATE DATABASE chalet_mobile_db` (utf8mb4) — **don't** create tables manually.
2. Import `chalet_mobile_dump.sql` via `mysql.exe`; verify `SHOW TABLES` + FKs.
3. `.env` → `127.0.0.1`; `config.py` → MySQL-only URI, **fail-fast** (remove SQLite fallback).
4. Align `ContactMessage` model (add `assigned_agent_id`).
5. Replace `db.create_all()` with a **connectivity check + idempotent seed** (never drop/recreate).
6. Run app; test login/register/quote/contact + verify rows land in MySQL; confirm no SQLite file is regenerated.
7. Delete `backend/chalet_mobile.db`; add `.gitignore` (`.env`, `*.db`, `__pycache__/`); keep the dump as backup.
8. Report.

## 7. Risks / notes

- **Admin password:** the imported `admin@chaletmobile.dz` (id 1) carries the dump's password hash (unknown). The idempotent seed only *adds* `admin@`/`agent@` defaults if missing — so `admin@` stays as imported, while `agent@chaletmobile.dz / Agent123!` (absent in dump) **will be created**, giving a known staff login for testing. Admin password can be reset separately if needed.
- **Fail-fast:** after removing the SQLite fallback, the app will refuse to start if MySQL is down — intended ("DB is source of truth").
- **JSON columns:** SQLAlchemy `db.JSON` maps fine to MariaDB longtext+json_valid.
