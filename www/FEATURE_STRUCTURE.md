# Frontend Feature Structure

Final recommended **feature-based** layout for `c:\work\pfe-fnale\www` — vanilla HTML + Tailwind/CDN + plain JS, served by Flask, **no build tool**. Each feature gets its own correctly-named folder co-locating its page(s) + that feature's JS; cross-cutting plumbing lives in `shared/`.

> Companion docs: [`../AUDIT_REPORT.md`](../AUDIT_REPORT.md) (backend + security) and [`WWW_ARCHITECTURE.md`](WWW_ARCHITECTURE.md) (current frontend architecture). This document is the **target structure + migration plan**; it does not change behaviour, only file organization.

## Key design decisions
- **Gallery fold:** `chalet-m1-duo-final.html` is the canonical models gallery (every navbar + every "Voir tous les modèles" button targets it — 30+ inbound links). `chalet-m1.html` has **zero** inbound links and its "Détails" buttons dead-end at the quote page → it is an orphaned duplicate and is **deleted**.
- **`auth.js` (core plumbing) vs `authService.js` (auth-domain API calls)** are two different files: `auth.js` → `shared/core/`, `authService.js` → `features/auth/`.
- **`internalService.js`** is shared by both agent + admin → it goes in `shared/core/`, not inside either console.
- **No cosmetic renames** of files whose name the backend banner / `auth.js` route keys depend on (`AGENT.html`, `ADMIN-dashboard.html`) or of the model pages (avoids extra link-rewrite surface). The one deliberate rename is the cryptic gallery → `models-gallery.html`.
- **Absolute leading-slash paths** (`/shared/...`, `/features/...`) everywhere — because Flask serves from web root, absolute paths resolve identically from any folder depth. This is what makes co-location at depth safe.

> **Naming convention (decided):** feature folders use **singular** kebab-case names — `home`, `model`, `quote`, `client-tracking`, `auth`, `contact`, `agent`, `admin`, `chatbot`. (The `model` folder holds the gallery + all model-detail pages, just as `auth` holds login + register.)
>
> **Status:** this is a **plan only** — no files have been moved. Execute via the §6 sequence when ready.

---

## 1. Final feature list

| Feature (folder) | What it covers |
|---|---|
| `home` | Public landing/marketing page (hero, models teaser, reviews, contact form anchor) + its landing-only UI JS. The contact form is a section of this page (no separate contact page). |
| `model` | The canonical models gallery hub + the 8 per-model detail pages. HTML-only cluster (no feature-specific service JS). |
| `quote` | The devis simulator (`simulate-quote.html`) + `quoteService.js` (`/api/quotes/*`). Top conversion hub. |
| `client-tracking` | Authenticated client dashboard "Mes devis & suivi" (`suivi-client.html`). Consumes `quote/quoteService.js`. |
| `auth` | Login + register pages + `authService.js` (`/api/auth/*`, incl. admin user-mgmt helpers). |
| `contact` | `contactService.js` (`/api/contact/*`). Service-only feature; its UI is the contact section on `home`. |
| `agent` | Agent workspace (`AGENT.html`). |
| `admin` | Admin dashboard (`ADMIN-dashboard.html`). |
| `chatbot` | The self-contained floating "Nour" widget (`chatbot.js`) loaded site-wide + `chatService.js` (its intended, currently-dead API client). |
| *(shared core)* | Not a feature — cross-cutting plumbing: `config/auth/api/state/include`, plus `images/`, `css/`, `data/`, `partials/`. |

---

## 2. Target directory tree (exhaustive)

