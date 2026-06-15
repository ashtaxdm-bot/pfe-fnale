/**
 * auth.js — Système d'authentification centralisé Chalet Mobile
 * Gère : session, login, logout, protection des pages, affichage navbar
 */

const Auth = (function () {
  const KEYS = { token: "cm_token", user: "cm_user" };

  // ── Central route map (absolute paths — feature-based structure) ──
  const ROUTES = {
    home: "/index.html",
    login: "/features/auth/login.html",
    register: "/features/auth/register.html",
    quote: "/features/quote/simulate-quote.html",
    tracking: "/features/client-tracking/suivi-client.html",
    agent: "/features/agent/AGENT.html",
    admin: "/features/admin/ADMIN-dashboard.html",
    models: "/features/model/models-gallery.html",
  };

  // Page basenames requiring login. Detection uses pathname.split('/').pop(),
  // so basenames keep working after the move into feature subfolders.
  const PROTECTED = new Set([
    "suivi-client.html",
    "simulate-quote.html",
    "AGENT.html",
    "ADMIN-dashboard.html",
  ]);

  // ── Lire la session ──────────────────────────────────────
  function getToken() {
    return (
      localStorage.getItem(KEYS.token) ||
      sessionStorage.getItem(KEYS.token) ||
      null
    );
  }

  function getUser() {
    try {
      const raw =
        localStorage.getItem(KEYS.user) || sessionStorage.getItem(KEYS.user);
      return raw ? JSON.parse(raw) : null;
    } catch (e) {
      return null;
    }
  }

  function isLoggedIn() {
    return !!getToken() && !!getUser();
  }

  function getRole() {
    const u = getUser();
    return u ? u.role || "client" : null;
  }

  // ── Sauvegarder la session ───────────────────────────────
  function saveSession(token, user, remember) {
    const storage = remember ? localStorage : sessionStorage;
    storage.setItem(KEYS.token, token);
    storage.setItem(KEYS.user, JSON.stringify(user));
    // Always keep in localStorage for cross-tab sync
    localStorage.setItem(KEYS.token, token);
    localStorage.setItem(KEYS.user, JSON.stringify(user));
    // Broadcast login to other tabs
    _broadcast("login", { user });
  }

  // ── Déconnexion ──────────────────────────────────────────
  function logout(redirectTo) {
    localStorage.removeItem(KEYS.token);
    localStorage.removeItem(KEYS.user);
    sessionStorage.removeItem(KEYS.token);
    sessionStorage.removeItem(KEYS.user);
    _broadcast("logout", {});
    const dest = redirectTo || ROUTES.login;
    if (window.location.href.indexOf(dest) === -1) {
      window.location.href = dest;
    }
  }

  // ── Protection de page ───────────────────────────────────
  // roles: string ou array, ex: 'admin' ou ['admin','agent']
  function requireAuth(roles) {
    if (!isLoggedIn()) {
      // Save intended destination
      sessionStorage.setItem("cm_redirect_after_login", window.location.href);
      window.location.href = ROUTES.login;
      return false;
    }
    if (roles) {
      const allowed = Array.isArray(roles) ? roles : [roles];
      if (!allowed.includes(getRole())) {
        window.location.href = ROUTES.home;
        return false;
      }
    }
    return true;
  }

  // ── Redirection après login ──────────────────────────────
  function redirectAfterLogin(role) {
    // Check if there was an intended destination
    const intended = sessionStorage.getItem("cm_redirect_after_login");
    sessionStorage.removeItem("cm_redirect_after_login");

    if (intended && intended.indexOf("login.html") === -1) {
      window.location.href = intended;
      return;
    }

    // Default redirect by role
    const routes = {
      admin: ROUTES.admin,
      agent: ROUTES.agent,
      client: ROUTES.home,
    };
    window.location.href = routes[role] || ROUTES.home;
  }

  // ── Mettre à jour la navbar ──────────────────────────────
  function updateNavbar() {
    const user = getUser();
    const loggedIn = isLoggedIn();
    const role = getRole();

    // Elements that exist in different pages
    const loginBtns = document.querySelectorAll(
      ".auth-login-btn, #navLoginBtn, #btnLogin",
    );
    const logoutBtns = document.querySelectorAll(
      ".auth-logout-btn, #navLogoutBtn, #btnLogout",
    );
    const userDisplays = document.querySelectorAll(
      ".auth-user-display, #navUserDisplay, #navUser",
    );
    const protectedLinks = document.querySelectorAll("[data-auth-required]");
    const adminLinks = document.querySelectorAll('[data-role="admin"]');
    const agentLinks = document.querySelectorAll('[data-role="agent"]');
    const clientLinks = document.querySelectorAll('[data-role="client"]');

    if (loggedIn && user) {
      // Show logout, hide login
      loginBtns.forEach((el) => (el.style.display = "none"));
      logoutBtns.forEach((el) => (el.style.display = ""));
      userDisplays.forEach((el) => {
        el.style.display = "";
        const nameEl = el.querySelector(".auth-user-name");
        const avatarEl = el.querySelector(".auth-user-avatar");
        if (nameEl)
          nameEl.textContent = (user.full_name || user.email || "").split(
            " ",
          )[0];
        if (avatarEl) {
          const initials = (user.full_name ||
            user.email ||
            "U")[0].toUpperCase();
          avatarEl.textContent = initials;
        }
      });
      // Role-based visibility
      adminLinks.forEach(
        (el) => (el.style.display = role === "admin" ? "" : "none"),
      );
      agentLinks.forEach(
        (el) => (el.style.display = role === "agent" ? "" : "none"),
      );
      clientLinks.forEach(
        (el) => (el.style.display = role === "client" ? "" : "none"),
      );
    } else {
      // Show login, hide logout and user
      loginBtns.forEach((el) => (el.style.display = ""));
      logoutBtns.forEach((el) => (el.style.display = "none"));
      userDisplays.forEach((el) => (el.style.display = "none"));
      adminLinks.forEach((el) => (el.style.display = "none"));
      agentLinks.forEach((el) => (el.style.display = "none"));
    }

    // Protected links redirect to login if not logged in
    protectedLinks.forEach((el) => {
      el.addEventListener("click", function (e) {
        if (!isLoggedIn()) {
          e.preventDefault();
          sessionStorage.setItem("cm_redirect_after_login", el.href || "");
          window.location.href = ROUTES.login;
        }
      });
    });
  }

  // ── BroadcastChannel — sync entre onglets ────────────────
  let _bc = null;
  try {
    _bc = new BroadcastChannel("cm_auth");
  } catch (e) {}

  function _broadcast(type, data) {
    if (_bc) _bc.postMessage({ type, data, ts: Date.now() });
  }

  if (_bc) {
    _bc.onmessage = function (e) {
      const msg = e.data;
      if (!msg) return;
      if (msg.type === "logout") {
        // Another tab logged out — clean up and reload if needed
        localStorage.removeItem(KEYS.token);
        localStorage.removeItem(KEYS.user);
        sessionStorage.removeItem(KEYS.token);
        sessionStorage.removeItem(KEYS.user);
        // If on protected page, redirect
        const page = window.location.pathname.split("/").pop();
        if (PROTECTED.has(page)) {
          window.location.href = ROUTES.login;
        } else {
          updateNavbar();
        }
      }
      if (msg.type === "login") {
        updateNavbar();
      }
    };
  }

  // Storage event fallback (same browser, different tab)
  window.addEventListener("storage", function (e) {
    if (e.key === KEYS.token || e.key === KEYS.user) {
      updateNavbar();
      const page = window.location.pathname.split("/").pop();
      if (!e.newValue && PROTECTED.has(page)) {
        window.location.href = ROUTES.login;
      }
    }
  });

  // ── API publique ──────────────────────────────────────────
  return {
    getToken,
    getUser,
    isLoggedIn,
    getRole,
    saveSession,
    logout,
    requireAuth,
    redirectAfterLogin,
    updateNavbar,
  };
})();

// Exposer le module sur window pour les autres scripts (chatbot, api.js, include.js).
// Un `const` global n'est PAS attaché à window — sans ça, window.Auth est undefined.
window.Auth = Auth;

// Auto-update navbar on load
document.addEventListener("DOMContentLoaded", function () {
  Auth.updateNavbar();
});
