# Messaging Fix — Internal (admin↔agent) & Client↔Staff

**Reported:** internal messages didn't work between agents and admin, nor between clients and agents/admins.

**Result: ✅ Fixed.** All messaging now goes through the database (`internal_messages`) and is delivered between users in real time (polling). Verified across every role pair.

---

## Root cause

Messaging was **not** unified on the backend:

| Side | What it used | Effect |
|---|---|---|
| **Agent dashboard** | `/api/internal/*` (DB) ✅ | correct |
| **Admin dashboard** | browser **`localStorage`** (`cm_chat_<id>`) ❌ | messages never left the admin's browser → the agent (different session) never received them, and vice-versa |
| **Client (suivi)** | browser **`localStorage`** (`cm_q_msgs_<id>`) ❌ | client messages stayed local; never reached staff |
| **Backend `/api/internal`** | restricted to `admin`/`agent` only ❌ | clients couldn't participate at all |

So admin↔agent silently failed (two different stores), and client↔staff had no real channel.

## Fix

**Backend — `backend/routes/internal_routes.py`** (DB stays the source of truth):
- Opened messaging to any authenticated user (`jwt_required`) so **clients can participate**.
- `POST /messages`: a **client may only message staff** (admin/agent); staff may message anyone. Invalid target → 403.
- `GET /contacts` is now **role-aware**: a client sees the staff; staff see everyone else (agents + clients).
- `GET /messages`, `/unread-count`, `/messages/<id>/read` work for the logged-in user.

**Admin dashboard — `features/admin/ADMIN-dashboard.html`:**
- Replaced the entire `localStorage` messaging (`cm_chat_*`) with `/api/internal/*` calls (mirroring the agent side): contacts, load/send messages, auto mark-as-read, 4s polling. The contact list now includes **agents and clients**.

**Client tracker — `features/client-tracking/suivi-client.html`:**
- Rewired the chat (`renderChat`/`sendMsg`) from `localStorage` to `/api/internal/*` via the shared `api` layer. The client messages their **assigned agent** (if set) otherwise an **admin**; replies appear live.

The agent dashboard already used `/api/internal` and was left as-is (it now also lists clients as contacts).

## Verification (live, MySQL-backed)

| Flow | Send | Received by other side |
|---|---|---|
| agent → admin | 201 | ✅ |
| admin → agent | 201 | ✅ |
| client → agent | 201 | ✅ |
| client → admin | 201 | ✅ |
| agent → client | 201 | ✅ |
| client → client | **403** (correctly blocked) | — |

- `GET /contacts`: client sees only `[admin, agent]`; admin sees clients too. ✅
- Messages persist in MySQL `internal_messages`. ✅
- Admin / Agent / Client pages all serve 200. ✅
- Test data cleaned afterward; `chalet_mobile_dump.sql` backup refreshed.

## How to use

- **Admin ↔ Agent:** Admin dashboard → "Messagerie Agents/interne"; Agent dashboard → Messagerie. Pick a contact and chat — both sides see messages (polled every few seconds).
- **Client ↔ Staff:** the client opens "Mes devis & suivi", uses the "Discussion avec votre agent" box — it reaches the assigned agent (or an admin), who replies from their dashboard.
- Requires a **real account** (JWT). The demo/hardcoded client-side logins in `login.html` issue fake tokens and won't authenticate against `/api/internal` — log in through the real backend.

## Notes / possible follow-ups

- Client↔staff is a **1:1 thread** with the assigned agent (or an admin). If you want a shared "support inbox" where any staff member sees every client message, that needs a small thread/assignment model — say the word.
- Polling is every 4–5s (no WebSockets) — fine for this app; can be upgraded later.
