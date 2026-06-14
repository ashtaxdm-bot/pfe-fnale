# Frontend Migration Report

**Scope:** Controlled architecture migration of `www/` into a feature-based structure, per `FEATURE_STRUCTURE.md` / `WWW_ARCHITECTURE.md` / `AUDIT_REPORT.md`.
**Branch:** `frontend-feature-migration` (off `main`).
**Result:** ✅ Complete. Behaviour preserved; backend, DB, and `/api/*` untouched. No build tool introduced.

---

## 1. Outcome at a glance

- **Final `www/` top level:** `index.html`, `404.html`, `features/`, `shared/` (+ the 3 planning docs).
- **9 feature folders** under `features/` + a `shared/` (core/images/css/data/partials).
- **All paths absolute** (`/shared/...`, `/features/...`); CDN URLs untouched.
- **Verification:** 60/60 unique local refs exist on disk · full HTTP sweep green · 13/13 JS files pass `node --check` · API endpoints unchanged.
- **Commits:** 5 incremental commits (one per phase group).

---

## 2. Moved files

| From | To |
|---|---|
| `www/js/config.js` | `www/shared/core/config.js` |
| `www/js/auth.js` | `www/shared/core/auth.js` |
| `www/js/api.js` | `www/shared/core/api.js` |
| `www/js/state.js` | `www/shared/core/state.js` |
| `www/js/include.js` | `www/shared/core/include.js` |
| `www/js/services/internalService.js` | `www/shared/core/internalService.js` |
| `www/js/main.js` | `www/features/home/home.js` |
| `www/js/chatbot.js` | `www/features/chatbot/chatbot.js` |
| `www/js/services/chatService.js` | `www/features/chatbot/chatService.js` |
| `www/js/services/authService.js` | `www/features/auth/authService.js` |
| `www/js/services/quoteService.js` | `www/features/quote/quoteService.js` |
| `www/js/services/contactService.js` | `www/features/contact/contactService.js` |
| `www/chalet-m1-duo-final.html` | `www/features/model/models-gallery.html` *(renamed)* |
| `www/{mer,classique,habitation,compact,fam,luxe,bureaux,modulaire}.html` | `www/features/model/` |
| `www/simulate-quote.html` | `www/features/quote/simulate-quote.html` |
| `www/suivi-client.html` | `www/features/client-tracking/suivi-client.html` |
| `www/login.html`, `www/register.html` | `www/features/auth/` |
| `www/AGENT.html` | `www/features/agent/AGENT.html` |
| `www/ADMIN-dashboard.html` | `www/features/admin/ADMIN-dashboard.html` |
| `www/images/` (44 files) | `www/shared/images/` |
| `www/css/style.css` | `www/shared/css/style.css` |
| `www/data/*` | `www/shared/data/` |
| `www/js/chalet_mobile_dump.sql` | `backend/chalet_mobile_dump.sql` |

`index.html` and `404.html` remain at `www/` root (Flask pins `index.html` via the root route + SPA fallback). All moves used `git mv` (history preserved).

---

## 3. Deleted files

| File | Reason |
|---|---|
| `www/chalet-m1.html` | Orphaned gallery duplicate — 0 inbound links; its "Détails" buttons dead-ended at the quote page. |
| `www/acil.html` | Legacy near-duplicate of `index.html` — 0 inbound nav links. |
| `www/models.html` | Legacy alternate gallery — 0 inbound nav links. |
| `www/nlp.json` | Referenced nowhere. |
| `www/js/LANCER.bat` | **Deleted** (not moved): byte-identical to the existing `LANCER.bat` at repo root. |

---

## 4. Rewritten paths

All intra-site references converted to **absolute leading-slash** paths.

- **Scripts:** `js/config.js` → `/shared/core/config.js` (+ auth/api/state/include); `js/services/<x>Service.js` → feature locations (`/features/auth/authService.js`, `/features/quote/quoteService.js`, `/features/contact/contactService.js`, `/shared/core/internalService.js`, `/features/chatbot/chatService.js`); `js/chatbot.js` → `/features/chatbot/chatbot.js`.
- **Assets:** `"images/…"` / `url(images/…)` → `/shared/images/…`; `"css/…"` → `/shared/css/…`. CDN `https://…` URLs left untouched (anchored the rewrite to a preceding quote/paren).
- **Inter-page links + inline JS navigations (all HTML):** `index.html` → `/index.html`; gallery → `/features/model/models-gallery.html`; `simulate-quote/login/register/suivi-client/AGENT/ADMIN-dashboard` and the 8 model pages → their `/features/...` paths.
- **`shared/core/auth.js`:** added a central `ROUTES` map + a single `PROTECTED` set; replaced every bare redirect literal (`login.html`, `index.html`, `AGENT.html`, `ADMIN-dashboard.html`) with `ROUTES.*`; de-duplicated the two `protectedPages` arrays (basename detection retained — survives the move).
- **`features/chatbot/chatbot.js`:** model-card `page:` values → `/features/model/*.html`; quoted `images/` → `/shared/images/`; `suivi-client.html` links/nav → absolute. The greeting-time basename detection (`pathname.split('/').pop() || 'index.html'`) was intentionally left as-is.
- **`index.html`:** added `<script src="/features/home/home.js"></script>`.

