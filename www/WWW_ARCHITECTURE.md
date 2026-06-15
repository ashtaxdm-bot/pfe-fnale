# `www/` Frontend — Architecture, Conception & Refactor Recommendations

> **Purpose.** A complete, self-contained reference for the `www/` frontend so that an implementing agent (or a new developer) can understand it and improve it **without any prior context**. It documents what every page is, how the pieces fit together, the navigation flow, the things that currently make the code hard to read and debug, and a concrete, **vanilla-only** plan to fix them (no build tool, no framework — it must keep running with `python backend/app.py`).
>
> **Scope.** Frontend structure & maintainability only. **Security/back-end bugs are covered in [`../AUDIT_REPORT.md`](../AUDIT_REPORT.md)** and are only cross-referenced here, never duplicated.
>
> **Constraint set by the project owner.** Keep it vanilla. Recommendations below use only browser-native features (`fetch`, DOM, plain `<script>`/`<link>`). No npm, no bundler.

---

## 0. How to use this document

- Sections 1–6 = **conception & architecture** (what exists today).
- Section 7 = **problems** that hurt readability/debuggability, each with file evidence.
- Sections 8–9 = **target structure + step-by-step refactor**, ordered low-risk-first.
- Section 10 = quick-reference tables + a "definition of done" checklist.
- Line numbers reflect the repository at audit time — verify before editing.

---

## 1. Overview

A static, multi-page website for an Algerian mobile-chalet (prefab home) business. It is **plain HTML + Tailwind (via CDN) + vanilla JavaScript**, served as static files by the Flask backend (`backend/app.py` serves the `www/` folder; the same Flask app also exposes the `/api/*` JSON API).

- **No build step.** Pages are opened directly (served by Flask). There is no `package.json`, no bundler, no transpilation.
- **No templating/components.** Every page is a full, standalone HTML document.
- **~21,600 lines of HTML across ~22 pages**, plus 3 shared JS files, 1 (largely unused) CSS file, and 2 data files.

### Tech inventory

| Thing | How it's loaded | Notes |
|---|---|---|
| Tailwind CSS | `<script src="https://cdn.tailwindcss.com">` on ~17 pages | CDN; some pages add an inline `tailwind.config` |
| Font Awesome | CDN `<link>` | icons |
| Google Fonts | CDN `@import` / `<link>` | |
| `js/auth.js` | included on ~19 pages | session/auth helper (see §4) |
| `js/chatbot.js` | included on ~17 pages | floating chatbot widget |
| `js/main.js` | **referenced by no page** | homepage UI helpers — effectively dead (see §7) |
| `css/style.css` | linked by ~15 pages | **effectively unused** — pages style themselves inline (see §7) |

---

## 2. Page inventory

Audience: **Public** (no login), **Client** (logged-in customer), **Staff** (`agent`/`admin`).

| Page | LOC | Audience | Purpose |
|---|---:|---|---|
| `index.html` | 944 | Public | Homepage: hero, model highlights, brand story, testimonials, contact form. |
| `chalet-m1-duo-final.html` | 999 | Public | **Models gallery / hub** — grid of model cards linking to each model page. Has inline `tailwind.config`. |
| `chalet-m1.html` | 987 | Public | Near-duplicate of the gallery/hub (legacy alternate — see §7). |
| `models.html` | 874 | Public | Alternate models listing + a chatbot that tries to call the Anthropic API directly (broken — see `AUDIT_REPORT.md` H4). |
| `compact.html` | 970 | Public | Model detail page (Compact 40 m²). |
| `classique.html` | 969 | Public | Model detail page (Classique 60 m²). |
| `habitation.html` | 969 | Public | Model detail page. |
| `mer.html` | 968 | Public | Model detail page (Mer 55 m²). |
| `fam.html` | 962 | Public | Model detail page (Familial 80 m²). |
| `acil.html` | 856 | Public | Model detail page. |
| `luxe.html` | 225 | Public | Model detail (short/minified variant). |
| `modulaire.html` | 217 | Public | Model detail (short/minified variant). |
| `bureaux.html` | 216 | Public | Model detail (office, short/minified variant). |
| `simulate-quote.html` | 2,910 | Public→Client | Interactive quote builder (options, surface, wilaya map, price). Submits to `/api/quotes`. |
| `register.html` | 244 | Public | Account creation. **Calls the wrong URL** → falls back to localStorage (`AUDIT_REPORT.md` H1). |
| `login.html` | 445 | Public | Login + forgot-password tabs. **Contains a hardcoded admin backdoor** (`AUDIT_REPORT.md` C4). |
| `suivi-client.html` | 764 | Client | Customer project tracker: quotes, status, construction progress, payments, messages. |
| `AGENT.html` | 2,253 | Staff (agent) | Agent dashboard: quotes pipeline (kanban), visits, construction, invoices, internal messaging, devis/invoice PDF. |
| `ADMIN-dashboard.html` | 4,856 | Staff (admin) | Admin dashboard: KPIs/revenue, users & agent approval, all quotes, contacts, messaging, charts. |
| `404.html` | 15 | Public | Not-found page. |

