/**
 * chatService.js — Owns chatbot ↔ backend communication.
 *
 * ⚠ The backend does NOT yet expose a chat endpoint. The current chatbot pages
 * (chalet-m1.html, chalet-m1-duo-final.html, models.html) try to call the
 * Anthropic API directly from the browser, which cannot work (no key / CORS) —
 * see AUDIT_REPORT.md H2 & H4.
 *
 * The correct design is a backend proxy that holds the API key server-side and
 * adds the x-api-key / anthropic-version headers. Once that route exists
 * (e.g. POST /api/chat), this service is the single client-side entry point.
 *
 * Depends on: api.js (window.api).
 */
window.ChatService = {
  // Send a message + short history to the (future) backend chat proxy.
  // Returns the backend response; throws until the /api/chat route is added.
  send: function (message, history) {
    return api.post("/chat", { message: message, history: history || [] });
  },
};
