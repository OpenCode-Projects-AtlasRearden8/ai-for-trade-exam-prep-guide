(function () {
  "use strict";

  function initNav() {
    var toggle = document.querySelector(".nav-toggle");
    var nav = document.getElementById("site-nav");
    if (!toggle || !nav) {
      return;
    }
    toggle.addEventListener("click", function () {
      var open = toggle.getAttribute("aria-expanded") === "true";
      toggle.setAttribute("aria-expanded", String(!open));
      nav.classList.toggle("is-open", !open);
    });
    nav.addEventListener("click", function (event) {
      if (event.target.tagName === "A") {
        toggle.setAttribute("aria-expanded", "false");
        nav.classList.remove("is-open");
      }
    });
  }

  function initFilter() {
    var input = document.getElementById("chapter-filter");
    var grid = document.getElementById("chapter-grid");
    var status = document.getElementById("filter-status");
    if (!input || !grid) {
      return;
    }
    var cards = Array.prototype.slice.call(grid.querySelectorAll(".chapter-card"));
    var baseLabel = cards.length + " chapters";

    function update() {
      var query = input.value.trim().toLowerCase();
      var visible = 0;
      cards.forEach(function (card) {
        var haystack = (card.getAttribute("data-search") || card.textContent || "").toLowerCase();
        var match = !query || haystack.indexOf(query) !== -1;
        card.hidden = !match;
        if (match) {
          visible += 1;
        }
      });
      if (status) {
        if (!query) {
          status.textContent = baseLabel + ". Type to filter.";
        } else if (visible === 0) {
          status.textContent = "No chapters match \"" + input.value.trim() + "\". Try a broader word.";
        } else {
          status.textContent = visible + " of " + cards.length + " chapters match \"" + input.value.trim() + "\".";
        }
      }
    }

    input.addEventListener("input", update);
    input.addEventListener("keydown", function (event) {
      if (event.key === "Escape") {
        input.value = "";
        update();
      }
    });
    update();
  }

  function initYear() {
    var nodes = document.querySelectorAll("[data-current-year]");
    nodes.forEach(function (node) {
      node.textContent = String(new Date().getFullYear());
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", function () {
      initNav();
      initFilter();
      initYear();
    });
  } else {
    initNav();
    initFilter();
    initYear();
  }
})();