---

## 3. Shared assets (the thin shared layer)

| File | LOC | What it is | Who uses it |
|---|---:|---|---|
| `js/auth.js` | 212 | The one genuinely shared module. An IIFE exposing `Auth.{getToken,getUser,isLoggedIn,getRole,saveSession,logout,requireAuth,redirectAfterLogin,updateNavbar}`. Stores session in `localStorage`/`sessionStorage`; syncs across tabs via `BroadcastChannel` + `storage` events; auto-updates navbar on `DOMContentLoaded`. | ~19 pages |
| `js/chatbot.js` | 1,035 | Floating chatbot widget (config, CSS-in-JS, rule-based intent matching, optional AI call). | ~17 pages |
| `js/main.js` | 171 | Homepage UI behaviours (mobile menu toggle, hero slider, tabs, scrollers, testimonial slider). Carries a **3rd-party license header** (`alikacemyoucef9@gmail.com`). **Not referenced by any page** — homepages appear to re-implement these inline. | none (dead) |
| `css/style.css` | 156 | Inputs, hero animations, property-card hover, scrollbar hiding, testimonial styles. **Effectively unused** — pages rely on inline `<style>` + Tailwind. | linked by ~15 pages but rules don't drive the visible pages |
| `data/algeria-wilayas-58-points.js` | 934 | The 58 Algerian wilayas as point geodata. Used by the quote/map flow. | quote/map flow |
| `nlp.json` | small | A few sample products (name/price/type/image). **Not referenced anywhere** — leftover mock data. | none (dead) |
| `js/LANCER.bat`, `js/chalet_mobile_dump.sql` | — | A stray copy of the launcher and a **full SQL dump** that should not live in the web root (`AUDIT_REPORT.md` C3). | n/a |

---

## 4. Architecture today — "inline everything"

There is **no separation of layers**. Each HTML file is self-contained and repeats the same scaffolding.

### Anatomy of a typical page

```
<head>
  Tailwind CDN <script>           ← repeated on every page
  Font Awesome / Google Fonts     ← repeated
  (sometimes) inline tailwind.config
  <style> … 50–300 lines …</style> ← page-local CSS, largely duplicated between pages
</head>
<body>
  <nav> … navbar markup … </nav>   ← COPY-PASTED into every page (~40 lines each)
  <main> … page content … </main>
  <footer> … </footer>             ← COPY-PASTED into every page
  <script src="js/auth.js"></script>
  <script> … page logic, all in global scope … </script>  ← 1–9 inline blocks per page
  <script src="js/chatbot.js"></script>
</body>
```

### The two dashboard monoliths

`ADMIN-dashboard.html` (4,856 lines) and `AGENT.html` (2,253 lines) are the heaviest files. Rough composition:

| | Inline CSS | Markup | Inline JS |
|---|---:|---:|---:|
| `ADMIN-dashboard.html` | ~204 lines | ~1,800 lines | ~2,850 lines |
| `AGENT.html` | ~52 lines | ~1,100 lines | ~1,100 lines |

Each dashboard's JS is **one large inline script** with dozens of global functions and module-level state variables (e.g. `allQ`, `allU`, `allC`, `curQ`). Each defines its **own fetch wrapper** — `api()` in admin (~line 2153), `apiFetch()` in agent (~line 816) — that are near-identical. Helper functions (`toast`, `esc`, `fmtP`, `fmtD`, `closeMod`) and the **status→label/colour maps** are copy-pasted between the two files.

### Auth / role enforcement

