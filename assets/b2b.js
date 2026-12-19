/* AIDODO Global Trade — shared script for the vertical pages.
   English is the source text in the HTML; the Korean dictionary comes from
   window.B2B_KO (per page) and the page metadata from window.B2B_META. */
(function () {
  "use strict";

  var KO = window.B2B_KO || {};
  var META = window.B2B_META || {};
  var INDUSTRY = META.industry || { en: "", ko: "" };
  var MAIL = META.mail || "godori@aidodo.kr";

  var EN = {};
  var ATTR = {};

  var nodes = Array.prototype.slice.call(document.querySelectorAll("[data-i18n]"));
  nodes.forEach(function (el) {
    EN[el.getAttribute("data-i18n")] = el.innerHTML;
  });

  var attrNodes = Array.prototype.slice.call(document.querySelectorAll("[data-i18n-ph]"));
  attrNodes.forEach(function (el) {
    ATTR[el.getAttribute("data-i18n-ph")] = el.getAttribute("placeholder") || "";
  });

  var rootEl = document.documentElement;
  var enTitle = rootEl.getAttribute("data-title-en") || document.title;
  var descEl = document.querySelector('meta[name="description"]');
  var enDesc = rootEl.getAttribute("data-desc-en") || (descEl ? descEl.getAttribute("content") : "");

  var current = "ko";
  /* 접수 API: 기본값은 Render 에 배포된 b2b-aidodo-api. 페이지에서 window.B2B_ENDPOINT 를
     먼저 선언하면 그 값이 우선한다(스테이징 등). */
  var ENDPOINT = window.B2B_ENDPOINT || "https://api.aidodo.kr/api/rfq";
  var result = document.getElementById("result");
  var summaryEl = document.getElementById("summary");
  var mailBtn = document.getElementById("mailBtn");
  var lastData = null;

  function apply(lang) {
    current = lang;
    var dict = lang === "ko" ? KO : EN;
    nodes.forEach(function (el) {
      var k = el.getAttribute("data-i18n");
      var v = Object.prototype.hasOwnProperty.call(dict, k) ? dict[k] : EN[k];
      if (typeof v === "string") el.innerHTML = v;
    });
    attrNodes.forEach(function (el) {
      var k = el.getAttribute("data-i18n-ph");
      var v = lang === "ko" && Object.prototype.hasOwnProperty.call(KO, k) ? KO[k] : ATTR[k];
      if (typeof v === "string") el.setAttribute("placeholder", v);
    });
    document.documentElement.setAttribute("lang", lang);
    document.title = lang === "ko" && KO.metaTitle ? KO.metaTitle : enTitle;
    if (descEl) descEl.setAttribute("content", lang === "ko" && KO.metaDesc ? KO.metaDesc : enDesc);
    var langSel = document.querySelector("[data-lang-select]");
    if (langSel) langSel.value = lang;
    var langCode = document.querySelector("[data-lang-code]");
    if (langCode) langCode.textContent = lang.toUpperCase();
    /* EN/KO 토글 버튼의 눌림 상태를 실제 언어와 맞춘다. */
    if (langBtns) langBtns.forEach(function (b) {
      b.setAttribute("aria-pressed", b.getAttribute("data-lang") === lang ? "true" : "false");
    });
    try { localStorage.setItem("aidodo-b2b-lang", lang); } catch (e) {}
    if (result && !result.hidden && lastData) renderSummary(lastData);
  }

  var langSelect = document.querySelector("[data-lang-select]");
  if (langSelect) langSelect.addEventListener("change", function () { apply(langSelect.value); });

  /* EN / KO 버튼 — 2026-12-17: 버튼에 클릭 핸들러가 없어 EN 을 눌러도 한국어가 그대로
     남아 있던 문제(반도체 전용관 등 7개 업종관·이용안내)를 고친다. */
  var langBtns = Array.prototype.slice.call(document.querySelectorAll(".lang-btn[data-lang]"));
  langBtns.forEach(function (b) {
    b.addEventListener("click", function () { apply(b.getAttribute("data-lang")); });
  });

  /* 언어 결정: ?lang= → #ko/#en → 저장된 선택 → 브라우저 언어
     (한국어 브라우저는 한국어, 그 밖의 브라우저는 영어 — 해외 바이어가 기본 화면에서
      곧바로 영어를 보도록 한다. T08 의 '한국 기본'은 한국어 사용자에게 그대로 유지된다.) */
  var stored = null;
  try { stored = localStorage.getItem("aidodo-b2b-lang"); } catch (e) {}
  var qLang = "";
  try { qLang = String(new URLSearchParams(location.search).get("lang") || "").toLowerCase(); } catch (e) {}
  var hashLang = /^#(ko|en)$/.test(location.hash) ? location.hash.slice(1) : "";
  var navLang = "";
  try { navLang = String((navigator.languages && navigator.languages[0]) || navigator.language || "").toLowerCase(); } catch (e) {}
  /* 기본 언어는 한국어 — ?lang= → #ko/#en → 저장된 선택 → 한국어.
     다른 사이트(trade·kamf·bpo)와 같이 명시적 선택이 없으면 KO 로 연다(브라우저 언어로 EN 을 기본으로 열던 것 정정). */
  var initial = (qLang === "ko" || qLang === "en") ? qLang
              : hashLang ? hashLang
              : (stored === "ko" || stored === "en") ? stored
              : "ko";
  apply(initial);
  /* 같은 문서에서 #ko/#en 으로 들어오는 경우에도 언어를 맞춘다. */
  window.addEventListener("hashchange", function () {
    if (/^#(ko|en)$/.test(location.hash)) apply(location.hash.slice(1));
  });

  /* ---------- inquiry form ---------- */
  var form = document.getElementById("rfqForm");
  var errEl = document.getElementById("formErr");
  var copyBtn = document.getElementById("copyBtn");

  function t(key, fallback) { return current === "ko" && KO[key] ? KO[key] : fallback; }
  function pad(n) { return n < 10 ? "0" + n : "" + n; }

  function stamp() {
    var d = new Date();
    var off = -d.getTimezoneOffset() / 60;
    var zone = "UTC" + (off >= 0 ? "+" : "") + off;
    return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate()) + " " +
           pad(d.getHours()) + ":" + pad(d.getMinutes()) + " (" + zone + ")";
  }

  function collect() {
    var roleEl = form.querySelector('input[name="role"]:checked');
    var catSel = document.getElementById("f_category");
    return {
      role: roleEl ? roleEl.value : "",
      company: document.getElementById("f_company").value.trim(),
      name: document.getElementById("f_name").value.trim(),
      email: document.getElementById("f_email").value.trim(),
      market: document.getElementById("f_market").value.trim(),
      category: catSel && catSel.value ? catSel.options[catSel.selectedIndex].text : "",
      quantity: document.getElementById("f_qty").value.trim(),
      message: document.getElementById("f_message").value.trim(),
      vertical: INDUSTRY.en || "",
      source: location.pathname,
      lang: current,
      at: stamp()
    };
  }

  function renderSummary(d) {
    var ko = current === "ko";
    var roleLabel = (d.role === "Manufacturer / supplier" || d.role === "Korean manufacturer")
      ? (ko ? "제조사 / 공급사" : "Manufacturer / supplier")
      : (ko ? "글로벌 바이어 / 수입사" : "Global buyer");
    var vertical = ko ? INDUSTRY.ko : INDUSTRY.en;
    var lines = [];
    lines.push(ko ? "AIDODO GLOBAL TRADE — 소싱 문의" : "AIDODO GLOBAL TRADE — SOURCING INQUIRY");
    lines.push("------------------------------------------");
    lines.push((ko ? "접수 시각  : " : "Received   : ") + d.at);
    lines.push((ko ? "문의 주체  : " : "Role       : ") + roleLabel);
    lines.push((ko ? "회사명     : " : "Company    : ") + d.company);
    if (d.name) lines.push((ko ? "담당자     : " : "Contact    : ") + d.name);
    lines.push((ko ? "이메일     : " : "Email      : ") + d.email);
    if (d.market) lines.push((ko ? "목표 시장  : " : "Market     : ") + d.market);
    lines.push((ko ? "업종       : " : "Vertical   : ") + vertical);
    if (d.category) lines.push((ko ? "카테고리   : " : "Category   : ") + d.category);
    if (d.quantity) lines.push((ko ? "예상 수량  : " : "Quantity   : ") + d.quantity);
    if (d.message) {
      lines.push("");
      lines.push(ko ? "요청 내용:" : "Message:");
      lines.push(d.message);
    }
    lines.push("");
    lines.push("------------------------------------------");
    lines.push(ko ? "출처: b2b.aidodo.kr · 가견적 안내: 제조사 확정 단가표 전에는 가격을 확정하지 않습니다."
                  : "Source: b2b.aidodo.kr · Note: no price is confirmed before the manufacturer's price snapshot.");
    summaryEl.textContent = lines.join("\n");

    var subject = "[B2B Inquiry] " + d.company + (d.market ? " · " + d.market : "") + " · " + vertical;
    mailBtn.setAttribute("href", "mailto:" + MAIL + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(summaryEl.textContent));
  }

  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      errEl.textContent = "";
      var d = collect();
      var emailOk = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(d.email);
      var bad = [];
      if (!d.company) bad.push("f_company");
      if (!d.email || !emailOk) bad.push("f_email");
      var consentEl = document.getElementById("f_consent");
      if (consentEl && !consentEl.checked) bad.push("f_consent");

      if (bad.length) {
        bad.forEach(function (id) {
          var el = document.getElementById(id);
          if (el) el.setAttribute("aria-invalid", "true");
        });
        errEl.textContent = (consentEl && !consentEl.checked)
          ? t("consentErr", "Please agree to the collection and use of your personal information.")
          : (!d.email || !emailOk
              ? t("errEmail", "Please check the email address.")
              : t("errRequired", "Company and email are required."));
        result.hidden = true;
        lastData = null;
        var first = document.getElementById(bad[0]);
        if (first) first.focus();
        return;
      }
      ["f_company", "f_email", "f_consent"].forEach(function (id) {
        var el = document.getElementById(id);
        if (el) el.removeAttribute("aria-invalid");
      });

      lastData = d;
      renderSummary(d);
      result.hidden = false;

      /* 접수 API 로 전송 (실패해도 화면의 요약·메일 버튼은 그대로 쓸 수 있다) */
      if (ENDPOINT) {
        try {
          fetch(ENDPOINT, {
            method: "POST",
            credentials: "include", /* .aidodo.kr SSO 쿠키 → 로그인 회원이면 member_id 로 귀속 */
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(Object.assign({ site: "b2b" }, d))
          }).catch(function () {});
        } catch (err) {}
      }

      result.scrollIntoView({ behavior: "smooth", block: "nearest" });
    });
  }

  if (copyBtn) {
    copyBtn.addEventListener("click", function () {
      var text = summaryEl.textContent || "";
      var done = function () {
        var original = copyBtn.textContent;
        copyBtn.textContent = t("copied", "Copied");
        setTimeout(function () { copyBtn.textContent = original; }, 1600);
      };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(done, function () { fallbackCopy(text, done); });
      } else {
        fallbackCopy(text, done);
      }
    });
  }

  function fallbackCopy(text, done) {
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand("copy"); done(); } catch (e) {}
    document.body.removeChild(ta);
  }

  var yr = document.getElementById("yr");
  if (yr) yr.textContent = String(new Date().getFullYear());
})();
