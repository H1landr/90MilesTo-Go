/* Small, dependency-free enhancements. The site is fully readable without JS. */
(function () {
  "use strict";

  // Source-list links leave the story in place; everything else stays in the tab.
  document.querySelectorAll(".sources-list a[href^='http']").forEach(function (link) {
    link.target = "_blank";
    link.rel = "noopener noreferrer";
  });


  // On narrow screens the primary nav scrolls sideways. Keep the active page visible.
  var navScroller = document.querySelector(".site-nav__inner");
  var activeNav = document.querySelector(".site-nav__link[aria-current='page']");
  if (navScroller && activeNav) {
    var centerActive = function () {
      var target = activeNav.offsetLeft - (navScroller.clientWidth - activeNav.offsetWidth) / 2;
      navScroller.scrollLeft = Math.max(0, target);
    };
    requestAnimationFrame(centerActive);
    window.addEventListener("resize", centerActive);
  }

  // A small, honest "link to this section" helper for readers sharing a point.
  document.querySelectorAll("main [id]").forEach(function (section) {
    if (section.matches(".skip-link-target")) return;
    section.style.scrollMarginTop = "72px";
  });
})();
