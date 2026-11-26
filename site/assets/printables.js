(function () {
  "use strict";

  var storageKey = "trade-prep-printable:" + window.location.pathname;

  function readState() {
    try {
      var raw = window.localStorage.getItem(storageKey);
      return raw ? JSON.parse(raw) : {};
    } catch (error) {
      return {};
    }
  }

  function writeState(state) {
    try {
      window.localStorage.setItem(storageKey, JSON.stringify(state));
    } catch (error) {
      /* Storage may be unavailable in private mode or from a local file. */
    }
  }

  function initCheckboxes() {
    var boxes = Array.prototype.slice.call(document.querySelectorAll('input[type="checkbox"]'));
    if (!boxes.length) {
      return;
    }
    var state = readState();
    boxes.forEach(function (box, index) {
      var id = box.id || "box-" + index;
      if (!box.id) {
        box.id = id;
      }
      if (state[id]) {
        box.checked = true;
      }
      box.addEventListener("change", function () {
        var next = readState();
        if (box.checked) {
          next[id] = true;
        } else {
          delete next[id];
        }
        writeState(next);
      });
    });
  }

  function initButtons() {
    document.querySelectorAll("[data-print]").forEach(function (button) {
      button.addEventListener("click", function () {
        window.print();
      });
    });

    document.querySelectorAll("[data-clear]").forEach(function (button) {
      button.addEventListener("click", function () {
        var boxes = document.querySelectorAll('input[type="checkbox"]');
        boxes.forEach(function (box) {
          box.checked = false;
        });
        try {
          window.localStorage.removeItem(storageKey);
        } catch (error) {
          /* Ignore storage errors. */
        }
      });
    });
  }

  function initDates() {
    var nodes = document.querySelectorAll("[data-today]");
    if (!nodes.length) {
      return;
    }
    var today = new Date();
    var text = today.toLocaleDateString(undefined, {
      year: "numeric",
      month: "short",
      day: "numeric"
    });
    nodes.forEach(function (node) {
      node.textContent = text;
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", function () {
      initCheckboxes();
      initButtons();
      initDates();
    });
  } else {
    initCheckboxes();
    initButtons();
    initDates();
  }
})();
