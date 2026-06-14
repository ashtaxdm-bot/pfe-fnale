/**
 * include.js — Minimal HTML partial loader (no framework, no build).
 *
 * Lets pages share one navbar/footer instead of copy-pasting markup.
 * Mark a placeholder element:
 *     <div data-include="partials/navbar.html"></div>
 * and include this script. On DOMContentLoaded each placeholder is replaced by
 * the fetched HTML. After injection, Auth.updateNavbar() runs so the shared
 * navbar reflects the logged-in state.
 *
 * NOTE: fetch() needs an HTTP origin — works when served by Flask, not file://.
 * This file is part of the shared layer (see WWW_ARCHITECTURE.md) and is safe to
 * load even on pages that have no [data-include] elements (it does nothing then).
 */
(function () {
  async function injectAll() {
    var nodes = document.querySelectorAll("[data-include]");
    for (var i = 0; i < nodes.length; i++) {
      var el = nodes[i];
      var url = el.getAttribute("data-include");
      try {
        var html = await fetch(url).then(function (r) {
          if (!r.ok) throw new Error("include " + url + " -> " + r.status);
          return r.text();
        });
        el.outerHTML = html;
      } catch (e) {
        if (window.console) console.warn("[include] " + e.message);
      }
    }
    if (window.Auth && typeof Auth.updateNavbar === "function")
      Auth.updateNavbar();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", injectAll);
  } else {
    injectAll();
  }
})();
