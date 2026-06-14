/**
 * state.js — Tiny shared in-memory store (no framework).
 *
 * A minimal key/value store with change notifications, so pages can keep their
 * data in one place instead of scattered globals. Optional sessionStorage
 * persistence per key. Load after config.js.
 *
 * Usage:
 *   AppState.set("quotes", list);
 *   const q = AppState.get("quotes");
 *   const off = AppState.subscribe("quotes", render);   // call off() to stop
 */
window.AppState = (function () {
  var data = {};
  var subs = {};

  function get(key) {
    return data[key];
  }

  function set(key, value) {
    data[key] = value;
    (subs[key] || []).forEach(function (fn) {
      try {
        fn(value);
      } catch (e) {
        /* a subscriber error must not break others */
      }
    });
    return value;
  }

  function subscribe(key, fn) {
    (subs[key] = subs[key] || []).push(fn);
    return function unsubscribe() {
      subs[key] = (subs[key] || []).filter(function (f) {
        return f !== fn;
      });
    };
  }

  // Optional persistence helpers (sessionStorage, JSON-encoded).
  function persist(key) {
    try {
      sessionStorage.setItem("cm_state_" + key, JSON.stringify(data[key]));
    } catch (e) {}
  }
  function restore(key, fallback) {
    try {
      var raw = sessionStorage.getItem("cm_state_" + key);
      data[key] = raw ? JSON.parse(raw) : fallback;
    } catch (e) {
      data[key] = fallback;
    }
    return data[key];
  }

  return {
    get: get,
    set: set,
    subscribe: subscribe,
    persist: persist,
    restore: restore,
  };
})();
