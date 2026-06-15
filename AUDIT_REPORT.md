# Audit Report — "Chalet Mobile" Web Application

> **Purpose of this document:** A complete, self-contained audit of the repository so that an implementing agent can fix every issue without needing prior conversation context. Each finding includes: an ID, severity, exact file/line location, the offending code, the impact, and a recommended fix.

---

## 0. How to use this document

- Findings are grouped by severity: **CRITICAL → HIGH → MEDIUM → LOW**.
- Each finding has a stable ID (`C1`, `H1`, …). Fix them in the order given in **Section 7 — Action Plan**.
- Line numbers reflect the repository state at the time of audit; verify before editing.
- Do **not** treat the existing `try/except` swallow patterns as intentional behaviour — most hide real failures.

---

## 1. Project Overview

A small business web app for an Algerian mobile-chalet (prefabricated home) company. It manages quote requests, client follow-up, visit scheduling, construction tracking, invoicing/payments, contact messages, internal staff messaging, and a chatbot.

**Roles:** `admin`, `agent`, `client`.

### Tech stack

| Layer | Technology | Location |
|---|---|---|
| Backend API | Python 3.11, Flask 3.0.3, Flask-SQLAlchemy 3.1.1, Flask-JWT-Extended 4.6.0, Flask-CORS 4.0.1 | `backend/` |
| Database | MySQL (via PyMySQL) with automatic **SQLite fallback** | `backend/config.py`, `backend/chalet_mobile.db` |
| Frontend | Static HTML pages + Tailwind (CDN) + vanilla JS | `www/` |
| Launcher | Windows batch file | `LANCER.bat` |

The backend architecture itself is clean (app factory, blueprints, models, a `role_required` decorator). The problems are concentrated in **security** and in **frontend↔backend contract mismatches** that silently break features.

---

## 2. Repository Map (key files)

```
backend/
  app.py                      # App factory, static file serving, DB-admin routes, error handlers
  config.py                   # Config class; MySQL probe + SQLite fallback (runs at import time)
  extensions.py               # db, jwt, cors singletons
  .env                        # ⚠ COMMITTED secrets
  chalet_mobile.db            # ⚠ COMMITTED live SQLite database
  requirements.txt
  models/
    __init__.py               # ⚠ does NOT export InternalMessage
    user.py                   # User model (password hashing via werkzeug)
    quote_request.py          # QuoteRequest model (large; quotes + visits + construction + payments)
    contact_message.py        # ContactMessage model
    internal_message.py       # InternalMessage model (staff chat)
  routes/
    __init__.py
    auth_routes.py            # /api/auth/*  (register, login, forgot-password, admin user mgmt, stats)
    quote_routes.py           # /api/quotes/* (submit, status, note, visite, construction, facture, versement)
    contact_routes.py         # /api/contact/*
    internal_routes.py        # /api/internal/* (staff messaging)
  utils/
    decorators.py             # role_required(*roles)

www/
  index.html, login.html, register.html, models.html,
  ADMIN-dashboard.html, AGENT.html, suivi-client.html, simulate-quote.html,
  chalet-m1.html, chalet-m1-duo-final.html, ... (model/landing pages)
  js/
    auth.js                   # Client-side session/auth helper (localStorage/sessionStorage)
    main.js                   # Homepage UI (navbar, sliders) — ⚠ 3rd-party license header
    chatbot.js                # Floating chatbot widget
    chalet_mobile_dump.sql    # ⚠ FULL SQL DUMP served publicly under /js/
```

**There is no `.gitignore` file.** `__pycache__/`, `.env`, and the `.db` are all tracked.

---

## 3. CRITICAL findings

---

### C1 — Unauthenticated database wipe & reset endpoints
- **Severity:** Critical
- **Location:** `backend/app.py:97-121`
- **Code:**
```python
@app.route("/init-db")
def init_db():
    db.create_all(); _seed_admin(app)
    return jsonify({..., "logins": {
        "admin": {"email": "admin@chaletmobile.dz", "password": "Admin123!"},
        "agent": {"email": "agent@chaletmobile.dz", "password": "Agent123!"}}}), 200

@app.route("/reset-db")
def reset_db():
    db.drop_all(); db.create_all(); _seed_admin(app)   # DESTROYS ALL DATA
    return jsonify({"success": True, "message": "Base réinitialisée."}), 200
```
- **Impact:** Any anonymous visitor can call `GET /reset-db` and **delete the entire database** (`drop_all`). `GET /init-db` returns the seeded admin/agent passwords in plaintext in the HTTP response.
- **Fix:**
  1. Remove both routes from production, **or** protect them with `@role_required("admin")` (requires a valid admin JWT).
  2. Never return credentials in any API response.
  3. If kept for dev, guard with an env flag, e.g. only register them when `os.getenv("ALLOW_DB_ADMIN") == "1"`.

