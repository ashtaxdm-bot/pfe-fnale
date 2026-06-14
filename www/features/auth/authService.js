/**
 * authService.js — Owns all /api/auth/* communication.
 * Pages must call AuthService.*, never fetch() auth endpoints directly.
 * Depends on: api.js (window.api), auth.js (window.Auth) for session storage.
 */
window.AuthService = {
  // ── Public auth ──
  login:          function (email, password) { return api.post("/auth/login", { email: email, password: password }); },
  register:       function (payload)         { return api.post("/auth/register", payload); },
  me:             function ()                 { return api.get("/auth/me"); },
  forgotPassword: function (email, newPw)    { return api.post("/auth/forgot-password", { email: email, new_password: newPw }); },

  // ── Admin: user & agent management ──
  // NB: these are the CORRECT backend paths. ADMIN-dashboard.html currently
  // calls "/api/auth/approve/<id>" which does not exist (the real route is
  // "/api/auth/agents/<id>/approve") — migrate it to use these helpers.
  users:          function (role)            { return api.get("/auth/users" + (role ? "?role=" + encodeURIComponent(role) : "")); },
  pendingAgents:  function ()                { return api.get("/auth/agents/pending"); },
  approveAgent:   function (id)              { return api.put("/auth/agents/" + id + "/approve"); },
  rejectAgent:    function (id)              { return api.put("/auth/agents/" + id + "/reject"); },
  dashboardStats: function ()                { return api.get("/auth/dashboard-stats"); },
  agentStats:     function ()                { return api.get("/auth/agent-stats"); },

  // ── Session (delegates to the existing Auth module) ──
  logout:         function (redirectTo)      { if (window.Auth) Auth.logout(redirectTo); },
};
