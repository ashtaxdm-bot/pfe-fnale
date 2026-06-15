# Catalog → Database (Single Source of Truth) — Report

**Goal:** move the website's content (chalet models, quote options, testimonials) out of hardcoded frontend files and into the MySQL database, render every page from the API, and let admin edits/deletes show up live.

**Result: ✅ Done & verified.** The catalog now lives in MySQL; pages render from `/api/*`; admin CRUD changes are immediately reflected on the public site.

---

## 1. What became database-driven

| Data | Table | Seeded | Was hardcoded in | Now served by |
|---|---|---:|---|---|
| Chalet models | `catalog_models` | 6 | chatbot.js, gallery, 8 clone pages | `GET /api/models`, `GET /api/models/<slug>` |
| Quote options/equipment | `catalog_options` | 24 | simulate-quote.html (checkboxes) | `GET /api/options` |
| Testimonials | `testimonials` | 3 | index.html (default array) | `GET /api/testimonials` |

Each table also has admin write endpoints: `POST` (create), `PUT /<id>` (update), `DELETE /<id>` — all guarded by `@role_required("admin")`. Public GETs return only `active` items (admin uses `?all=1`).

## 2. Backend

- **Models:** `backend/models/catalog_model.py`, `catalog_option.py`, `testimonial.py` (+ exported in `models/__init__.py`, which now also exports the previously-missing `InternalMessage`).
- **Routes:** `backend/routes/catalog_routes.py` (`catalog_bp`, prefix `/api`) — registered in `app.py`.
- **Tables:** created at startup with `__table__.create(checkfirst=True)` — only the 3 new tables, never touching the existing 4 (migration-safe).
- **Seed:** `_seed_catalog()` loads `backend/catalog_seed.json` **only if a table is empty** (idempotent). The seed JSON was extracted from the original frontend (UTF-8 preserved).
- **Backup:** `backend/chalet_mobile_dump.sql` refreshed to include all 7 tables + catalog data.

## 3. Frontend (now renders from the DB)

- **`features/model/models-gallery.html`** — the 8 hardcoded cards replaced by `#modelsGrid` populated from `/api/models`.
- **`features/model/model.html`** — NEW single data-driven detail page (`model.html?id=<slug>`) rendering from `/api/models/<slug>`. The **8 clone pages were collapsed** into 7-line redirect stubs pointing here (`fam→familial`, `bureaux→bureau`; `habitation`/`modulaire` → gallery). ~7,500 lines of duplicate HTML removed.
- **`features/quote/simulate-quote.html`** — the 24 hardcoded option checkboxes replaced by `#optionsContainer` populated from `/api/options`. Pricing still works (the simulator uses event delegation + queries the DOM at call time); guest price-masking preserved.
- **`index.html`** — testimonials rendered from `/api/testimonials` (default array removed).
- **`features/chatbot/chatbot.js`** — the hardcoded `CATALOG` (86 lines) replaced by a fetch of `/api/models`.

## 4. Admin management (so deletes/edits "show up")

- **NEW `features/admin/catalog.html`** — an admin-only manager with tabs for **Modèles / Options / Avis**, each with a table (Edit/Delete) and an Add/Edit form. Uses the shared `api.js` layer (admin JWT). Linked from the admin dashboard sidebar ("Gérer le catalogue").

## 5. Verification (live, MySQL-backed)

- Public counts: **models=6, options=24, testimonials=3**.
- **Delete-reflects proof:** admin create → public `/api/models` 6→**7**; admin delete → **7→6**. A deleted model disappears from the gallery (which renders from that list). Same CRUD verified earlier for options/testimonials.
- Auth: catalog writes return **401** without a token (admin-only).
- Pages serve **200**: gallery, `model.html`, `model.html?id=compact`, the redirect stubs, simulate-quote, and the admin catalog manager.
- Dynamic containers present (`#modelsGrid`, `#optionsContainer`); **no hardcoded model/option/testimonial data remains** in those pages.
- No SQLite file regenerated — MySQL remains the only store.

## 6. How to use

- **Edit content:** log in as admin (`admin@chaletmobile.dz / Admin123!`) → dashboard → **Gérer le catalogue** (`/features/admin/catalog.html`). Add/edit/delete models, options, testimonials. Changes appear immediately on the gallery, model pages, quote simulator, homepage, and chatbot.
- **Restore/seed:** the DB is the source of truth. `backend/catalog_seed.json` only seeds empty tables (first run). `backend/chalet_mobile_dump.sql` is the full backup.

## 7. Notes / follow-ups (not blocking)

- Model **detail content** is now the catalog fields (image, size, price, rooms/baths, rating, tags, description). The old clones had extra marketing prose/equipment lists that were not migrated — add columns (e.g. `equipment` JSON) later if you want richer detail pages.
- Public **testimonial submission** on the homepage is display-only now (the form isn't wired to a public write endpoint — testimonials are managed by admin). Add a public/moderated POST if you want visitor reviews.
- The simulator's **base model prices** (Mobile Basic/Medium/Premium, per-m² fixed) remain in `simulate-quote.html` — those are a separate pricing config from the marketing catalog; tell me if you want them DB-driven too.
- Security items in `AUDIT_REPORT.md` remain open (catalog write endpoints are admin-JWT-guarded, but rotate the secret keys etc.).