---

### C2 — Password reset allows full account takeover
- **Severity:** Critical
- **Location:** `backend/routes/auth_routes.py:45-53`
- **Code:**
```python
@auth_bp.route("/forgot-password", methods=["POST"])
def forgot_password():
    email=_c(d.get("email")).lower(); new_pw=_c(d.get("new_password"))
    u=User.query.filter_by(email=email).first()
    if not u: return jsonify({"success":False,"message":"Aucun compte trouvé."}), 404
    u.set_password(new_pw); db.session.commit()   # no verification at all
```
- **Impact:** Anyone can POST `{email, new_password}` for **any account** — including `admin@chaletmobile.dz` — and immediately set a new password. Complete account takeover with no verification. The `404` response also confirms which emails exist (account enumeration).
- **Fix:** Implement a real reset flow:
  1. `POST /forgot-password` generates a single-use, time-limited token (store hash + expiry on the user, or use `itsdangerous`/JWT with short TTL), and emails a reset link. Always return a generic success message (no enumeration).
  2. A second endpoint `POST /reset-password` accepts `{token, new_password}`, validates the token, then sets the password and invalidates the token.
  3. Until email is available, at minimum require knowledge of the current password to change it (i.e. an authenticated "change password" endpoint).

---

### C3 — Secrets and live data committed to the repository
- **Severity:** Critical
- **Locations:**
  - `backend/.env` — contains `SECRET_KEY` and `JWT_SECRET_KEY`.
  - `backend/chalet_mobile.db` — the actual SQLite database (users + password hashes).
  - `www/js/chalet_mobile_dump.sql` — a **full SQL dump inside the public web root**, downloadable by anyone at `http://<host>:5000/js/chalet_mobile_dump.sql` (served by the catch-all static route, see `backend/app.py:83-89`).
  - `backend/**/__pycache__/*.pyc` — compiled artifacts tracked in git.
  - No `.gitignore` exists.
- **Impact:** Anyone with repo access (or web access, for the SQL dump) obtains secret keys and user data. JWTs can be forged once `JWT_SECRET_KEY` is known.
- **Fix:**
  1. Add a `.gitignore`:
     ```
     __pycache__/
     *.pyc
     .env
     *.db
     ```
  2. `git rm --cached backend/.env backend/chalet_mobile.db www/js/chalet_mobile_dump.sql` and the `*.pyc` files; commit.
  3. **Rotate** `SECRET_KEY` and `JWT_SECRET_KEY` (generate strong random values, set via real environment variables, never default literals — see also `H5`).
  4. Delete `www/js/chalet_mobile_dump.sql` from the web root entirely.
  5. Consider history scrubbing (e.g. `git filter-repo`) since the secrets/data are in past commits.

---

### C4 — Hardcoded admin backdoor in client-side JavaScript
- **Severity:** Critical
- **Location:** `www/login.html:273-282`
- **Code:**
```js
const HARDCODED = {
  'admin@chaletmobile.dz': {role:'admin',  full_name:'Administrateur',   password:'Admin123!'},
  'agent@chaletmobile.dz': {role:'agent',  full_name:'Agent Commercial', password:'Agent123!'},
  'demo1234':              {role:'admin',  full_name:'Administrateur Demo', password:'demo1234'},
};
const hc = HARDCODED[email];
if(hc && pw === hc.password){ save('demo_'+Date.now(), {...hc, email}); ... }
```
- **Impact:** Admin/agent credentials are shipped in plaintext in page source, plus a `demo1234 / demo1234` admin login. Anyone reading the source logs in as admin. The fake `demo_<timestamp>` token won't pass backend JWT checks, but the **frontend** treats the user as admin and reveals all admin UI/flows.
- **Fix:** Remove the entire `HARDCODED` block and the client-side fallback. Authentication must happen only against `POST /api/auth/login`, which returns a real JWT.

---

### C5 — IDOR / missing authorization on quote endpoints
- **Severity:** Critical
- **Locations:**
  - `backend/routes/quote_routes.py:68-76` — `PUT /api/quotes/<id>/demander-visite` has **no `@role_required`** and no ownership check.
  - `backend/routes/quote_routes.py:174-189` — `POST /api/quotes/client-message` looks up quotes by attacker-supplied email with no auth.
