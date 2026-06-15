# Chalet Mobile — Full Project Report

> Prepared as a self-contained briefing so another AI (ChatGPT / Claude / etc.)
> can understand the entire system: its purpose, architecture layers, database,
> API, and the role-based access control (RBAC) for **admin / agent / client /
> visitor**. Everything below is derived directly from the source code.

---

## 1. The Big Idea (Project Story)

**Chalet Mobile** is a web application for an **Algerian company that sells
mobile and fixed prefabricated chalets** (tiny-house style modular homes,
vacation chalets, and modular offices). It is built as a **PFE (Projet de Fin
d'Études) — Master 2** academic final-year project.

The platform is both a **public marketing/sales website** and an **internal CRM
+ order-management back office**. The full customer journey is digitized:

1. **A visitor** browses the public site, sees the catalog of chalet models,
   reads testimonials, and chats with an AI sales assistant ("Nour").
2. The visitor uses an **interactive quote simulator**: picks a model (or a
   custom fixed chalet by surface area), adds options/equipment (windows, doors,
   AC, kitchen, security bars, finishes…), and gets a live price in Algerian
   Dinars (DA). They submit the quote — no account required.
3. **A client** can register an account and **track their request** ("suivi
   client"): request a site visit, see status changes, follow construction
   progress, see the final invoice, and view payment installments.
4. **An agent** (commercial salesperson) logs into a back office to manage
   incoming quotes through a sales pipeline (Nouveau → Contacté → Visite →
   Construction → Livré → Payé / Fermé), confirm visits, track construction,
   create invoices, record client payments, and reply to contact messages.
5. **An admin** has full control: manages users, **approves or rejects new agent
   accounts**, edits the product catalog (models, options, testimonials), sees
   global dashboard statistics and revenue, assigns quotes to agents, and can
   delete records.

There is also an **internal messaging system** (staff ↔ client / staff ↔ staff)
and a **public contact form** that lands in the agents' inbox.

**Domain specifics:**
- Currency is **Algerian Dinar (DA)**; model base prices are stored in
  **millions of DA**, option prices in raw DA.
- Geography is the **58 Algerian wilayas** (provinces) — there is a GeoJSON map
  dataset for them (`www/shared/data/algeria-wilayas-58-points.*`).
- All UI text is in **French** (with the AI chatbot able to reply in Arabic /
  Darija).

---

## 2. Technology Stack

| Layer | Technology |
|-------|-----------|
| **Backend** | Python **Flask 3.0.3** (REST API + static file server) |
| **ORM** | Flask-SQLAlchemy 3.1.1 / SQLAlchemy 2.0.30 |
| **Auth** | Flask-JWT-Extended 4.6.0 (JWT bearer tokens) |
| **CORS** | Flask-CORS 4.0.1 |
| **Database** | **MySQL / MariaDB** (via PyMySQL) — single source of truth |
| **Password hashing** | Werkzeug `scrypt` |
| **AI chatbot** | Server-side proxy to **Groq API** (`llama-3.3-70b-versatile`) |
| **Frontend** | **Vanilla JavaScript** (no framework, no build step), HTML, CSS |
| **Config** | `python-dotenv` (`backend/.env`) |
| **Launcher** | `LANCER.bat` (Windows) — installs deps and runs `python app.py` |

**Important architectural decision:** the Flask app serves *both* the API
(`/api/*`) *and* the static frontend (`www/`) from **one origin** (port 5000).
That is why the frontend uses **relative API paths** (`/api`) and there is no
CORS-origin mismatch. MySQL is the source of truth — the app **never drops or
recreates tables** (`/reset-db` is intentionally disabled); it only seeds default
accounts and catalog data if missing (idempotent).

---

## 3. Directory / Layer Structure

```
projet_final/
├── LANCER.bat                    # Windows one-click launcher
├── backend/                      # ─── BACKEND (Flask REST API) ───
│   ├── app.py                    # App factory, blueprints, static serving, DB seed
│   ├── config.py                 # Config: MySQL URI, JWT secrets, fail-fast DB check
│   ├── extensions.py             # db (SQLAlchemy) + jwt singletons
│   ├── requirements.txt
│   ├── chalet_mobile_dump.sql    # Full MySQL schema + data dump (backup/restore)
│   ├── catalog_seed.json         # Seed data for models/options/testimonials
│   ├── models/                   # ─── DATA LAYER (ORM models) ───
│   │   ├── user.py               # User (admin/agent/client)
│   │   ├── quote_request.py      # QuoteRequest (the core CRM entity)
│   │   ├── contact_message.py    # ContactMessage (public contact form)
│   │   ├── internal_message.py   # InternalMessage (in-app messaging)
│   │   ├── catalog_model.py      # CatalogModel (chalet products)
│   │   ├── catalog_option.py     # CatalogOption (equipment/options)
│   │   └── testimonial.py        # Testimonial (homepage reviews)
│   ├── routes/                   # ─── API LAYER (Flask blueprints) ───
│   │   ├── auth_routes.py        # /api/auth/*   (login, register, users, stats)
│   │   ├── quote_routes.py       # /api/quotes/* (the CRM pipeline)
│   │   ├── contact_routes.py     # /api/contact/*
│   │   ├── internal_routes.py    # /api/internal/* (messaging)
│   │   ├── catalog_routes.py     # /api/models, /api/options, /api/testimonials
│   │   └── chat_routes.py        # /api/chat (Groq AI proxy)
│   └── utils/
│       └── decorators.py         # @role_required(...) — RBAC enforcement
└── www/                          # ─── FRONTEND (static, served by Flask) ───
    ├── index.html                # Public homepage
    ├── 404.html
    ├── shared/                    # ─── SHARED FRONTEND CORE LAYER ───
    │   ├── core/
    │   │   ├── config.js          # window.CONFIG: API_BASE, status maps
    │   │   ├── auth.js            # window.Auth: session, RBAC guard, navbar
    │   │   ├── api.js             # window.api: fetch wrapper (attaches JWT)
    │   │   ├── state.js           # window.AppState: tiny in-memory store
    │   │   ├── include.js         # HTML partial loader (shared navbar/footer)
    │   │   └── internalService.js # InternalService (messaging API client)
    │   ├── css/style.css
    │   ├── data/                  # Algeria 58-wilaya geojson
    │   └── images/                # Product & option photos
    └── features/                  # ─── FEATURE MODULES (by domain) ───
        ├── auth/      login.html, register.html, authService.js
        ├── home/      home.js
        ├── model/     models-gallery.html + per-model pages (luxe, mer, …)
        ├── quote/     simulate-quote.html, quoteService.js
        ├── client-tracking/  suivi-client.html
        ├── agent/     AGENT.html              (agent back office)
        ├── admin/     ADMIN-dashboard.html, catalog.html
        ├── contact/   contactService.js
        └── chatbot/   chatbot.js, chatService.js
```

### Layered architecture (clean separation)

```
Frontend pages (features/*.html)
      │  call
      ▼
Service clients (authService, quoteService, internalService, …)
      │  call
      ▼
api.js  (single fetch wrapper — attaches JWT, parses JSON, throws on error)
      │  HTTP /api/*
      ▼
Flask blueprints (routes/*.py)   ──guarded by──▶ utils/decorators.py @role_required
      │  call
      ▼
SQLAlchemy models (models/*.py)
      │
      ▼
MySQL database (source of truth)
```

The frontend rule is strict: **pages never call `fetch()` directly** — they go
through a service object, which goes through `api.js`. The backend mirrors this:
**routes** handle HTTP + auth, **models** handle data.

---

## 4. Database Schema

Database name: **`chalet_mobile_db`** (MySQL, utf8mb4). Seven tables.

### 4.1 `users`
The identity table for all authenticated actors.

| Column | Type | Notes |
|--------|------|-------|
| id | INT PK | |
| full_name | VARCHAR(150) | |
| email | VARCHAR(150) UNIQUE | login identifier |
| phone | VARCHAR(30) | nullable |
| password_hash | VARCHAR(255) | Werkzeug scrypt |
| **role** | ENUM('admin','agent','client') | default `client` |
| **account_status** | VARCHAR(20) | `approved` / `pending` / `rejected` |
| created_at | DATETIME | |

> **Key RBAC rule:** when an **agent** registers, `account_status` = `pending`
> (must be approved by an admin before login). Clients are auto-`approved`.

### 4.2 `quote_requests` — the central CRM entity
Holds the full lifecycle of a sales opportunity from quote → delivery → payment.

- **Identity/request:** client_name, phone, email, wilaya, chalet_type
  (`mobile`/`fixe`), model, surface, usage_type, priority, **options (JSON)**,
  total_price, message.
- **Pipeline:** `status` (Nouveau, Contacté, En attente, Visite programmée, En
  construction, Livré, Fermé, Payé, Annulé), `agent_note`.
- **Visit:** visite_requested, visite_date, visite_heure, visite_confirmed.
- **Construction tracking:** delai_fabrication (weeks), date_debut_construction,
  date_livraison_prevue, date_livraison_reelle, construction_progress (0–100%),
  construction_note.
- **Invoice & payment:** facture_finale, facture_note, facture_validee,
  montant_verse, **versements (JSON list of installments)**, paiement_complet.
- **Assignment:** assigned_agent_id → FK `users.id`.
- created_at, updated_at.

### 4.3 `contact_messages` — public contact form inbox
id, name, email, phone, message, wilaya, status (`non_lu`/`lu`/`traite`),
agent_reply, assigned_agent_id (FK users.id), created_at.

### 4.4 `internal_messages` — in-app messaging
id, sender_id (FK users), receiver_id (FK users), content, is_read, created_at.

### 4.5 `catalog_models` — the product catalog (chalet models)
id, slug (unique), name, size_m2, **base_price (millions DA)**, type
(habitation/vacances/bureau), image, description, rooms, bathrooms, rating,
tags (JSON), active, sort_order, created_at.
*Seeded examples:* Compact 40m² (135M), Classique 60m² (180M), Bord de Mer 55m²
(269M), Familial 80m² (315M), Luxe Montagne 100m² (450M), Bureau Modulaire 50m²
(220M).

### 4.6 `catalog_options` — equipment/options for the simulator
id, name, price (DA), category (Fenêtres, Portes, Sécurité, Sanitaire,
Électroménager & Confort, Finitions), description, image, active, sort_order.
24 options seeded.

### 4.7 `testimonials` — homepage customer reviews
id, name, role, text, rating, date, active, sort_order.

### Relationships
```
users (1) ──< quote_requests.assigned_agent_id
users (1) ──< contact_messages.assigned_agent_id
users (1) ──< internal_messages.sender_id
users (1) ──< internal_messages.receiver_id
```
The catalog tables (models / options / testimonials) are standalone reference
data. `quote_requests.options` stores a JSON snapshot of chosen options (name +
price) so a quote keeps its prices even if the catalog later changes.

---

## 5. API Surface (endpoints)

Prefix `/api`. The **🔓** = public, **🔑** = any logged-in user, **👤 admin**,
**🧑‍💼 agent**, marked per route.

### Auth — `/api/auth`
| Method | Path | Access | Purpose |
|--------|------|--------|---------|
| POST | /register | 🔓 | Create client (approved) or agent (pending) |
| POST | /login | 🔓 | Returns JWT (7-day) + user; blocks pending/rejected |
| POST | /forgot-password | 🔓 | Reset password by email (no email verification) |
| GET | /me | 🔑 | Current user |
| GET | /users | 👤 admin | List users (filter by role) |
| GET | /agents/pending | 👤 admin | Agents awaiting approval |
| PUT | /agents/{id}/approve | 👤 admin | Approve agent |
| PUT | /agents/{id}/reject | 👤 admin | Reject agent |
| GET | /dashboard-stats | 👤 admin | Global stats + revenue + pipeline |
| GET | /agent-stats | 👤🧑‍💼 admin+agent | Pipeline counts for agents |

### Quotes — `/api/quotes`
| Method | Path | Access | Purpose |
|--------|------|--------|---------|
| POST | /submit (or `""`) | 🔓 | Create a quote (visitor, no login) |
| PUT | /{id}/update | 🔓* | Edit a quote (open — see Security note) |
| GET | `""` | 👤🧑‍💼 | List quotes (filter status/wilaya) |
| GET | /{id} | 👤🧑‍💼 | One quote |
| PUT | /{id}/status | 👤🧑‍💼 | Change pipeline status |
| PUT | /{id}/note | 👤🧑‍💼 | Agent note |
| PUT | /{id}/demander-visite | 🔓* | Client requests a visit |
| PUT | /{id}/confirmer-visite | 👤🧑‍💼 | Staff confirms visit |
| PUT | /{id}/construction | 👤🧑‍💼 | Update construction tracking |
| PUT | /{id}/facture | 👤🧑‍💼 | Set/modify final invoice |
| POST | /{id}/versement | 👤🧑‍💼 | Record a payment installment |
| DELETE | /{id}/versement/{idx} | 👤🧑‍💼 | Delete an installment |
| PUT | /{id}/assign | 👤 admin | Assign quote to an agent |
| DELETE | /{id} | 👤 admin | Delete quote |
| POST | /client-message | 🔓* | Client posts message tied to their quote (by email) |

### Contact — `/api/contact`
POST `""` 🔓 (submit) · GET `""` 👤🧑‍💼 · PUT /{id}/status 👤🧑‍💼 ·
PUT /{id}/reply 👤🧑‍💼 · DELETE /{id} 👤 · GET /my-replies 🔓 (client checks replies by email).

### Internal messaging — `/api/internal`
GET/POST /messages 🔑 · PUT /messages/{id}/read 🔑 · GET /unread-count 🔑 ·
GET /contacts 🔑 (clients see only staff; staff see everyone).

### Catalog — `/api`
GET /models, /models/{slug}, /options, /testimonials are 🔓 (public read).
POST/PUT/DELETE on /models, /options, /testimonials are 👤 **admin only**.

### Chatbot — `/api/chat` 🔓
Server-side proxy to Groq. The system prompt is built from the **live DB
catalog**, so the AI assistant ("Nour") never invents prices. The Groq API key
lives only on the server (`GROQ_API_KEY` in `.env`); returns 200 even on failure
so the frontend can fall back to local canned replies.

---

## 6. Role-Based Access Control (RBAC) — full detail

There are **four actors**. RBAC is enforced in **two places**:
1. **Backend (authoritative):** `utils/decorators.py` → `@role_required(*roles)`.
   It calls `verify_jwt_in_request()`, reads the `role` claim from the JWT, and
   returns **403** if the role isn't allowed. The role is baked into the JWT at
   login (`additional_claims={"role": u.role, ...}`), so it can't be spoofed
   client-side.
2. **Frontend (UX only):** `shared/core/auth.js` → `Auth.requireAuth(roles)`
   redirects unauthorized users, and `updateNavbar()` shows/hides links via
   `data-role="admin|agent|client"` attributes. This is convenience, not
   security — the backend is the real gate.

### 6.1 Visitor (anonymous — no account)
Can:
- Browse the homepage, model gallery, and individual model pages.
- Read testimonials and the public catalog (`GET /models`, `/options`,
  `/testimonials`).
- Use the **quote simulator** and **submit a quote** (`POST /quotes/submit`)
  without logging in.
- Submit the **contact form** (`POST /contact`).
- Chat with the **AI assistant** (`POST /chat`).
Cannot:
- See any list of quotes, contacts, users, or stats.
- Access `/AGENT.html`, `/ADMIN-dashboard.html`, `/suivi-client.html`
  (these basenames are in the frontend `PROTECTED` set and redirect to login).

### 6.2 Client (registered customer)
Registration → `role=client`, `account_status=approved` (instant access).
Can do everything a visitor can, **plus**:
- Log in and get a JWT.
- **Track their requests** on `suivi-client.html`.
- **Request a site visit** (`PUT /quotes/{id}/demander-visite`).
- **Edit their quote** (`PUT /quotes/{id}/update`).
- **Message staff** via internal messaging (`/api/internal/*`) — a client may
  only message admins/agents, enforced server-side (`receiver.role in
  (admin, agent)`), and their contact list only shows approved staff.
- Check whether an agent replied to a contact message (`GET /contact/my-replies`).
Cannot:
- See other clients' data through the official UI, list all quotes, change
  status, manage construction/invoices, or reach admin/agent endpoints
  (`@role_required` returns 403).

### 6.3 Agent (commercial salesperson)
Registration → `role=agent`, `account_status=pending`. **Cannot log in until an
admin approves** (login returns 403 for pending; "compte en attente
d'approbation"). Once approved, the agent uses **`AGENT.html`** (a large back
office) and can:
- View the full **quote pipeline** (`GET /quotes`, `GET /quotes/{id}`).
- **Advance status** (`PUT /quotes/{id}/status`) and add **agent notes**.
- **Confirm visits** (`PUT /quotes/{id}/confirmer-visite`).
- Manage **construction tracking** (`PUT /quotes/{id}/construction`).
- Create/modify **invoices** (`PUT /quotes/{id}/facture`).
- Record/delete **payment installments** (`POST/DELETE /quotes/{id}/versement`).
- Read, reply to, and triage **contact messages** (`/api/contact` GET/status/reply).
- See **agent stats** (`GET /agent-stats`).
- Use internal messaging with everyone.
Cannot (admin-only):
- Approve/reject agents, list/manage users, edit the catalog, assign quotes to
  agents, delete quotes, delete contact messages, or see the global
  revenue dashboard (`/dashboard-stats`).

### 6.4 Admin (full control)
Seeded by default: **admin@chaletmobile.dz / Admin123!**. Uses
**`ADMIN-dashboard.html`**. Has all agent capabilities **plus**:
- **User management:** list all users (`GET /users`), approve/reject pending
  agents (`/agents/{id}/approve|reject`).
- **Catalog management:** create/update/delete **models, options, testimonials**
  (the only role allowed to write the catalog) — also via `catalog.html`.
- **Assign quotes** to specific agents (`PUT /quotes/{id}/assign`).
- **Delete** quotes and contact messages.
- **Global dashboard** with totals, **revenue** (total + closed), pipeline
  breakdown, pending agents, unread contacts (`GET /dashboard-stats`).

### RBAC matrix (backend-enforced)

| Capability | Visitor | Client | Agent | Admin |
|------------|:------:|:-----:|:----:|:----:|
| Browse catalog / homepage | ✅ | ✅ | ✅ | ✅ |
| Submit quote (simulator) | ✅ | ✅ | ✅ | ✅ |
| Submit contact form / use chatbot | ✅ | ✅ | ✅ | ✅ |
| Login (JWT) | — | ✅ | ✅ (after approval) | ✅ |
| Track own request / request visit | — | ✅ | ✅ | ✅ |
| Internal messaging | — | ✅ (staff only) | ✅ | ✅ |
| List/view all quotes | — | — | ✅ | ✅ |
| Change quote status / notes | — | — | ✅ | ✅ |
| Confirm visit / construction / invoice / payments | — | — | ✅ | ✅ |
| Manage contact inbox (reply/status) | — | — | ✅ | ✅ |
| Approve / reject agents | — | — | — | ✅ |
| Manage users | — | — | — | ✅ |
| Edit catalog (models/options/testimonials) | — | — | — | ✅ |
| Assign quotes to agents | — | — | — | ✅ |
| Delete quotes / contacts | — | — | — | ✅ |
| Global dashboard + revenue | — | — | — | ✅ |

---

## 7. Key Flows (end to end)

**Quote flow:** Visitor opens `simulate-quote.html` → picks model or custom
fixed chalet (price by surface) + options → live total in DA → `POST
/quotes/submit` → row created with `status=Nouveau`. → Agent sees it in
`AGENT.html`, contacts client, advances status, confirms visit, tracks
construction (% progress), issues `facture_finale`, records `versements` until
`paiement_complet`, marks `Livré`/`Payé`/`Fermé`. → Client follows all of this on
`suivi-client.html`.

**Agent onboarding flow:** Person registers as agent → `pending` → cannot log in
→ Admin sees them under `/agents/pending` in the dashboard → approves →
`account_status=approved` → agent can now log in and work.

**Auth/session flow:** Login returns a 7-day JWT carrying `{role, email,
full_name}`. The frontend stores it (`cm_token`) in localStorage/sessionStorage,
syncs across tabs via `BroadcastChannel`, and `api.js` attaches it as
`Authorization: Bearer …` on every request. Logout broadcasts to all tabs.

---

## 8. Notable Implementation Details & Known Weaknesses

These are documented in code comments (referencing an `AUDIT_REPORT.md`) and are
worth knowing for any further work:

- **Open quote endpoints (IDOR risk):** `POST /quotes/submit`, `PUT
  /quotes/{id}/update`, `PUT /quotes/{id}/demander-visite`, and `POST
  /quotes/client-message` are **not authenticated**. Anyone who knows/guesses a
  quote id can edit it. This was a deliberate trade-off (clients act by email,
  not login) but is a real IDOR weakness (`AUDIT_REPORT.md C5`).
- **Client messages reuse `agent_note`:** `client-message` appends the message
  text into the quote's `agent_note` field rather than a dedicated table.
- **`forgot-password` resets directly** with no email verification token — a
  security gap for production.
- **JWT never expires server-side** (`JWT_ACCESS_TOKEN_EXPIRES = False` in
  config, though login issues a 7-day token explicitly).
- **CORS is wide open** (`origins: "*"`) — fine for a local PFE demo.
- **Default secrets** are hard-coded fallbacks in `config.py` (`SECRET_KEY`,
  `JWT_SECRET_KEY`) — should come from `.env` in production.
- **"Annulé" status** is used by the client cancel UI but is **not** in the
  backend's allowed-status whitelist (`config.js` notes `AUDIT_REPORT.md M1`).
- **Fail-fast DB:** the app refuses to start if MySQL is unreachable (no SQLite
  fallback) — MySQL is the single source of truth.
- The app **never runs `create_all` globally** and **disables `/reset-db`** to
  protect real data; it only `create(checkfirst=True)` for the newer catalog
  tables and seeds idempotently.

---

## 9. How to Run

1. Start **MySQL** (e.g. XAMPP) and ensure database `chalet_mobile_db` exists
   (import `backend/chalet_mobile_dump.sql` for schema + sample data).
2. Configure `backend/.env` (DB creds, optional `GROQ_API_KEY` for the chatbot).
3. Run **`LANCER.bat`** (Windows) — installs deps and runs `python app.py`.
4. Open **http://127.0.0.1:5000**.
   - Admin: `admin@chaletmobile.dz` / `Admin123!`
   - Agent: `agent@chaletmobile.dz` / `Agent123!`

---

## 10. One-paragraph summary (for quick AI context)

> Chalet Mobile is a French-language Flask + vanilla-JS web app for an Algerian
> prefab-chalet company, built as a Master 2 final project. It combines a public
> sales site (catalog, AI chatbot, price simulator) with an internal CRM that
> tracks each sale from quote through visit, construction, invoicing and
> installment payments, all stored in MySQL. It has four roles: **visitors**
> browse and submit quotes/contact forms without an account; **clients** track
> their own requests and message staff; **agents** (who must be approved by an
> admin before they can log in) manage the quote pipeline, visits, construction,
> invoices and payments; **admins** additionally manage users, approve agents,
> edit the product catalog, assign quotes, and see global revenue dashboards.
> RBAC is enforced server-side via a JWT `role` claim and a `@role_required`
> decorator, with frontend route guards for UX. Known weaknesses: several
> quote/client endpoints are unauthenticated (IDOR), password reset lacks email
> verification, and CORS/secrets are demo-grade.