---

## 5. Verification

| Check | Result |
|---|---|
| Disk-existence of every absolute local ref (60 unique) | **0 missing** |
| HTTP sweep — 11 pages | all `200 text/html` |
| HTTP sweep — 13 JS/asset paths | JS `200 text/javascript`, `logo.png` `200 image/png`, `style.css` `200 text/css` |
| Old paths (`/js/config.js`, `/login.html`, `/AGENT.html`, `/images/logo.png`) | `200 text/html` = SPA fallback (files gone, nothing references them) |
| `GET /health` | `200` |
| `GET /api/quotes` (no auth) | `401` (auth enforced) |
| `POST /api/auth/login` (admin) | `200` (token issued) |
| `POST /api/contact` | `201` |
| `node --check` on all JS | **13/13 OK** |

**Baseline (Phase 0)** was captured before any change (same routes returned 200; admin login 200) and matched after migration.

---

## 6. Manual fixes / deviations from the literal plan

1. **`home.js` hardened (necessary).** The old `main.js` was orphaned (never loaded) and had no null-guards. index.html has most of its target elements but not all (e.g. no `testimonialTrack`). To satisfy Phase 8 (wire it) **and** Phase 9 (no console errors), null-guards were added to every block (the exact `WWW_ARCHITECTURE.md` P9 fix) and its hero images were pointed to `/shared/images/`. Behaviour is unchanged where elements exist; it simply no longer throws where they don't.
2. **`www/js/LANCER.bat` deleted, not moved** — it was byte-identical to the repo-root `LANCER.bat`.
3. **`chatService.js` comment** updated so it no longer names the deleted pages.
4. **`backend/app.py` left untouched** (rule 1). Its startup banner still prints the old `…/AGENT.html` / `…/ADMIN-dashboard.html` URLs — cosmetic only; listed below as debt.
5. **Note on commit history:** the Phase 1 commit also swept in previously-uncommitted work from earlier sessions (the `config/api/state/services` integration layer + the planning docs), since the working tree was dirty. Functionally fine; flagged for transparency.

**Failures:** none.

---

## 7. What could NOT be verified headlessly

No browser was driven, so live **console output** and **click-through interaction** were not observed directly. They are covered indirectly by: the 60/60 disk-existence check (no broken `src`/`href`), the content-type sweep (no JS served as HTML), and the `home.js`/`auth.js`/`chatbot.js` null-guards (no throw on missing elements). A manual click-through (home → gallery → model → quote → login → register → client tracking → agent → admin → chatbot, Network tab open) is still recommended as the final human gate.

---

## 8. Remaining technical debt (out of scope here)

- **Dashboards keep their own inline `api()`/`apiFetch()` wrapper** (now relative `/api`, not the shared `window.api`). Migrating their call sites to the shared layer is a follow-up; their top-level `function api(){}` would clobber `window.api`, so it needs a rename first.
- **Cross-feature JS reach** (by design): `client-tracking` loads `/features/quote/quoteService.js`; both work via absolute paths but those folders aren't fully self-contained.
- **Dead-but-kept files:** `shared/core/include.js`, `shared/core/internalService.js`, `shared/css/style.css`, `shared/data/algeria-wilayas-58-points.*` (geodata is inlined in the quote page). Kept intentionally.
- **Missing backend routes referenced by the frontend** (pre-existing, see `AUDIT_REPORT.md`): `/api/quotes/<id>/update` (H3), `/api/chat` for the chatbot (H2/H4). The `Annule` status is still not accepted by the backend (M1).
- **Cosmetic:** `backend/app.py:144-145` startup banner prints stale page URLs.
- **Security items from `AUDIT_REPORT.md` are untouched** by this migration (e.g. the `login.html` hardcoded backdoor C4, the now-`backend/`-resident SQL dump C3). They remain open.
- **SPA-fallback masking:** any future mistyped path returns `index.html` (200) rather than 404 — keep this in mind when adding pages.

---

## 9. Commits (branch `frontend-feature-migration`)

```
phase 1   delete dead files, move misfiled
phases 2-4 create feature structure, move files (git mv)
phase 5   rewrite all paths to absolute
phases 6-7 centralize routes in auth.js, fix chatbot nav
phase 8   harden + wire home.js
```

Nothing has been merged to `main`; nothing pushed. Backend architecture, repositories, and database integration were not modified.