- **Code:**
```python
@quote_bp.route("/<int:qid>/demander-visite", methods=["PUT"])
def demander_visite(qid):                         # no decorator
    q=QuoteRequest.query.get_or_404(qid)
    q.visite_requested=True; q.status="En attente"; ...
```
- **Impact:** An anonymous user can iterate `qid` values and mutate any quote (status, visit date/time), or append messages to any quote by guessing an email. Insecure Direct Object Reference.
- **Fix:**
  1. Require authentication on these routes.
  2. Tie the action to the authenticated user: a client may only act on quotes whose `email` matches their account; staff (`admin`/`agent`) may act on any. Add an ownership helper and call it after fetching the quote.

---

### C6 — Wide-open CORS on authenticated APIs
- **Severity:** Critical (in combination with `localStorage` token storage)
- **Location:** `backend/app.py:52-76`
- **Code:**
```python
CORS(app, resources={r"/api/*": {"origins": "*"}}, ...)
@app.after_request
def cors_fix(resp):
    resp.headers["Access-Control-Allow-Origin"] = "*"   # every route
    ...
```
- **Impact:** `Access-Control-Allow-Origin: *` is set on all routes, including authenticated ones. Any malicious website can call the API. Because the JWT is sent as a bearer header read from `localStorage` (not a cookie), this is not classic CSRF, but it dramatically widens the attack surface and enables cross-origin data exfiltration if a token leaks.
- **Fix:** Restrict origins to the real frontend origin(s) (e.g. `["http://127.0.0.1:5000"]` in dev, the production domain otherwise). Remove the manual `cors_fix`/`options_fix` duplication — let Flask-CORS handle it with a configured allowlist. Do not echo `*`.

---

## 4. HIGH findings — Broken features (frontend calls non-existent endpoints)

These call URLs the backend never defines. Failures are swallowed by empty `catch{}` blocks, so the user sees nothing while the feature silently does nothing or only writes to `localStorage`.

### H1 — Registration never reaches the database
- **Location:** `www/register.html:208` calls `POST http://localhost:5000/register`.
- **Backend reality:** the route is `POST /api/auth/register` (`backend/routes/auth_routes.py:18`). The wrong URL 404s → the `catch` block (`www/register.html:227-239`) saves the user only in `localStorage` with a base64-"hashed" password.
- **Impact:** Real users are never created in the DB; they only "exist" in one browser. They cannot be seen by admins or log in elsewhere.
- **Fix:** Change the URL to `http://127.0.0.1:5000/api/auth/register` and send the field names the backend expects (`full_name`, `email`, `password`, optional `account_type`). Remove the insecure `localStorage`/`btoa` fallback.

### H2 — Chatbot `/chat` endpoint does not exist
- **Location:** `www/chalet-m1.html:804`, `www/chalet-m1-duo-final.html:816` call `POST http://localhost:5000/chat`.
- **Backend reality:** there is no `/chat` route anywhere.
- **Fix:** Either remove these calls or implement a backend chat proxy (see H4) and point them at it.

### H3 — Quote editing endpoint does not exist
- **Location:** `www/simulate-quote.html:2504` and `:2566` call `PUT /api/quotes/<id>/update`.
- **Backend reality:** `quote_routes.py` defines `/status`, `/note`, `/demander-visite`, `/confirmer-visite`, `/construction`, `/facture`, `/versement`, `/assign`, and DELETE — but **no `/update`**.
- **Impact:** Editing a previously submitted quote silently fails; user edits are lost.
- **Fix:** Add a `PUT /api/quotes/<id>/update` route (with `@role_required` and/or ownership check) that updates the editable fields, **or** change the frontend to use the existing granular endpoints.

### H4 — Chatbot "AI" can never work from the browser
- **Location:** `www/js/chatbot.js:842`, `www/models.html:791` call `https://api.anthropic.com/v1/messages` directly from the browser.
- **Problem:** The request has **no `x-api-key` header and no `anthropic-version` header**, and the Anthropic API does not allow direct browser calls. The fetch always fails (CORS/auth), `askAI` returns `null`, and the bot silently falls back to canned rule-based replies. (Note: no API key is leaked because none is present.)
- **Fix:** Implement a backend proxy endpoint (e.g. `POST /api/chat`) that holds the Anthropic API key server-side, adds `x-api-key` and `anthropic-version: 2023-06-01`, forwards the conversation, and returns the model's reply. Point `chatbot.js` and `models.html` at that endpoint. **Verify the current model id and headers against the Claude API reference before implementing** (do not hardcode `claude-sonnet-4-20250514` without checking).