`auth.js` provides `Auth.requireAuth(roles)`, but the dashboards **also** do their own manual checks (`if (!tok || !user || user.role !== "admin") …`). Enforcement is therefore duplicated and inconsistent across pages. (Note: all of this is **client-side only** — real authorization must live in the backend; see `AUDIT_REPORT.md` C5.)

---

## 5. Navigation / user-journey flow

```
                         index.html  (home)
                              │
        ┌─────────────────────┼───────────────────────────┐
        │                     │                            │
  chalet-m1-duo-final.html   simulate-quote.html      login.html / register.html
  (models gallery/hub)        (quote builder)               │
        │                          │                  ┌─────┴───────────────┐
   ┌────┴───────────────┐          │ submit           │                     │
   │  model detail pages │         ▼                  ▼                     ▼
   │  compact.html       │   POST /api/quotes   ADMIN-dashboard.html   AGENT.html
   │  classique.html     │                       (role=admin)          (role=agent)
   │  mer.html  fam.html │
   │  habitation.html    │   suivi-client.html  ← client logs in to track their quotes
   │  acil.html  luxe…   │
   └─────────────────────┘
```

**Shared navbar links (every public page):** Accueil → `index.html` · Modèles → `chalet-m1-duo-final.html` · Contact → `index.html#contact` · Demander un devis → `simulate-quote.html` · Connexion → `login.html` (replaced by a user badge + dashboard link when logged in).

**Post-login redirect** (`auth.js` `redirectAfterLogin`): `admin → ADMIN-dashboard.html`, `agent → AGENT.html`, `client → index.html` (or the page they were trying to reach).

---

## 6. What's actually good here

So the report is balanced and the refactor doesn't throw away working things:

- `auth.js` is a clean, single-responsibility module with cross-tab sync — a solid foundation to build the shared layer on.
- The page set and navigation map to a coherent product (marketing → quote → tracking → staff back-office).
- Tailwind utility classes keep most markup styling local and predictable.
- The chatbot widget is self-contained and degrades gracefully to rule-based replies.

The problems below are about **duplication and organization**, not a broken concept.

---

## 7. Problems that hurt readability & debuggability

### P1 — Navbar & footer are copy-pasted into every page
Each public page embeds the same ~40-line navbar (logo, links, the logged-in/out auth script) and footer **inline**. A change to a nav link must be made in ~15+ files. *Evidence:* identical navbar blocks across `compact.html`, `classique.html`, `mer.html`, etc.
**Impact:** high-friction edits, guaranteed drift (pages fall out of sync).

### P2 — The model detail pages are ~99% duplicate clones
`compact / classique / mer / fam / habitation / acil` are the same ~860–970-line template differing only in **text, price, and images**. `bureaux / modulaire / luxe` are shorter minified variants of the same idea.
**Impact:** any structural/style fix must be replicated 6–10×. This is the single biggest maintainability cost in `www/`.

### P3 — `chalet-m1.html` ≈ `chalet-m1-duo-final.html`
Two near-identical (~987 / ~999-line) gallery/hub pages. One is legacy.
**Impact:** unclear which is canonical; edits land in the wrong file.

### P4 — Inline-everything (CSS + JS) with no separation
Every page carries its own `<style>` (50–300 lines, heavily duplicated) and inline `<script>` blocks. The dashboards bury ~1,100–2,850 lines of JS inside the HTML.
**Impact:** can't diff logic cleanly, can't set breakpoints by file, browser devtools show one giant inline blob, no reuse.

### P5 — Duplicate fetch wrappers & global-scope JS in the dashboards
`api()` (admin) and `apiFetch()` (agent) are near-identical but separate. Helpers (`toast`, `esc`, `fmtP`, `fmtD`) and state are all global, copy-pasted between the two dashboards.
**Impact:** a fix to request handling must be made twice; global names risk collisions; hard to test.

### P6 — Magic strings: status enums hardcoded 31+ times
Status values (`"Nouveau"`, `"Contacte"`, `"En attente"`, `"Visite programmee"`, `"Ferme"`, `"Paye"`, …) and their icons/labels/CSS classes are re-declared across the dashboards, dropdowns, and filters with **no single source of truth**. This is also why the client "Annule" status silently fails (`AUDIT_REPORT.md` M1).
**Impact:** inconsistent labels, easy typos, status bugs.

### P7 — Mixed API base hosts
Some pages call `http://localhost:5000`, others `http://127.0.0.1:5000` (see `AUDIT_REPORT.md` M4). Hardcoded in each file.
**Impact:** fragile; only works today because CORS is wide open; impossible to repoint the API in one place.

