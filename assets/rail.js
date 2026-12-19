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
  /* ---------- language ----------
     2026-12-18: 서랍 라벨은 CSS(html[lang="en"] .rail-ko)가 영어/한국어를 고르지만,
     화면 낭독기가 읽는 aria-label · title 은 텍스트가 아니라 직접 바꿔 줘야 한다.
     b2b.js · pickle.js 와 같이 html[lang] 을 지켜보다가 바뀌면 다시 맞춘다. */
  function lang() {
    var l = document.documentElement.getAttribute("lang") || "ko";
    return l.indexOf("en") === 0 ? "en" : "ko";
  }
  function T(ko, en) { return lang() === "ko" ? ko : en; }
  function syncLangLabels() {
    if (rail) rail.setAttribute("aria-label", T("B2B 메뉴", "B2B menu"));
    toggles.forEach(function (b) { b.setAttribute("aria-label", T("메뉴 열기", "Open menu")); });
    closers.forEach(function (b) {
      if (b.className && String(b.className).indexOf("rail-x") >= 0) b.setAttribute("aria-label", T("닫기", "Close"));
    });
    var dd = document.querySelector(".lang-dd");
    if (dd) dd.setAttribute("title", T("언어 선택", "Language"));
    var ddSel = document.querySelector("[data-lang-select]");
    if (ddSel) ddSel.setAttribute("aria-label", T("언어 선택", "Language"));
    if (typeof applyAccountLinks === "function") applyAccountLinks();
  }
  try {
    new MutationObserver(syncLangLabels).observe(document.documentElement,
      { attributes: true, attributeFilter: ["lang"] });
  } catch (e) {}
  document.addEventListener("b2b:lang", syncLangLabels);

  /* ---------- 계정 링크 — 로그인 전 "로그인" / 로그인 후 "B2B MY" ----------
     정적 HTML 의 <a data-b2b-acc href=".../account/?site=b2b&next=..."> 를 공통 계정 위젯의
     세션 상태(aidodo:account 이벤트·/v1/account/session probe)에 맞춰 바꾼다. */
  var ACCOUNT_LOGIN = "https://cloud.aidodo.kr/account/?site=b2b&next=" + encodeURIComponent(location.origin + "/my/");
  var ACCOUNT_MY = "https://cloud.aidodo.kr/account/?site=b2b&stay=1";
  var accMember = false;
  function applyAccountLinks() {
    var l = lang();
    var links = document.querySelectorAll("[data-b2b-acc]");
    for (var i = 0; i < links.length; i++) {
      var a = links[i];
      a.setAttribute("href", accMember ? ACCOUNT_MY : ACCOUNT_LOGIN);
      var ko = a.querySelector("[data-b2b-acc-ko]");
      var en = a.querySelector("[data-b2b-acc-en]");
      if (ko && en) {
        ko.textContent = accMember ? "B2B MY" : "로그인";
        en.textContent = accMember ? "B2B MY" : "Log in";
      } else {
        a.textContent = accMember ? "B2B MY" : (l === "en" ? "Log in" : "로그인");
      }
    }
  }
  document.addEventListener("aidodo:account", function (e) {
    accMember = !!(e && e.detail && e.detail.status === "member");
    applyAccountLinks();
  });
  try {
    fetch("https://api.aidodo.kr/v1/account/session?probe=1", { credentials: "include", cache: "no-store" })
      .then(function (r) { return r.ok ? r.json() : null; })
      .then(function (d) { if (d && typeof d.authenticated === "boolean") { accMember = !!d.authenticated; applyAccountLinks(); } })
      .catch(function () {});
  } catch (e) {}
  syncLangLabels();

  /* 창을 넓히거나 좁혀도 접힘이 기본값이다 — 넓은 화면에서 자동으로 펴지 않는다. */
  sync();
})();
