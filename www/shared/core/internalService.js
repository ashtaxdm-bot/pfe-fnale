/**
 * internalService.js — Owns all /api/internal/* communication (staff messaging).
 * Pages must call InternalService.*, never fetch() these endpoints directly.
 * Depends on: api.js (window.api).
 */
window.InternalService = {
  messages:    function ()                  { return api.get("/internal/messages"); },
  send:        function (receiverId, text)  { return api.post("/internal/messages", { receiver_id: receiverId, content: text }); },
  markRead:    function (id)                { return api.put("/internal/messages/" + id + "/read"); },
  unreadCount: function ()                  { return api.get("/internal/unread-count"); },
  contacts:    function ()                  { return api.get("/internal/contacts"); },
};
