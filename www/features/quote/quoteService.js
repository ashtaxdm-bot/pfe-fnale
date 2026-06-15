/**
 * quoteService.js — Owns all /api/quotes/* communication.
 * Pages must call QuoteService.*, never fetch() quote endpoints directly.
 * Depends on: api.js (window.api).
 */
(function () {
  function qs(params) {
    if (!params) return "";
    var parts = [];
    Object.keys(params).forEach(function (k) {
      var v = params[k];
      if (v !== undefined && v !== null && v !== "") {
        parts.push(encodeURIComponent(k) + "=" + encodeURIComponent(v));
      }
    });
    return parts.length ? "?" + parts.join("&") : "";
  }

  window.QuoteService = {
    list: function (params) {
      return api.get("/quotes" + qs(params));
    }, // {status, wilaya}
    get: function (id) {
      return api.get("/quotes/" + id);
    },
    create: function (payload) {
      return api.post("/quotes/submit", payload);
    },
    update: function (id, payload) {
      return api.put("/quotes/" + id + "/update", payload);
    },

    updateStatus: function (id, status) {
      return api.put("/quotes/" + id + "/status", { status: status });
    },
    updateNote: function (id, note) {
      return api.put("/quotes/" + id + "/note", { agent_note: note });
    },

    demanderVisite: function (id, data) {
      return api.put("/quotes/" + id + "/demander-visite", data);
    },
    confirmerVisite: function (id, data) {
      return api.put("/quotes/" + id + "/confirmer-visite", data);
    },

    construction: function (id, data) {
      return api.put("/quotes/" + id + "/construction", data);
    },
    facture: function (id, data) {
      return api.put("/quotes/" + id + "/facture", data);
    },

    addVersement: function (id, data) {
      return api.post("/quotes/" + id + "/versement", data);
    },
    deleteVersement: function (id, index) {
      return api.delete("/quotes/" + id + "/versement/" + index);
    },

    assign: function (id, agentId) {
      return api.put("/quotes/" + id + "/assign", { agent_id: agentId });
    },
    remove: function (id) {
      return api.delete("/quotes/" + id);
    },

    clientMessage: function (email, message) {
      return api.post("/quotes/client-message", {
        email: email,
        message: message,
      });
    },
  };
})();
