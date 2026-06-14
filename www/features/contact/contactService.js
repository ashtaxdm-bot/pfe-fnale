/**
 * contactService.js — Owns all /api/contact/* communication.
 * Pages must call ContactService.*, never fetch() contact endpoints directly.
 * Depends on: api.js (window.api).
 */
window.ContactService = {
  send:         function (payload)      { return api.post("/contact", payload); },                       // {name,email,phone,message,wilaya}
  list:         function (status)       { return api.get("/contact" + (status ? "?status=" + encodeURIComponent(status) : "")); },
  updateStatus: function (id, status)   { return api.put("/contact/" + id + "/status", { status: status }); },
  reply:        function (id, reply)    { return api.put("/contact/" + id + "/reply", { reply: reply }); },
  remove:       function (id)           { return api.delete("/contact/" + id); },
  myReplies:    function (email)        { return api.get("/contact/my-replies?email=" + encodeURIComponent(email)); },
};