### H5 — Default/weak secret keys when env is absent
- **Location:** `backend/config.py:9-10`
- **Code:**
```python
SECRET_KEY     = os.getenv("SECRET_KEY",     "chalet-mobile-secret-2025")
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "chalet-mobile-jwt-2025")
```
- **Impact:** If `.env` is missing, predictable hardcoded keys are used → JWTs can be forged. The committed `.env` (C3) also uses weak, guessable values.
- **Fix:** Remove the literal defaults; fail fast (raise) if the env vars are unset in production. Use cryptographically random keys (e.g. `secrets.token_urlsafe(48)`).

---

## 5. MEDIUM findings — Logic & data-integrity bugs

### M1 — "Annule" (cancel) quote status is rejected by the backend
- **Frontend:** `www/suivi-client.html:705` sends `PUT /api/quotes/<id>/status` with `{status:'Annule'}`.
- **Backend:** `quote_routes.py:56` whitelist `allowed` does **not** include `"Annule"` → returns 400. Cancel silently fails (`.catch(()=>{})`).
- **Fix:** Add `"Annule"` to the `allowed` list (and to any dashboard status filters/labels), or use a dedicated cancel endpoint.

### M2 — `assign_agent` does not validate the target user
- **Location:** `backend/routes/quote_routes.py:160-165`
- **Code:** `q.assigned_agent_id = data.get("agent_id")` — no check that the id exists or is actually an agent. On the SQLite fallback the foreign key is not enforced, so invalid ids are stored.
- **Fix:** Look up the user, verify `role == "agent"` and `account_status == "approved"`, return 400/404 otherwise.

### M3 — Payment auto-marks quote as "Paye" when totals are zero
- **Location:** `backend/routes/quote_routes.py:138-141`
- **Code:**
```python
montant_final = q.facture_finale or q.total_price or 0
if q.montant_verse >= montant_final:    # 0 >= 0 is True
    q.paiement_complet = True; q.status = "Paye"
```
- **Impact:** If both `facture_finale` and `total_price` are 0/None, the first recorded payment (any amount) flips the quote to fully paid.
- **Fix:** Skip the completion check when `montant_final <= 0`, or require a positive invoice total before allowing payments.

### M4 — Frontend uses two different API hosts
- **Locations:** some files use `http://localhost:5000` (`register.html`, `chalet-m1*.html`), others `http://127.0.0.1:5000` (`index.html`, `login.html`, `AGENT.html`, `suivi-client.html`, `simulate-quote.html`, `ADMIN-dashboard.html`).
- **Impact:** `localhost` and `127.0.0.1` are different origins for storage/cookies; inconsistency is fragile and only "works" today because of the wildcard CORS (C6).
- **Fix:** Define a single shared `API_BASE` constant (one source of truth) and import/reference it everywhere; ideally relative URLs since the frontend is served by the same Flask app.

### M5 — `InternalMessage` not exported from models package
- **Location:** `backend/models/__init__.py` exports only `User`, `QuoteRequest`, `ContactMessage`.
- **Impact:** `db.create_all()` works today only because `internal_routes.py` imports `InternalMessage` at module load. If import order changes, the `internal_messages` table may not be created.
- **Fix:** Add `from .internal_message import InternalMessage` and include it in `__all__`.

### M6 — 500 handler leaks internal exception text
- **Location:** `backend/app.py:126-127` — `return jsonify({"success":False,"message":str(e)}), 500`.
- **Impact:** Stack/exception details (paths, SQL, etc.) returned to clients. Same pattern in several route `except` blocks.
- **Fix:** Log the full error server-side; return a generic message to the client.

### M7 — Homepage script crashes on pages lacking expected elements
- **Location:** `www/js/main.js:7` — `menuBtn.addEventListener("click", ...)` with no null check (also `navbar`, `heroBg`, `tabs[0]`).
- **Impact:** On any page that includes `main.js` but lacks `#menuBtn`, this throws a `TypeError` and halts the rest of the script.
- **Fix:** Guard each lookup (`if (menuBtn) { ... }`) or early-return when required elements are absent.

---

## 6. LOW findings — Hardening & quality