### P8 — Dead / confusing code
- `js/main.js` — referenced by **no** page (homepage re-implements its behaviour inline).
- `nlp.json` — referenced nowhere.
- Duplicate CSS rules **within** a single page (e.g. `.points-title` defined multiple times in `compact.html`).
- `css/style.css` — linked but its rules don't drive the visible pages.
- `js/LANCER.bat`, `js/chalet_mobile_dump.sql` — don't belong in the web root.

### P9 — No null-guards / no comments
`js/main.js:7` does `menuBtn.addEventListener(...)` with no existence check (and `navbar`, `heroBg`, `tabs[0]`): on a page missing those elements it throws and halts the script. Across the codebase there are almost no comments explaining intent.
**Impact:** silent breakage and slow onboarding.

> **Security note (do not fix here):** XSS exposure from ~141 `innerHTML` usages, the `login.html` backdoor, and the public SQL dump are tracked in `AUDIT_REPORT.md` (L5, C4, C3). The refactor below must **not** regress them — e.g. don't move the hardcoded credentials into a shared `config.js`; delete them.

---

## 8. Recommended target structure (vanilla, no build)

Everything below is browser-native. It runs exactly as today (Flask serving `www/`); the only new requirement is that pages are loaded over HTTP (already true) so `fetch()` of partials works — `file://` would block it.

```
www/
  partials/
    navbar.html          # single source of truth for the navbar
    footer.html          # single source of truth for the footer
  js/
    config.js            # API_BASE (ONE value), STATUS_MAP, MODELS, route constants
    api.js               # ONE fetch wrapper: base URL + auth header + JSON parse + errors
    auth.js              # existing; ADD Auth.requireRole(role)
    include.js           # tiny loader: inject partials/*.html into [data-include] elements
    page-model.js        # render a model detail page from data/models.json by ?id=
    chatbot.js           # existing
  css/
    components.css       # shared navbar/footer/button/badge/card/toast styles
  data/
    models.json          # ALL model content (name, price, surface, images, equipment, idealFor…)
    algeria-wilayas-58-points.js   # keep; load only on the quote page
  model.html             # ONE template page → model.html?id=compact renders any model
  index.html  login.html  register.html  simulate-quote.html
  suivi-client.html  ADMIN-dashboard.html  AGENT.html  models.html  404.html
```

### How each piece works (no framework)

- **Shared navbar/footer** — put `<div data-include="partials/navbar.html"></div>` where the navbar goes, and load `js/include.js`, which on `DOMContentLoaded` does:
  ```js
  document.querySelectorAll('[data-include]').forEach(async el => {
    const html = await fetch(el.dataset.include).then(r => r.text());
    el.outerHTML = html;
    Auth.updateNavbar();           // re-bind auth state after injection
  });
  ```
  Kills P1.

- **One model page** — `model.html?id=compact` reads the `id`, looks it up in `data/models.json`, and `page-model.js` renders the sections. The 10 clone files become 3-line redirects (`<meta http-equiv="refresh" content="0;url=model.html?id=compact">`) and are later deleted. Kills P2/P3.

- **`js/config.js`** — the single place for `API_BASE` and the status map:
  ```js
  const API_BASE = "http://127.0.0.1:5000";
  const STATUS_MAP = {
    "Nouveau":          { label: "Nouveau",            icon: "📥", cls: "st-new" },
    "Contacte":         { label: "Contacté",           icon: "📞", cls: "st-contact" },
    "En attente":       { label: "En attente",         icon: "⏳", cls: "st-wait" },
    "Visite programmee":{ label: "Visite programmée",  icon: "📅", cls: "st-visit" },
    "Ferme":            { label: "Fermé",              icon: "✅", cls: "st-done" },
    "Paye":             { label: "Payé",               icon: "💰", cls: "st-paid" },
    "Annule":           { label: "Annulé",             icon: "🚫", cls: "st-cancel" },
  };
  ```
  Kills P6/P7. (Keep this list in sync with the backend whitelist in `backend/routes/quote_routes.py`.)