```
www/
├── index.html                         # MUST stay at root (app.py:81 root route + :89 SPA fallback)
├── 404.html                           # stays at root (conventional error page)
│
├── features/
│   ├── home/
│   │   └── home.js                    # was js/main.js (landing UI: slider, tabs, scrollers)
│   │                                  #   index.html stays at root but loads /features/home/home.js
│   │
│   ├── model/
│   │   ├── models-gallery.html        # was chalet-m1-duo-final.html  (CANONICAL gallery hub)
│   │   ├── mer.html
│   │   ├── classique.html
│   │   ├── habitation.html
│   │   ├── compact.html
│   │   ├── fam.html
│   │   ├── luxe.html
│   │   ├── bureaux.html
│   │   └── modulaire.html
│   │
│   ├── quote/
│   │   ├── simulate-quote.html
│   │   └── quoteService.js            # was js/services/quoteService.js
│   │
│   ├── client-tracking/
│   │   └── suivi-client.html          # loads /features/quote/quoteService.js (cross-feature; see §4)
│   │
│   ├── auth/
│   │   ├── login.html
│   │   ├── register.html
│   │   └── authService.js             # was js/services/authService.js
│   │
│   ├── contact/
│   │   └── contactService.js          # was js/services/contactService.js (no page; UI on home)
│   │
│   ├── agent/
│   │   └── AGENT.html                 # filename kept verbatim (app.py banner + auth route key)
│   │
│   ├── admin/
│   │   └── ADMIN-dashboard.html       # filename kept verbatim (app.py banner + auth route key)
│   │
│   └── chatbot/
│       ├── chatbot.js                 # was js/chatbot.js (loaded on ~17 pages)
│       └── chatService.js             # was js/services/chatService.js (dead; intended replacement)
│
└── shared/
    ├── core/                          # load order: config → auth → api → state
    │   ├── config.js                  # was js/config.js   (API_BASE, STATUS, statusInfo)
    │   ├── auth.js                    # was js/auth.js     (session/guards/navbar + ROUTES map — §4c)
    │   ├── api.js                     # was js/api.js
    │   ├── state.js                   # was js/state.js
    │   ├── include.js                 # was js/include.js  (dead; kept as layout infra)
    │   └── internalService.js         # was js/services/internalService.js (dead; agent+admin shared)
    ├── images/                        # was www/images/  (131 refs / 19 pages — DO NOT rename path)
    ├── css/
    │   └── style.css                  # was css/style.css (dead; kept)
    ├── data/
    │   ├── algeria-wilayas-58-points.js       # orphaned (geodata inlined in HTML); kept
    │   └── algeria-wilayas-58-points.geojson  # orphaned; kept
    └── partials/                      # empty today; future include.js fragments (navbar/footer)

# DELETED (dead / duplicate / misfiled — see §3):
#   www/chalet-m1.html                 (orphaned gallery duplicate — zero inbound links)
#   www/acil.html                      (legacy near-duplicate of index.html — zero inbound nav links)
#   www/models.html                    (legacy alternate gallery — zero inbound nav links)
#   www/nlp.json                       (referenced nowhere)
#   www/js/LANCER.bat                  (dev launcher misfiled under js/ — move to repo root, not www/)
#   www/js/chalet_mobile_dump.sql      (DB dump misfiled under js/ — move to backend/, not www/)
```

> **Note on `index.html`:** it cannot physically move (Flask pins it to `www/` root via `app.py:81` & `:89`). It is conceptually the `home` feature's page; its feature-specific JS lives at `features/home/home.js`, loaded via `<script src="/features/home/home.js">`. This is the one accepted split (root page + feature JS).

---

## 3. Complete file-move mapping

