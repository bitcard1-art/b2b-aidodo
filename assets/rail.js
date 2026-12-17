/* AIDODO Global Trade — 좌측 테마 레일 ☰ 서랍 토글. 2026-12-17.
   데스크톱·모바일 구분 없이 레일은 기본 접힘이고, ☰ 로 열고 베일·✕·ESC·메뉴 클릭으로 닫힌다. */
(function () {
  "use strict";

  var body = document.body;
  var rail = document.getElementById("b2bRail");
  if (!rail) return;
  if (body.className.indexOf("has-rail") < 0) body.className = (body.className + " has-rail").trim();

  var toggles = Array.prototype.slice.call(document.querySelectorAll("[data-rail-open]"));
  var closers = Array.prototype.slice.call(document.querySelectorAll("[data-rail-close]"));
  var veil = document.querySelector(".rail-veil");

  function isOpen() { return body.classList.contains("rail-open"); }
  function sync() {
    toggles.forEach(function (b) { b.setAttribute("aria-expanded", isOpen() ? "true" : "false"); });
    if (veil) veil.hidden = !isOpen();
  }
  function open() {
    body.classList.add("rail-open");
    sync();
    var first = rail.querySelector(".rail-a[aria-current='page']") || rail.querySelector(".rail-a");
    if (first) { try { first.focus({ preventScroll: true }); } catch (e) {} }
  }
  function close() {
    body.classList.remove("rail-open");
    sync();
  }
  function toggle() { isOpen() ? close() : open(); }

  toggles.forEach(function (b) { b.addEventListener("click", toggle); });
  closers.forEach(function (b) { b.addEventListener("click", close); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && isOpen()) close();
  });
  /* 서랍에서 메뉴를 누르면 닫는다 — 같은 페이지 안 앵커(#pre-negotiation)도 포함.
     새 탭(target=_blank)으로 열리는 링크는 서랍을 닫지 않는다. */
  rail.addEventListener("click", function (e) {
    var a = e.target && e.target.closest ? e.target.closest("a") : null;
    if (!a) return;
    if (a.getAttribute("target") === "_blank") return;
    close();
  });
  /* 창을 넓히거나 좁혀도 접힘이 기본값이다 — 넓은 화면에서 자동으로 펴지 않는다. */
  sync();
})();
