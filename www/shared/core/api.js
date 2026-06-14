/**
 * api.js — The single communication point with the backend.
 *
 * Every request goes through request(). It:
 *   - resolves the URL against CONFIG.API_BASE,
 *   - attaches the JWT from the existing Auth module (Auth.getToken()),
 *   - sends/parses JSON,
 *   - throws a real Error on HTTP failure OR on {success:false} bodies.
 *
 * Load order: config.js → auth.js → api.js → services/* → page code.
 *
 * Usage:
 *   await api.get("/quotes")                  -> GET  /api/quotes
 *   await api.post("/auth/login", {email})    -> POST /api/auth/login
 *   await api.put("/quotes/5/status", {...})  -> PUT  /api/quotes/5/status
 *   await api.delete("/quotes/5")             -> DELETE /api/quotes/5
 *   await api.request("/api/quotes", {method:"GET"})   // low-level (full path ok)
 */
(function () {
  function token() {
    if (window.Auth && typeof Auth.getToken === "function")
      return Auth.getToken();
    // Fallback if auth.js is not loaded on this page.
    return (
      localStorage.getItem("cm_token") || localStorage.getItem("token") || null
    );
  }

  // Resolve a path to a full request URL.
  //  - absolute http(s) URLs are left untouched
  //  - paths that already start with API_BASE ("/api/...") are left untouched
  //    (so existing call sites that pass "/api/quotes" don't get double-prefixed)
  //  - short paths ("/quotes") get API_BASE prepended -> "/api/quotes"
  function resolve(url) {
    var base = (window.CONFIG && CONFIG.API_BASE) || "/api";
    if (/^https?:\/\//i.test(url)) return url;
    if (url === base || url.indexOf(base + "/") === 0) return url;
    if (url.charAt(0) === "/") return base + url;
    return base + "/" + url;
  }

  async function request(url, method, body) {
    method = (method || "GET").toUpperCase();
    var opts = { method: method, headers: {} };

    var t = token();
    if (t) opts.headers["Authorization"] = "Bearer " + t;

    if (body !== null && body !== undefined && method !== "GET") {
      opts.headers["Content-Type"] = "application/json";
      // Accept either a raw object (we stringify) or an already-stringified body.
      opts.body = typeof body === "string" ? body : JSON.stringify(body);
    }

    var res = await fetch(resolve(url), opts);

    var ct = res.headers.get("content-type") || "";
    var data =
      ct.indexOf("application/json") !== -1
        ? await res.json().catch(function () {
            return {};
          })
        : {};

    if (!res.ok || data.success === false) {
      throw new Error(data.message || "Erreur " + res.status);
    }
    return data;
  }

  window.api = {
    request: function (url, opts) {
      opts = opts || {};
      return request(url, opts.method, opts.body != null ? opts.body : null);
    },
    get: function (u) {
      return request(u, "GET");
    },
    post: function (u, b) {
      return request(u, "POST", b);
    },
    put: function (u, b) {
      return request(u, "PUT", b);
    },
    delete: function (u, b) {
      return request(u, "DELETE", b);
    },
  };
})();