| Current path | New path | Notes |
|---|---|---|
| `www/index.html` | `www/index.html` *(unchanged)* | Pinned to root by `app.py:81` & `:89`. Rewrite its internal refs (§4). |
| `www/404.html` | `www/404.html` *(unchanged)* | Conventional. Rewrite its internal refs (§4). |
| `www/chalet-m1-duo-final.html` | `www/features/model/models-gallery.html` | **Canonical gallery.** Renamed for clarity (link cost in §4a). |
| `www/mer.html` | `www/features/model/mer.html` | |
| `www/classique.html` | `www/features/model/classique.html` | |
| `www/habitation.html` | `www/features/model/habitation.html` | |
| `www/compact.html` | `www/features/model/compact.html` | |
| `www/fam.html` | `www/features/model/fam.html` | |
| `www/luxe.html` | `www/features/model/luxe.html` | |
| `www/bureaux.html` | `www/features/model/bureaux.html` | |
| `www/modulaire.html` | `www/features/model/modulaire.html` | |
| `www/chalet-m1.html` | **DELETE** | Orphaned gallery duplicate: 0 inbound links; "Détails" buttons dead-end at quote. |
| `www/simulate-quote.html` | `www/features/quote/simulate-quote.html` | |
| `www/suivi-client.html` | `www/features/client-tracking/suivi-client.html` | |
| `www/login.html` | `www/features/auth/login.html` | |
| `www/register.html` | `www/features/auth/register.html` | |
| `www/AGENT.html` | `www/features/agent/AGENT.html` | Basename kept verbatim. |
| `www/ADMIN-dashboard.html` | `www/features/admin/ADMIN-dashboard.html` | Basename kept verbatim. |
| `www/acil.html` | **DELETE** | Legacy near-duplicate of `index.html`; 0 inbound nav links. |
| `www/models.html` | **DELETE** | Legacy alternate gallery; 0 inbound nav links. |
| `www/js/config.js` | `www/shared/core/config.js` | |
| `www/js/auth.js` | `www/shared/core/auth.js` | Add central `ROUTES` map (§4c). |
| `www/js/api.js` | `www/shared/core/api.js` | |
| `www/js/state.js` | `www/shared/core/state.js` | |
| `www/js/include.js` | `www/shared/core/include.js` | Dead; kept. |
| `www/js/main.js` | `www/features/home/home.js` | Was orphaned; co-located with home and wired into `index.html`. |
| `www/js/chatbot.js` | `www/features/chatbot/chatbot.js` | |
| `www/js/services/authService.js` | `www/features/auth/authService.js` | |
| `www/js/services/quoteService.js` | `www/features/quote/quoteService.js` | Single canonical copy; client-tracking references it. |
| `www/js/services/contactService.js` | `www/features/contact/contactService.js` | |
| `www/js/services/internalService.js` | `www/shared/core/internalService.js` | Dead; shared by agent+admin → core. |
| `www/js/services/chatService.js` | `www/features/chatbot/chatService.js` | Dead; co-located with widget. |
| `www/css/style.css` | `www/shared/css/style.css` | Dead; kept. |
| `www/images/` *(dir, 131 refs)* | `www/shared/images/` | High-blast-radius mechanical move (§4b). |
| `www/data/algeria-wilayas-58-points.js` | `www/shared/data/algeria-wilayas-58-points.js` | Orphaned; kept. |
| `www/data/algeria-wilayas-58-points.geojson` | `www/shared/data/algeria-wilayas-58-points.geojson` | Orphaned; kept. |
| `www/nlp.json` | **DELETE** | Referenced nowhere. |
| `www/js/LANCER.bat` | **MOVE OUT of www/** → repo root (or delete) | Dev launcher, not frontend. |
| `www/js/chalet_mobile_dump.sql` | **MOVE OUT of www/** → `backend/` (or delete) | DB dump, not frontend (also see AUDIT_REPORT.md C3). |
| *(new)* | `www/shared/partials/` *(empty dir)* | For future `include.js` fragments. |

---

## 4. Path rewrites required after moving

**Global rule (the load-bearing decision):** convert every intra-site reference to a **leading-slash absolute path** (`/shared/...`, `/features/...`). Flask serves from web root, so absolute paths resolve identically from any folder depth. Do **not** use relative paths or a `<base href>` (a `<base>` also rewrites `#anchor` links and relative form actions).

### (a) Inter-page `<a href>` links

| Before (any page) | After |
|---|---|
| `href="index.html"` | `href="/index.html"` (or `href="/"`) |
| `href="chalet-m1-duo-final.html"` | `href="/features/model/models-gallery.html"` |
| `href="simulate-quote.html"` | `href="/features/quote/simulate-quote.html"` |
| `href="login.html"` | `href="/features/auth/login.html"` |
| `href="register.html"` | `href="/features/auth/register.html"` |
| `href="suivi-client.html"` | `href="/features/client-tracking/suivi-client.html"` |
| `href="mer.html"` (and the 7 other models) | `href="/features/model/mer.html"` |
| `href="AGENT.html"` | `href="/features/agent/AGENT.html"` |
| `href="ADMIN-dashboard.html"` | `href="/features/admin/ADMIN-dashboard.html"` |
| `href="index.html#contactForm"` / `href="#contact"` (from non-home pages) | `href="/index.html#contactForm"` |

The gallery **rename** means ~30 `href="chalet-m1-duo-final.html"` occurrences change name *and* path in one edit. The deleted pages have no inbound links → no fix-ups needed.

### (b) `<script src>` / `<link>` / `<img>` / data refs inside each page

| Before | After |
|---|---|
| `<script src="js/config.js">` | `<script src="/shared/core/config.js">` |
| `<script src="js/auth.js">` | `<script src="/shared/core/auth.js">` |
| `<script src="js/api.js">` | `<script src="/shared/core/api.js">` |
| `<script src="js/state.js">` | `<script src="/shared/core/state.js">` |
| `<script src="js/services/authService.js">` | `<script src="/features/auth/authService.js">` |
| `<script src="js/services/quoteService.js">` | `<script src="/features/quote/quoteService.js">` |
| `<script src="js/services/contactService.js">` | `<script src="/features/contact/contactService.js">` |
| `<script src="js/chatbot.js">` | `<script src="/features/chatbot/chatbot.js">` |
| `<img src="images/...">` *(131 refs)* | `<img src="/shared/images/...">` |
| `style="background:url(images/...)"` / inline CSS url() | `url(/shared/images/...)` |
| `<link href="css/style.css">` | `<link href="/shared/css/style.css">` |
| `index.html` only: add | `<script src="/features/home/home.js">` (wires the formerly-orphaned `main.js`) |

Per-page service load order is unchanged (`config → auth → api → state → <service> → page → chatbot`); only URLs change.

Mechanical find/replace per file: `="js/services/` → resolve per-service (above); `="js/` → `="/shared/core/`; `="images/` → `="/shared/images/`; `="css/` → `="/shared/css/`; `(images/` → `(/shared/images/`.

### (c) `shared/core/auth.js` redirect targets & `protectedPages` (the #1 blocker)

All bare-relative redirects in `auth.js` (lines ~50, 62, 68, 81, 87-92, 143, 171, 189) resolve against the *current page's* directory and will break. Replace every literal with one central absolute route map. Add near the top:

```js
const ROUTES = {
  home:     "/index.html",
  login:    "/features/auth/login.html",
  register: "/features/auth/register.html",
  quote:    "/features/quote/simulate-quote.html",
  tracking: "/features/client-tracking/suivi-client.html",
  agent:    "/features/agent/AGENT.html",
  admin:    "/features/admin/ADMIN-dashboard.html",
  models:   "/features/model/models-gallery.html",
};
```

| Site | Before | After |
|---|---|---|
| logout default (:50) | `'login.html'` | `ROUTES.login` |
| `requireAuth` not-logged-in (:62) | `'login.html'` | `ROUTES.login` |
| `requireAuth` wrong-role (:68) | `'index.html'` | `ROUTES.home` |
| intended-dest guard (:81) | substring `'login.html'` | compare against `ROUTES.login` basename |
| `redirectAfterLogin` map (:87-92) | `admin:'ADMIN-dashboard.html', agent:'AGENT.html', client:'index.html'` | `admin:ROUTES.admin, agent:ROUTES.agent, client:ROUTES.home` |
| protected-link click (:143) | `'login.html'` | `ROUTES.login` |
| cross-tab logout (:171, :189) | `'login.html'` | `ROUTES.login` |

`protectedPages` arrays (:169, :187) use `pathname.split('/').pop()` (basename only), which **survives the move** — keep them as basename sets and dedupe into one:

```js
const PROTECTED = new Set(['suivi-client.html','simulate-quote.html','AGENT.html','ADMIN-dashboard.html']);
```

Also: `index.html`'s inline dynamic role-link logic should read from the same `ROUTES` map.

### (d) `chatbot.js` bare-relative navigations

`fetch('/api/quotes/submit')` and the Anthropic call are already absolute — fine. Only its **page navigations** break (lines ~263-278, 701, 788, 861, 897): `'suivi-client.html'` → `/features/client-tracking/suivi-client.html`; model basenames → `/features/model/<name>.html`; `index.html` fallback → `/index.html`.

### (e) `include.js` `data-include` URLs
If revived: `data-include="partials/navbar.html"` → `data-include="/shared/partials/navbar.html"`.

### (f) backend `app.py` serving + hardcoded names
- **Functional: NO change required.** The `<path:filename>` catch-all (`app.py:83-89`) already serves arbitrary nested subpaths; `/api` guard and `index.html` SPA fallback keep working; `config.js` `API_BASE:"/api"` is absolute.
- **Cosmetic only:** update the startup banner so printed URLs aren't stale — `app.py:144` `…/AGENT.html` → `…/features/agent/AGENT.html`; `app.py:145` `…/ADMIN-dashboard.html` → `…/features/admin/ADMIN-dashboard.html`.

---

## 5. Risks & how the Flask catch-all helps

**Where Flask saves you:**
- `<path:filename>` matches slashes → `/features/auth/login.html` is served with **zero backend code changes**.
- `/api/` guard still returns JSON 404s; nested static files never shadow API routes.
- `API_BASE:"/api"` is absolute → the entire service/fetch layer keeps working.
- `protectedPages` basename detection is move-proof.

**Where Flask does NOT help (real risks):**
1. **`index.html` is pinned to root** — leave it there (done).
2. **The SPA fallback hides 404s.** A mistyped moved path doesn't error — `:89` silently serves `index.html`. Missed rewrites are **hard to detect**; you must click-test and watch the Network tab for 404s or "200 returning index.html" on `.js`/`.png`/`.html`. **Dominant operational risk.**
3. **Bare-relative redirects** in `auth.js`/`chatbot.js` silently navigate to the wrong subfolder if a literal is missed.
4. **High-volume mechanical edits:** `images/` alone is 131 refs across 19 pages. Risk is *volume*, not difficulty.
5. **Cross-feature JS reach** (accepted, documented): `client-tracking` loads `/features/quote/quoteService.js`; admin (when wired) loads `/features/auth/authService.js`. Absolute paths so they don't break, but those folders aren't fully self-contained.

---

## 6. Step-by-step migration sequence (low-risk first, each independently verifiable)

Work on a branch. Each step verifiable before the next.

**Step 0 — Baseline.** Start Flask, click through all journeys; note current behaviour as the reference.

**Step 1 — Delete dead/duplicate (zero refs, zero risk).** Remove `nlp.json`, `chalet-m1.html`, `acil.html`, `models.html`. Move `js/LANCER.bat` → repo root, `js/chalet_mobile_dump.sql` → `backend/`. *Verify:* click-through unchanged; grep for any references to the deleted pages → none.

**Step 2 — Create skeleton.** `www/features/{home,models,quote,client-tracking,auth,contact,agent,admin,chatbot}/` and `www/shared/{core,images,css,data,partials}/`. *Verify:* app still runs.

**Step 3 — Move shared assets + absolute refs (lowest blast-radius first).** Move `images/`,`css/`,`data/` → `shared/`. Global find/replace assets only: `="images/`→`="/shared/images/`, `(images/`→`(/shared/images/`, `="css/`→`="/shared/css/`. *Verify:* DevTools Network — all images 200 (not 404, not "200 index.html").

**Step 4 — Move core JS + rewrite core `<script src>`.** Move `config/auth/api/state/include.js` + `internalService.js` → `shared/core/`. Replace `="js/config.js"`→`="/shared/core/config.js"` (+ auth/api/state/include). Don't touch nav literals yet. *Verify:* `login.html` console shows `CONFIG/Auth/api/AppState` defined; 4 core scripts 200.

**Step 5 — Centralize routes in `auth.js` (§4c) + fix `chatbot.js` (§4d).** Add `ROUTES`, replace redirect literals, dedupe `protectedPages`. Move `chatbot.js`+`chatService.js` → `features/chatbot/`, rewrite its page navigations; update `<script src>` refs. *Verify:* logout → `/features/auth/login.html`; chatbot nav lands correctly.

**Step 6 — Move feature services + pages, one feature at a time** (`auth`,`quote`,`contact`,`client-tracking`,`home`,`model`,`agent`,`admin`): move file(s), rewrite that page's `<script src>` for its service + its `<a href>` to absolute. Rename gallery → `model/models-gallery.html` and update the ~30 inbound links in the same commit. Wire `home.js` into `index.html`. *Verify after each feature:* hit its URL directly (200 + render + scripts), click its outbound links.

**Step 7 — Backend cosmetic banner.** Update `app.py:144-145` print URLs. *Verify:* restart, banner correct.

**Step 8 — Full regression click-through (verification gate).** Walk every journey from Step 0 with the **Network tab open**; treat any 404 or unexpected "200 returning index.html" for a `.js`/`.png`/`.html` as a missed rewrite. Confirm zero console errors about undefined globals.

**Step 9 — Commit** (branch first if on `main`; commit/push only when asked).

Relevant source files: `backend/app.py` (80-89 serving, 144-145 banner), `js/auth.js` (route literals ~50-189), `js/chatbot.js` (page-nav literals ~263-278, 701, 788, 861, 897), `js/config.js` (`API_BASE:"/api"`, already absolute), and all surviving `www/*.html` pages.
