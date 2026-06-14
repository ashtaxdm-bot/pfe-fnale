/**
 * config.js — Single source of truth for frontend ↔ backend communication.
 *
 * Load this BEFORE api.js and any service. It is plain (no module system) and
 * exposes everything on window.CONFIG so every page sees the same values.
 *
 * API_BASE is RELATIVE ("/api"). The site is served by Flask (backend/app.py),
 * so the frontend and the API share one origin — relative paths "just work" and
 * there is no more http://localhost vs http://127.0.0.1 mismatch.
 * (If you ever open a page via file://, fetch() of /api will fail — serve via Flask.)
 */
window.CONFIG = {
  API_BASE: "/api",

  // Quote statuses — MUST match the backend whitelist in
  // backend/routes/quote_routes.py (update_status `allowed` list).
  // NOTE: "Annule" is used by the client cancel flow but the backend does not
  // yet accept it (see AUDIT_REPORT.md M1) — add it server-side to enable cancel.
  STATUS: {
    NEW:          "Nouveau",
    CONTACTED:    "Contacte",
    WAITING:      "En attente",
    VISIT:        "Visite programmee",
    CONSTRUCTION: "En construction",
    DELIVERED:    "Livre",
    CLOSED:       "Ferme",
    PAID:         "Paye",
    CANCELLED:    "Annule",
  },

  // Display metadata for a status (icon + human label + css class).
  // Use CONFIG.statusInfo(value) to render badges consistently everywhere.
  STATUS_META: {
    "Nouveau":           { label: "Nouveau",            icon: "📥", cls: "st-new" },
    "Contacte":          { label: "Contacté",           icon: "📞", cls: "st-contact" },
    "En attente":        { label: "En attente",         icon: "⏳", cls: "st-wait" },
    "Visite programmee": { label: "Visite programmée",  icon: "📅", cls: "st-visit" },
    "En construction":   { label: "En construction",    icon: "🏗️", cls: "st-build" },
    "Livre":             { label: "Livré",              icon: "🚚", cls: "st-deliver" },
    "Ferme":             { label: "Fermé",              icon: "✅", cls: "st-done" },
    "Paye":              { label: "Payé",               icon: "💰", cls: "st-paid" },
    "Annule":            { label: "Annulé",             icon: "🚫", cls: "st-cancel" },
  },

  statusInfo: function (value) {
    return this.STATUS_META[value] || { label: value || "—", icon: "•", cls: "st-unknown" };
  },
};