- **`js/api.js`** — one wrapper replacing `api()`/`apiFetch()`:
  ```js
  async function api(path, opts = {}) {
    const r = await fetch(API_BASE + path, {
      method: (opts.method || "GET"),
      headers: { "Content-Type": "application/json",
                 ...(Auth.getToken() ? { Authorization: "Bearer " + Auth.getToken() } : {}) },
      body: opts.body ? JSON.stringify(opts.body) : undefined,
    });
    const data = await r.json().catch(() => ({}));
    if (!r.ok) throw new Error(data.message || ("Erreur " + r.status));
    return data;
  }
  ```
  Kills P5.

- **`css/components.css`** — move the navbar/footer/button/badge/card/toast styles here, link it from pages, and keep only page-specific rules inline. Delete duplicate rules and `css/style.css` once confirmed unused. Trims P4/P8.

- **`Auth.requireRole(role)`** in `auth.js` — one guard the dashboards call at the top instead of bespoke checks. Kills the duplicated checks in P-auth. (Reminder: client-side guard only; the real check is backend.)

---

## 9. Step-by-step refactor sequence (low-risk first, each step independently shippable)

1. **Centralize constants.** Add `js/config.js` (`API_BASE`, `STATUS_MAP`, `MODELS`). Replace hardcoded hosts and status strings page-by-page. *Fixes P6, P7 and `AUDIT_REPORT.md` M4.* Lowest risk.
2. **Centralize requests.** Add `js/api.js`; replace the inline `api()`/`apiFetch()` in both dashboards. *Fixes P5.*
3. **Extract navbar/footer.** Add `partials/navbar.html`, `partials/footer.html`, `js/include.js`; replace the inline markup on every page with `data-include`. *Fixes P1.*
4. **Extract shared CSS.** Add `css/components.css`; move duplicated inline styles into it; remove duplicate rules; delete `css/style.css` if confirmed unused. *Fixes part of P4/P8.*
5. **Collapse the model pages.** Build `data/models.json` + `model.html` + `js/page-model.js`; convert the 10 clones to redirects, verify, then delete them and the legacy `chalet-m1.html`. *Fixes P2/P3 — the biggest win.*
6. **Unify auth guards.** Add `Auth.requireRole()`; replace per-page manual role checks.
7. **Remove dead code & add guards.** Delete `nlp.json`, unused `main.js` (or wire it into the homepage and add null-guards per P9), and stray web-root files (`js/LANCER.bat`, `js/chalet_mobile_dump.sql` — the latter per `AUDIT_REPORT.md` C3).
8. **(Optional, larger) Split dashboard JS.** Move each dashboard's inline `<script>` into a few `js/admin/*.js` / `js/agent/*.js` files loaded via `<script src>` — still no build step. Tackle only after steps 1–7 land.

Each step is mergeable on its own; if a step regresses a page, it can be reverted without touching the others.

---

## 10. Quick reference

### Files → concern

| Concern | Files |
|---|---|
| Shared session/auth | `js/auth.js` (add `requireRole`) |
| New shared layer (to create) | `js/config.js`, `js/api.js`, `js/include.js`, `js/page-model.js`, `partials/navbar.html`, `partials/footer.html`, `css/components.css`, `data/models.json`, `model.html` |
| Duplicated model pages (to collapse) | `compact/classique/mer/fam/habitation/acil/luxe/modulaire/bureaux.html`, `chalet-m1.html`, `chalet-m1-duo-final.html` |
| Monolith dashboards (to split, optional) | `ADMIN-dashboard.html`, `AGENT.html` |
| Mixed API host / magic strings | every page calling the API (see §7 P6/P7) |
| Dead / misplaced files | `js/main.js`, `nlp.json`, `css/style.css`, `js/LANCER.bat`, `js/chalet_mobile_dump.sql` |

### Definition of done

- [ ] One `API_BASE` and one `STATUS_MAP`, imported everywhere (no more `localhost`/`127.0.0.1` split, no inline status strings).
- [ ] One `api()` wrapper used by both dashboards.
- [ ] Navbar/footer exist once in `partials/` and are injected via `data-include`.
- [ ] All model detail pages render from `model.html?id=…` + `data/models.json`; clones removed.
- [ ] Shared styles live in `css/components.css`; `css/style.css` removed if unused.
- [ ] Dead files removed; `main.js` either wired-in with null-guards or deleted.
- [ ] Pages still load and function under `python backend/app.py` (HTTP origin, so `fetch` of partials works).
- [ ] No security regression vs `AUDIT_REPORT.md` (no credentials moved into shared JS; SQL dump removed from web root).
```