- **L1 — Weak password policy / no rate limiting:** `auth_routes.py:26` requires only length ≥ 6; login (`/api/auth/login`) has no throttling → brute-forceable. Add complexity rules and rate limiting (e.g. Flask-Limiter).
- **L2 — Non-expiring tokens:** `config.py:43` `JWT_ACCESS_TOKEN_EXPIRES = False`; `_tok()` (`auth_routes.py:13-16`) issues 7-day tokens with no refresh/revocation. Add expiry + refresh tokens, and a revocation/blocklist on logout.
- **L3 — MySQL probe at import time:** `config.py:20-29` opens a live MySQL connection with a 2s timeout on every import; adds up to 2s startup latency when MySQL is absent (the normal case). Make the fallback lazy or configuration-driven.
- **L4 — Dev server bound to all interfaces:** `app.py:150` `app.run(host="0.0.0.0", port=5000)` exposes the dev server to the LAN. Use `127.0.0.1` for local dev; use a real WSGI server (gunicorn/waitress) for deployment.
- **L5 — JWT in `localStorage`:** `www/js/auth.js` stores the token in `localStorage`/`sessionStorage`, readable by any XSS. With ~141 `innerHTML` usages across the HTML, audit for stored XSS (e.g. a malicious client/quote/contact name rendered unescaped in the admin dashboard). Prefer escaping all user-supplied strings before insertion; consider `textContent` over `innerHTML`.
- **L6 — Bare `except:` clauses** swallow all errors (e.g. `config.py:28`, `quote_routes.py:23, 74, 88`, `app.py:40-41`). Catch specific exceptions; never silence `KeyboardInterrupt`/`SystemExit`.
- **L7 — Dead/confused code:** `quote_routes.py:183` `msgs=q.versements or []  # reuse JSON field — no, use construction_note` — stray, unused line documenting an abandoned approach. Remove it.
- **L8 — Third-party license header:** `www/js/main.js:1` contains `License ID: DEVOMATE-SRC-… | alikacemyoucef9@gmail.com`. Confirm licensing/ownership before distribution.
- **L9 — Account enumeration:** several endpoints (`/forgot-password`, `/login` messages) reveal whether an email exists. Use uniform responses.
- **L10 — CDN-pinned frontend:** Tailwind via CDN and a hardcoded model id in client JS — acceptable for a demo, not for production.

---

## 7. Action Plan (recommended order)

**Phase 1 — Stop the bleeding (security):**
1. `C1` — Remove or admin-gate `/init-db` and `/reset-db`; stop returning credentials.
2. `C3` — Add `.gitignore`; untrack `.env`, `.db`, `.pyc`, and the public SQL dump; rotate keys.
3. `C4` — Remove the hardcoded client-side admin backdoor from `login.html`.
4. `C2` — Replace `forgot-password` with a token-based reset (or authenticated change-password).
5. `C5` — Add auth + ownership checks to `demander-visite` and `client-message`.
6. `C6` / `H5` — Lock down CORS to a real origin allowlist; remove default secret keys.

**Phase 2 — Make features actually work:**
7. `H1` — Fix registration URL + payload; remove `localStorage` fallback.
8. `H3` — Add `/api/quotes/<id>/update` (or rewire frontend to existing routes).
9. `M1` — Allow the `"Annule"` status (cancel flow).
10. `H2` / `H4` — Build a backend `/api/chat` proxy and point the chatbot/models pages at it (verify model id & headers against the Claude API reference first).

**Phase 3 — Correctness & hardening:**
11. `M2`, `M3`, `M5`, `M6`, `M7` — logic/data-integrity fixes.
12. `M4` — unify the API base URL.
13. `L1`–`L10` — policy, token expiry, XSS audit, cleanup.

---

## 8. Quick reference — files most likely to change

| Concern | Files |
|---|---|
| DB-admin routes, CORS, error handlers | `backend/app.py` |
| Secret keys, DB probe | `backend/config.py` |
| Auth (register/login/reset), authorization | `backend/routes/auth_routes.py`, `backend/utils/decorators.py` |
| Quote authz, edit route, payment/assign logic | `backend/routes/quote_routes.py` |
| Models export, table creation | `backend/models/__init__.py` |
| Registration call, fallback | `www/register.html` |
| Hardcoded backdoor | `www/login.html` |
| Cancel-quote status, API base | `www/suivi-client.html` |
| Quote edit calls | `www/simulate-quote.html` |
| Chatbot proxy | `www/js/chatbot.js`, `www/models.html`, `www/chalet-m1*.html` |
| Repo hygiene | new `.gitignore` (root) |
