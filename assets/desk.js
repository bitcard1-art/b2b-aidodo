/* AIDODO B2B — 내 B2B MY (공급 + 바이어 통합 데스크)
   정적 페이지 + /v1/desk/b2b/supplier · /v1/desk/b2b/buyer API

   한 기업이 같은 메뉴(내 B2B MY) 안에서
     · 공급(판매) — 내 단가표(SKU·MOQ·내부 하한가) · 내 업종 바이어 RFQ · 견적 제출·수주 상태
     · 바이어(구매) — 내 견적 요청(RFQ) · 진행 상태 · 공개 단가 밴드 · 샘플·선적
   을 모두 조회한다. /supplier/ · /buyer/ 로 들어와도 같은 통합 데스크가 열리고
   해당 섹션(data-desk-default)이 기본 선택된다.
   · 로그인(SSO 쿠키 aidodo_sid)이 없으면 로그인 안내
   · 역할이 없으면(403 role_not_permitted) 그 자리에서 역할 추가
   · 서버가 자르는 경계를 화면도 그대로 보여 준다(공급사=내 하한가 포함 / 바이어=하한가 없음) */
(function () {
  "use strict";
  var API = String(window.AIDODO_API_BASE || "https://api.aidodo.kr").replace(/\/+$/, "");
  var ACCOUNT = "https://cloud.aidodo.kr/account/";
  var LANG_KEY = "aidodo-b2b-lang";
  var TABS = ["overview", "supply", "buy"];

  function normLang(v) {
    var s = String(v || "").toLowerCase();
    if (s.indexOf("en") === 0) return "en";
    return "ko";
  }
  function queryLang() {
    try { return normLang(new URLSearchParams(location.search).get("lang")); } catch (e) { return ""; }
  }
  function sectionFromUrl() {
    try {
      var q = String(new URLSearchParams(location.search).get("section") || "").toLowerCase();
      if (q === "supplier" || q === "supply" || q === "sell") return "supply";
      if (q === "buyer" || q === "buy" || q === "purchase") return "buy";
      if (TABS.indexOf(q) > -1) return q;
      var h = String(location.hash || "").replace(/^#/, "").toLowerCase();
      if (h === "supplier" || h === "supply") return "supply";
      if (h === "buyer" || h === "buy") return "buy";
      if (TABS.indexOf(h) > -1) return h;
    } catch (e) { /* noop */ }
    return "";
  }
  var lang = queryLang() || normLang(localStorage.getItem(LANG_KEY) || document.documentElement.getAttribute("lang"));
  var DEFAULT_SECTION = document.body.getAttribute("data-desk-default") || "";
  if (DEFAULT_SECTION === "supplier") DEFAULT_SECTION = "supply";
  if (DEFAULT_SECTION === "buyer") DEFAULT_SECTION = "buy";
  if (TABS.indexOf(DEFAULT_SECTION) < 0) DEFAULT_SECTION = "";

  var T = {
    ko: {
      title: "내 B2B MY",
      sub: "한 계정으로 공급(판매·단가표·견적 제출·수주)과 바이어(구매·견적 요청·견적 수신·발주)를 한 화면에서 함께 봅니다.",
      chipBoth: "공급 + 바이어 통합",
      preview: "관리자 미리보기",
      reload: "새로고침",
      back: "B2B 홈",
      account: "계정",
      loading: "내 B2B MY를 여는 중…",
      loginTitle: "로그인이 필요합니다",
      loginBody: "AIDODO 통합 계정으로 로그인하면 내 B2B MY(공급+바이어 통합)가 열립니다. 로그인 후 이 화면으로 바로 돌아옵니다.",
      loginBtn: "로그인하고 내 B2B MY 열기",
      roleTitle: "이 계정에는 {role} 역할이 없습니다",
      roleBody: "한 계정에 역할을 더하면 같은 B2B MY 안에서 {role} 화면이 열립니다. 지금 추가하면 이 화면으로 바로 돌아옵니다.",
      roleBtn: "{role} 역할 추가하기",
      roleBothBtn: "공급사 + 바이어 역할 함께 추가하기",
      roleAdded: "역할을 추가했습니다. 데스크를 여는 중…",
      roleAddFail: "역할을 추가하지 못했습니다",
      errTitle: "데스크를 불러오지 못했습니다",
      errBody: "잠시 뒤 새로고침해 주세요. 계속되면 문의해 주십시오.",
      loadFail: "불러오지 못했습니다",
      tabOverview: "통합 현황", tabSupply: "공급 · 판매", tabBuy: "바이어 · 구매",
      tabOverviewSub: "공급과 바이어를 한 눈에", tabSupplySub: "내 단가표·바이어 RFQ·견적·수주", tabBuySub: "내 견적 요청·견적 수신·발주",
      sideSupply: "공급 · 판매", sideSupplySub: "내 제품·MOQ·내부 하한가, 내 업종 바이어 RFQ, 견적 제출·수주 상태",
      sideBuy: "바이어 · 구매", sideBuySub: "내 견적 요청(RFQ), 견적 수신·진행 상태, 공개 단가 밴드, 샘플·선적",
      openSupply: "공급 화면 열기 →", openBuy: "바이어 화면 열기 →",
      kOffers: "내 단가표", kOffersS: "등록된 SKU",
      kRfqs: "맞는 바이어 RFQ", kRfqsS: "내 업종 기준",
      kNew: "새 RFQ", kNewS: "아직 응답 전",
      kPending: "응답 검토", kPendingS: "1차 검토 중",
      offers: "내 단가표 (내부 하한가 포함)",
      offersNote: "하한가·목표마진은 공급사에게만 표시됩니다",
      thSku: "SKU", thItem: "제품", thMoq: "MOQ", thFob: "공개 단가(FOB)", thFloor: "내부 하한가", thLead: "리드타임", thNote: "비고",
      thAlias: "바이어", thMarket: "시장", thCat: "카테고리", thQty: "수량", thWhen: "접수", thStatus: "상태", thMsg: "문의 내용",
      rfqs: "나에게 맞는 바이어 RFQ", rfqsNote: "연락처는 응답 전까지 공개되지 않습니다",
      rfqRespond: "견적 제출·수주 응답은 b2b 데스크 담당자가 연결합니다.",
      goStatus: "진행조회·문서함 →",
      noOffers: "아직 등록된 단가표가 없습니다",
      noOffersB: "단가표를 등록하면 이 화면에 SKU·MOQ·하한가가 나오고, 그 업종의 바이어 RFQ 가 매칭됩니다.",
      registerOffer: "공급 단가표 등록 문의 →",
      noRfqs: "지금은 맞는 RFQ 가 없습니다",
      noRfqsB: "새 바이어 요청이 내 업종으로 들어오면 여기에 쌓입니다.",
      masked: "연락처 비공개",
      hasMsg: "내용 있음",
      kMyRfqs: "내 견적 요청", kMyRfqsS: "내가 접수한 RFQ",
      kQuoted: "회신 받은 견적", kQuotedS: "견적·성사",
      kSamples: "샘플", kSamplesS: "요청·발송",
      kShips: "선적", kShipsS: "추적 중",
      myRfqs: "내 견적 요청 (구매 RFQ)", myRfqsNote: "내가 접수한 요청만 보입니다",
      noMyRfqs: "아직 접수한 요청이 없습니다",
      noMyRfqsB: "B2B 홈에서 견적 요청을 보내면 여기에 진행 상태가 쌓입니다. 영업일 기준 1일 안에 1차 검토 결과를 드립니다.",
      goInquiry: "새 견적 요청(RFQ) 보내기 →",
      samples: "샘플", ships: "선적 추적",
      emptySamples: "진행 중인 샘플이 없습니다",
      emptySamplesB: "견적이 확정되면 샘플 요청·발송 상태가 여기에 표시됩니다.",
      emptyShips: "선적이 없습니다",
      emptyShipsB: "PI 가 발행되고 선적이 시작되면 컨테이너·선박 정보가 여기에 표시됩니다.",
      offersPublic: "공개 단가 밴드", offersPublicNote: "MOQ 와 구간 최저가만 — 공급사 하한가·마진은 표시되지 않습니다",
      thFrom: "최저가", thTiers: "구간",
      visible: "이 역할이 보는 것", hidden: "이 역할이 볼 수 없는 것",
      updated: "기준",
      staged: "1차 검토", quoted: "견적 회신", won: "성사", closed: "종료", spam: "스팸", screening: "검토 중", new: "접수",
      unit: "개",
      flowTitle: "진행 상태 한눈에",
      flowNote: "공급 측 매칭 RFQ 와 바이어 측 내 견적 요청의 상태를 함께 모았습니다.",
      flowEmpty: "아직 진행 중인 항목이 없습니다.",
      quickTitle: "바로가기",
      deskLink: "b2b.aidodo.kr 내 B2B MY ↗",
      supplyRegLink: "공급(제조사·수출사) 문의 →",
      buyerRfqLink: "바이어 견적 요청(RFQ) →",
      boundarySupply: "공급(판매) 경계",
      boundaryBuy: "바이어(구매) 경계",
      step1: "접수", step2: "검토", step3: "견적", step4: "성사"
    },
    en: {
      title: "My B2B MY",
      sub: "One account, one screen for both supply (sell · price sheet · quotes · orders) and buying (RFQ · quotes received · purchase orders).",
      chipBoth: "Supply + Buy combined",
      preview: "ADMIN PREVIEW",
      reload: "Refresh",
      back: "B2B home",
      account: "Account",
      loading: "Opening My B2B MY…",
      loginTitle: "Please sign in",
      loginBody: "Sign in with your AIDODO account and your combined My B2B MY (supply + buy) opens. You come straight back here after signing in.",
      loginBtn: "Sign in and open My B2B MY",
      roleTitle: "This account has no {role} role",
      roleBody: "Add the role to this account and the {role} side opens inside the same B2B MY. We bring you back here right after.",
      roleBtn: "Add the {role} role",
      roleBothBtn: "Add both supplier and buyer roles",
      roleAdded: "Role added. Opening the desk…",
      roleAddFail: "Could not add the role",
      errTitle: "Could not load the desk",
      errBody: "Please refresh in a moment. If it continues, contact us.",
      loadFail: "Could not load",
      tabOverview: "Overview", tabSupply: "Supply · sell", tabBuy: "Buyer · buy",
      tabOverviewSub: "Supply and buy at a glance", tabSupplySub: "Price sheet · RFQs · quotes · orders", tabBuySub: "My RFQs · quotes received · purchase",
      sideSupply: "Supply · sell", sideSupplySub: "My products, MOQ, internal floor price, buyer RFQs in my categories, quote and order status",
      sideBuy: "Buyer · buy", sideBuySub: "My quote requests (RFQs), quotes received, public price bands, samples and shipments",
      openSupply: "Open supply →", openBuy: "Open buyer →",
      kOffers: "My price sheet", kOffersS: "registered SKUs",
      kRfqs: "Matched RFQs", kRfqsS: "in my categories",
      kNew: "New RFQs", kNewS: "awaiting response",
      kPending: "In review", kPendingS: "first screening",
      offers: "My price sheet (internal floor price included)",
      offersNote: "Floor price and target margin are visible to the supplier only",
      thSku: "SKU", thItem: "Product", thMoq: "MOQ", thFob: "Public FOB", thFloor: "Internal floor", thLead: "Lead time", thNote: "Note",
      thAlias: "Buyer", thMarket: "Market", thCat: "Category", thQty: "Quantity", thWhen: "Received", thStatus: "Status", thMsg: "Message",
      rfqs: "Buyer RFQs that match me", rfqsNote: "Contact details stay private until you respond",
      rfqRespond: "Quote submission and order responses are connected by the b2b desk team.",
      goStatus: "Case status & documents →",
      noOffers: "No price sheet registered yet",
      noOffersB: "Once your price sheet is registered, SKUs, MOQ and your floor price appear here and matching RFQs are routed to you.",
      registerOffer: "Register a supply price sheet →",
      noRfqs: "No matching RFQs right now",
      noRfqsB: "New buyer requests in your categories land here.",
      masked: "Contact hidden",
      hasMsg: "Has message",
      kMyRfqs: "My RFQs", kMyRfqsS: "requests I filed",
      kQuoted: "Quotes received", kQuotedS: "quoted or won",
      kSamples: "Samples", kSamplesS: "requested or sent",
      kShips: "Shipments", kShipsS: "in transit",
      myRfqs: "My quote requests (buy RFQs)", myRfqsNote: "Only requests filed by me",
      noMyRfqs: "No requests yet",
      noMyRfqsB: "Send a request from the B2B home and its status appears here. First screening within one business day.",
      goInquiry: "Send a new quote request (RFQ) →",
      samples: "Samples", ships: "Shipment tracking",
      emptySamples: "No samples in progress",
      emptySamplesB: "Once a quote is confirmed, sample requests and dispatch appear here.",
      emptyShips: "No shipments",
      emptyShipsB: "Once a PI is issued and shipment starts, container and vessel details appear here.",
      offersPublic: "Public price bands", offersPublicNote: "MOQ and the lowest tier only — supplier floor price and margin are never shown",
      thFrom: "From", thTiers: "Tiers",
      visible: "This role sees", hidden: "This role cannot see",
      updated: "as of",
      staged: "Screening", quoted: "Quoted", won: "Won", closed: "Closed", spam: "Spam", screening: "Screening", new: "Received",
      unit: "pcs",
      flowTitle: "Progress at a glance",
      flowNote: "Supply-side matched RFQs and buyer-side quote requests, together.",
      flowEmpty: "Nothing in progress yet.",
      quickTitle: "Shortcuts",
      deskLink: "b2b.aidodo.kr My B2B MY ↗",
      supplyRegLink: "Supply (manufacturer / exporter) inquiry →",
      buyerRfqLink: "Buyer quote request (RFQ) →",
      boundarySupply: "Supply (sell) boundary",
      boundaryBuy: "Buyer (buy) boundary",
      step1: "Received", step2: "Screening", step3: "Quoted", step4: "Won"
    }
  };
  function t(key, vars) {
    var raw = (T[lang] && T[lang][key]) || T.ko[key] || key;
    var s = raw == null ? "" : raw;
    if (vars && typeof s === "string") {
      s = s.replace(/\{(\w+)\}/g, function (m, k) { return vars[k] != null ? String(vars[k]) : m; });
    }
    return s;
  }

  var $ = function (s, r) { return (r || document).querySelector(s); };
  function esc(v) {
    return String(v == null ? "" : v).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function roleName(role) {
    if (role === "supplier") return lang === "en" ? "B2B supplier" : "B2B 공급사";
    return lang === "en" ? "Overseas buyer" : "해외 바이어";
  }
  function inferApiError(payload) {
    return (payload && payload.error) || "";
  }
  function fmtDate(iso) {
    if (!iso) return "—";
    var d = new Date(iso);
    if (isNaN(d.getTime())) return String(iso);
    var p = function (n) { return String(n).padStart(2, "0"); };
    return d.getFullYear() + "-" + p(d.getMonth() + 1) + "-" + p(d.getDate());
  }
  function money(v) {
    if (v == null || v === "" || isNaN(Number(v))) return "—";
    var n = Number(v);
    return "$" + n.toFixed(2).replace(/\.00$/, "");
  }
  function statusBadge(status) {
    var key = String(status || "new").toLowerCase();
    return '<span class="badge ' + esc(key) + '">' + esc(t(key) || key) + "</span>";
  }
  function toast(msg) {
    var el = $("#toast");
    if (!el) return;
    el.textContent = msg;
    el.classList.add("show");
    clearTimeout(toast._t);
    toast._t = setTimeout(function () { el.classList.remove("show"); }, 2600);
  }
  function langQuery() { return "lang=" + encodeURIComponent(lang); }

  // ── 상태 ─────────────────────────────────────────────
  var D = {
    session: null,
    loaded: false,
    supplier: null, buyer: null,
    supplierErr: null, buyerErr: null,
    status: "loading", // loading | login | ready | error
    tab: sectionFromUrl() || DEFAULT_SECTION || "overview",
    busy: false
  };
  if (TABS.indexOf(D.tab) < 0) D.tab = "overview";

  // ── 화면 골격 ─────────────────────────────────────────
  function header(session) {
    var who = session && session.user ? (session.user.name || session.user.email) : "";
    return '' +
      '<header class="site"><div class="inner">' +
        '<a class="brand" href="/"><img class="aidodo-brand-img" src="/assets/aidodo-logo-mark.png" alt="" width="512" height="269" style="height:26px;width:auto;max-width:none;display:inline-block;vertical-align:middle;background:transparent;border-radius:0" loading="eager" fetchpriority="high" decoding="sync">' +
          '<span class="bn">AIDODO<span class="bs">B2B · My B2B MY</span></span></a>' +
        '<span class="chip gold">' + esc(t("chipBoth")) + "</span>" +
        '<span class="head-right">' +
          (who ? '<span class="chip who-chip" style="background:rgba(255,255,255,.08);font-weight:700">' + esc(String(who).slice(0, 24)) + "</span>" : "") +
          '<label class="lang-dd" style="display:inline-flex;align-items:center"><select id="deskLang" class="lang" aria-label="Language">' +
            '<option value="ko"' + (lang === "ko" ? " selected" : "") + '>KO</option>' +
            '<option value="en"' + (lang === "en" ? " selected" : "") + '>EN</option></select></label>' +
          '<a class="ghost" href="' + ACCOUNT + '?site=b2b" style="text-decoration:none">' + esc(t("account")) + "</a>" +
          '<a class="ghost" href="/" style="text-decoration:none">' + esc(t("back")) + "</a>" +
        "</span></div></header>";
  }
  function footer() {
    return '<footer class="site"><div class="inner"><span>AIDODO Global Trade · B2B My B2B MY</span><span>·</span><a href="/">b2b.aidodo.kr</a><span>·</span><a href="https://cloud.aidodo.kr/account/?site=b2b">cloud.aidodo.kr/account</a><span>·</span><span>주식회사 케이알시스 (KRSYS Inc.)</span></div></footer>';
  }
  function hero() {
    var preview = (D.supplier && D.supplier.preview) || (D.buyer && D.buyer.preview);
    return '<div class="hero"><div><h1>' + esc(t("title")) + (preview ? ' <span class="chip preview">' + esc(t("preview")) + "</span>" : "") + "</h1>" +
      "<p>" + esc(t("sub")) + "</p></div><div class=\"spacer\"></div>" +
      '<button type="button" class="btn btn-ghost btn-sm" id="deskReload">' + esc(t("reload")) + "</button></div>";
  }
  function tabs() {
    var nSup = D.supplier ? ((D.supplier.stats || {}).newRfqs || 0) : "—";
    var nBuy = D.buyer ? ((D.buyer.stats || {}).rfqs || 0) : "—";
    var items = [
      ["overview", t("tabOverview"), ""],
      ["supply", t("tabSupply"), nSup],
      ["buy", t("tabBuy"), nBuy]
    ];
    return '<nav class="um-tabs" role="tablist" aria-label="' + esc(t("title")) + '">' + items.map(function (x) {
      var on = D.tab === x[0];
      return '<button type="button" role="tab" data-umtab="' + x[0] + '" aria-selected="' + (on ? "true" : "false") + '" class="' + (on ? "on" : "") + '">' +
        '<span class="umtab-t">' + esc(x[1]) + "</span>" +
        (x[2] !== "" ? ' <span class="umtab-n">' + esc(x[2]) + "</span>" : "") + "</button>";
    }).join("") + "</nav>";
  }

  // ── 게이트 ───────────────────────────────────────────
  function loginUrl() {
    return ACCOUNT + "?site=b2b&next=" + encodeURIComponent(location.href);
  }
  function loginGate() {
    return '<div class="card pad gate"><div class="icon">🔒</div>' +
      "<h1>" + esc(t("loginTitle")) + "</h1><p>" + esc(t("loginBody")) + "</p>" +
      '<div class="actions" style="justify-content:center"><a class="btn btn-primary" href="' + loginUrl() + '">' + esc(t("loginBtn")) + "</a></div></div>";
  }
  function errGate(status, detail) {
    return '<div class="card pad gate"><div class="icon">!</div><h1>' + esc(t("errTitle")) + "</h1><p>" + esc(t("errBody")) + "</p>" +
      (detail ? '<p class="mono" style="font-size:11px;color:#8a95a8">HTTP ' + esc(status || "—") + " " + esc(detail) + "</p>" : "") +
      '<div class="actions" style="justify-content:center"><button class="btn btn-ghost" data-umact="reload">' + esc(t("reload")) + "</button></div></div>";
  }
  function roleGate(role, compact) {
    return '<div class="card pad gate um-role-gate' + (compact ? " compact" : "") + '"><div class="icon">＋</div>' +
      "<h1>" + esc(t("roleTitle", { role: roleName(role) })) + "</h1>" +
      "<p>" + esc(t("roleBody", { role: roleName(role) })) + "</p>" +
      '<div class="actions" style="justify-content:center">' +
        '<button type="button" class="btn btn-primary" data-umact="add-role" data-role="' + esc(role) + '">' + esc(t("roleBtn", { role: roleName(role) })) + "</button>" +
      "</div></div>";
  }
  function bothRoleGate() {
    return '<div class="card pad gate um-role-gate compact"><div class="icon">＋</div>' +
      "<h1>" + esc(t("roleTitle", { role: roleName("supplier") + " · " + roleName("buyer") })) + "</h1>" +
      "<p>" + esc(t("roleBody", { role: roleName("supplier") + " + " + roleName("buyer") })) + "</p>" +
      '<div class="actions" style="justify-content:center">' +
        '<button type="button" class="btn btn-primary" data-umact="add-both">' + esc(t("roleBothBtn")) + "</button>" +
      "</div></div>";
  }

  // ── 공통 조각 ────────────────────────────────────────
  function kpiCard(cls, k, v, s) {
    return '<div class="kpi ' + cls + '"><div class="k">' + esc(k) + '</div><div class="v">' + esc(v) + '</div><div class="s">' + esc(s) + "</div></div>";
  }
  function boundaryOf(data, titleText) {
    var b = data && data.boundary;
    if (!b) return "";
    var vis = (b.visible || []).map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("");
    var hid = (b.hidden || []).map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("");
    return '<div class="boundary"><b>' + esc(titleText || roleName(b.role)) + " · " + esc(t("updated")) + " " + esc(fmtDate(data.generatedAt)) + "</b>" +
      '<div class="cols"><div><h4>' + esc(t("visible")) + "</h4><ul>" + vis + "</ul></div>" +
      '<div><h4>' + esc(t("hidden")) + "</h4><ul class=\"private-list\">" + hid + "</ul></div></div></div>";
  }

  function offersTable(offers) {
    if (!offers || !offers.length) {
      return '<div class="empty"><b>' + esc(t("noOffers")) + "</b>" + esc(t("noOffersB")) +
        '<div class="actions"><a class="btn btn-primary btn-sm" href="https://b2b.aidodo.kr/?' + langQuery() + '#inquiry">' + esc(t("registerOffer")) + "</a></div></div>";
    }
    var rows = offers.map(function (o) {
      var tiers = o.fobUsd ? Object.keys(o.fobUsd).map(function (q) { return Number(q).toLocaleString() + " → " + money(o.fobUsd[q]); }).join(" · ") : "—";
      var cell = function (cls, label, inner) { return '<td' + (cls ? ' class="' + cls + '"' : "") + ' data-l="' + esc(label) + '"><div class="cv">' + inner + "</div></td>"; };
      return "<tr>" +
        cell("sku", t("thSku"), esc(o.sku || "—") + (o.demo ? ' <span class="demo">DEMO</span>' : "")) +
        cell("", t("thItem"), esc(o.title || "") + (o.titleEn ? '<div class="tier">' + esc(o.titleEn) + "</div>" : "")) +
        cell("num", t("thMoq"), esc(o.moq == null ? "—" : Number(o.moq).toLocaleString())) +
        cell("tier", t("thFob"), esc(tiers)) +
        cell("num", t("thFloor"), '<span class="floor">' + esc(money(o.floorUsd)) + '</span> <span class="private-tag">' + esc(lang === "en" ? "PRIVATE" : "내부") + "</span>") +
        cell("num", t("thLead"), esc(o.leadTimeDays == null ? "—" : o.leadTimeDays + "d")) +
        cell("tier", t("thNote"), esc(o.note || "")) +
        "</tr>";
    }).join("");
    return '<div class="tbl-wrap"><table><thead><tr><th>' + esc(t("thSku")) + "</th><th>" + esc(t("thItem")) + '</th><th class="num">' + esc(t("thMoq")) + "</th><th>" + esc(t("thFob")) + '</th><th class="num">' + esc(t("thFloor")) + '</th><th class="num">' + esc(t("thLead")) + "</th><th>" + esc(t("thNote")) + "</th></tr></thead><tbody>" + rows + "</tbody></table></div>";
  }
  function publicOffersTable(offers) {
    if (!offers || !offers.length) return '<div class="empty"><b>' + esc(t("noOffers")) + "</b>" + esc(t("noOffersB")) + "</div>";
    var rows = offers.map(function (o) {
      var tiers = (o.priceTiers || []).map(function (x) { return Number(x.qty).toLocaleString() + " → " + money(x.priceUsd); }).join(" · ");
      var cell = function (cls, label, inner) { return '<td' + (cls ? ' class="' + cls + '"' : "") + ' data-l="' + esc(label) + '"><div class="cv">' + inner + "</div></td>"; };
      return "<tr>" +
        cell("sku", t("thSku"), esc(o.sku || "—") + (o.demo ? ' <span class="demo">DEMO</span>' : "")) +
        cell("", t("thItem"), esc(o.title || "") + (o.titleEn ? '<div class="tier">' + esc(o.titleEn) + "</div>" : "")) +
        cell("num", t("thMoq"), esc(o.moq == null ? "—" : Number(o.moq).toLocaleString())) +
        cell("num", t("thFrom"), "<b>" + esc(money(o.priceFromUsd)) + "</b>") +
        cell("tier", t("thTiers"), esc(tiers || "—")) +
        cell("num", t("thLead"), esc(o.leadTimeDays == null ? "—" : o.leadTimeDays + "d")) +
        "</tr>";
    }).join("");
    return '<div class="tbl-wrap"><table><thead><tr><th>' + esc(t("thSku")) + "</th><th>" + esc(t("thItem")) + '</th><th class="num">' + esc(t("thMoq")) + '</th><th class="num">' + esc(t("thFrom")) + "</th><th>" + esc(t("thTiers")) + '</th><th class="num">' + esc(t("thLead")) + "</th></tr></thead><tbody>" + rows + "</tbody></table></div>";
  }
  function rfqRow(r, mode) {
    if (mode === "buy") {
      return '<div class="row"><div class="main"><div class="t">' + esc(r.category || r.vertical || "RFQ") + " · " + esc(r.market || "—") + "</div>" +
        '<div class="meta">' + esc(r.quantity || "—") + (r.message ? " · " + esc(String(r.message).slice(0, 110)) : "") + "</div></div>" +
        '<div class="side">' + statusBadge(r.status) + '<span class="tier">' + esc(fmtDate(r.submittedAt)) + "</span></div></div>";
    }
    return '<div class="row"><div class="main"><div class="t">' + esc(r.category || r.vertical || "RFQ") + " · " + esc(r.market || "—") + "</div>" +
      '<div class="meta">' + esc(r.alias || t("thAlias")) + " · " + esc(r.quantity || "—") + (r.hasMessage ? " · " + esc(t("hasMsg")) : "") + "</div></div>" +
      '<div class="side">' + statusBadge(r.status) + '<span class="tier">' + esc(fmtDate(r.receivedAt)) + '</span><span class="tier">' + esc(t("masked")) + "</span></div></div>";
  }
  function stepsOf(status) {
    var s = String(status || "new").toLowerCase();
    if (s === "won") return 4;
    if (s === "quoted") return 3;
    if (s === "screening") return 2;
    if (s === "new") return 1;
    return 0;
  }
  function stepBar(status) {
    var n = stepsOf(status);
    var labels = [t("step1"), t("step2"), t("step3"), t("step4")];
    return '<div class="um-steps" aria-hidden="true">' + labels.map(function (lb, i) {
      var on = i < n;
      return '<span class="um-step' + (on ? " on" : "") + '"><i>' + (i + 1) + "</i>" + esc(lb) + "</span>";
    }).join("") + "</div>";
  }

  // ── ① 통합 현황 ──────────────────────────────────────
  function overviewHtml() {
    var sOk = D.supplier && !D.supplierErr;
    var bOk = D.buyer && !D.buyerErr;
    var bothMissing = isRoleMissing(D.supplierErr) && isRoleMissing(D.buyerErr);
    var html = "";
    if (bothMissing) {
      html += bothRoleGate();
    } else if (!sOk && !bOk) {
      html += errGate((D.supplierErr && D.supplierErr.status) || (D.buyerErr && D.buyerErr.status), (D.supplierErr && D.supplierErr.error) || (D.buyerErr && D.buyerErr.error));
    } else {
      html += '<div class="um-grid">';
      // 공급
      html += '<section class="card um-side" data-um-side="supply"><div class="um-side-head"><span class="um-side-tag supply">' + esc(t("sideSupply")) + "</span><p>" + esc(t("sideSupplySub")) + "</p></div>";
      if (D.supplierErr) {
        html += roleGate("supplier", true);
      } else {
        var ss = (D.supplier && D.supplier.stats) || {};
        html += '<div class="um-mini-kpis">' +
          kpiCard("gold", t("kOffers"), ss.offers == null ? 0 : ss.offers, t("kOffersS")) +
          kpiCard("accent", t("kRfqs"), ss.matchedRfqs == null ? 0 : ss.matchedRfqs, t("kRfqsS")) +
          kpiCard("", t("kNew"), ss.newRfqs == null ? 0 : ss.newRfqs, t("kNewS")) +
          "</div>";
        var srfqs = (D.supplier.rfqs || []).slice(0, 3);
        html += srfqs.length ? '<div class="list um-mini-list">' + srfqs.map(function (r) { return rfqRow(r, "supply"); }).join("") + "</div>"
          : '<div class="empty"><b>' + esc(t("noRfqs")) + "</b>" + esc(t("noRfqsB")) + "</div>";
        html += '<div class="um-side-foot"><button type="button" class="btn btn-primary btn-sm" data-umtab="supply">' + esc(t("openSupply")) + "</button></div>";
      }
      html += "</section>";
      // 바이어
      html += '<section class="card um-side" data-um-side="buy"><div class="um-side-head"><span class="um-side-tag buy">' + esc(t("sideBuy")) + "</span><p>" + esc(t("sideBuySub")) + "</p></div>";
      if (D.buyerErr) {
        html += roleGate("buyer", true);
      } else {
        var bs = (D.buyer && D.buyer.stats) || {};
        html += '<div class="um-mini-kpis">' +
          kpiCard("accent", t("kMyRfqs"), bs.rfqs == null ? 0 : bs.rfqs, t("kMyRfqsS")) +
          kpiCard("", t("kQuoted"), bs.quoted == null ? 0 : bs.quoted, t("kQuotedS")) +
          kpiCard("gold", t("kSamples"), bs.samples == null ? 0 : bs.samples, t("kSamplesS")) +
          "</div>";
        var brfqs = (D.buyer.rfqs || []).slice(0, 3);
        html += brfqs.length ? '<div class="list um-mini-list">' + brfqs.map(function (r) { return rfqRow(r, "buy"); }).join("") + "</div>"
          : '<div class="empty"><b>' + esc(t("noMyRfqs")) + "</b>" + esc(t("noMyRfqsB")) + "</div>";
        html += '<div class="um-side-foot"><button type="button" class="btn btn-primary btn-sm" data-umtab="buy">' + esc(t("openBuy")) + "</button></div>";
      }
      html += "</section></div>";

      // 진행 상태
      var flow = [];
      if (sOk) (D.supplier.rfqs || []).slice(0, 4).forEach(function (r) { flow.push({ side: "supply", r: r }); });
      if (bOk) (D.buyer.rfqs || []).slice(0, 4).forEach(function (r) { flow.push({ side: "buy", r: r }); });
      html += '<section class="card sect"><div class="head"><h2>' + esc(t("flowTitle")) + '</h2><div class="sp"></div><span class="note">' + esc(t("flowNote")) + "</span></div>";
      if (flow.length) {
        html += '<div class="list">' + flow.slice(0, 6).map(function (x) {
          var r = x.r;
          var title = esc(r.category || r.vertical || "RFQ") + " · " + esc(r.market || "—");
          var meta = x.side === "supply" ? esc(r.alias || t("thAlias")) + " · " + esc(r.quantity || "—") : esc(r.quantity || "—") + (r.message ? " · " + esc(String(r.message).slice(0, 90)) : "");
          var when = x.side === "supply" ? fmtDate(r.receivedAt) : fmtDate(r.submittedAt);
          return '<div class="row"><div class="main"><div class="t"><span class="um-side-dot ' + x.side + '"></span>' + title + '</div><div class="meta">' + (x.side === "supply" ? esc(t("tabSupply")) : esc(t("tabBuy"))) + " · " + meta + "</div>" + stepBar(r.status) + "</div>" +
            '<div class="side">' + statusBadge(r.status) + '<span class="tier">' + esc(when) + "</span></div></div>";
        }).join("") + "</div>";
      } else {
        html += '<div class="empty"><b>' + esc(t("flowEmpty")) + "</b></div>";
      }
      html += "</section>";

      // 바로가기
      html += '<section class="card sect"><div class="head"><h2>' + esc(t("quickTitle")) + "</h2></div><div class=\"um-quick\">" +
        '<a class="btn btn-ghost btn-sm" href="https://b2b.aidodo.kr/?' + langQuery() + '#inquiry">' + esc(t("buyerRfqLink")) + "</a>" +
        '<a class="btn btn-ghost btn-sm" href="https://b2b.aidodo.kr/?' + langQuery() + '#inquiry">' + esc(t("supplyRegLink")) + "</a>" +
        '<a class="btn btn-ghost btn-sm" href="https://b2b.aidodo.kr/status/?' + langQuery() + '">' + esc(t("goStatus")) + "</a>" +
        '<a class="btn btn-ghost btn-sm" href="https://b2b.aidodo.kr/my/?' + langQuery() + '">' + esc(t("deskLink")) + "</a>" +
        "</div></section>";
    }
    return html;
  }

  // ── ② 공급 (판매) ────────────────────────────────────
  function supplyHtml() {
    if (D.supplierErr) {
      return isRoleMissing(D.supplierErr) ? roleGate("supplier") : errGate(D.supplierErr.status, D.supplierErr.error);
    }
    var data = D.supplier || {};
    var st = data.stats || {};
    var rfqRows = (data.rfqs || []).map(function (r) { return rfqRow(r, "supply"); }).join("");
    return '<div class="kpis">' +
        kpiCard("gold", t("kOffers"), st.offers == null ? 0 : st.offers, t("kOffersS")) +
        kpiCard("accent", t("kRfqs"), st.matchedRfqs == null ? 0 : st.matchedRfqs, t("kRfqsS")) +
        kpiCard("", t("kNew"), st.newRfqs == null ? 0 : st.newRfqs, t("kNewS")) +
        kpiCard("", t("kPending"), st.pendingQuotes == null ? 0 : st.pendingQuotes, t("kPendingS")) +
      "</div>" +
      '<section class="card sect"><div class="head"><h2>' + esc(t("offers")) + ' <span class="private-tag">' + esc(lang === "en" ? "SUPPLIER ONLY" : "공급사 전용") + '</span></h2><div class="sp"></div><span class="note">' + esc(t("offersNote")) + "</span></div>" +
        offersTable(data.offers) + "</section>" +
      '<section class="card sect"><div class="head"><h2>' + esc(t("rfqs")) + '</h2><div class="sp"></div><span class="note">' + esc(t("rfqsNote")) + "</span></div>" +
        (rfqRows ? '<div class="um-rfq-note"><span>' + esc(t("rfqRespond")) + '</span><a class="btn btn-ghost btn-sm" href="https://b2b.aidodo.kr/status/?' + langQuery() + '">' + esc(t("goStatus")) + "</a></div>" +
          '<div class="list">' + rfqRows + "</div>" : '<div class="empty"><b>' + esc(t("noRfqs")) + "</b>" + esc(t("noRfqsB")) + "</div>") +
      "</section>" +
      boundaryOf(data, t("boundarySupply"));
  }

  // ── ③ 바이어 (구매) ──────────────────────────────────
  function buyHtml() {
    if (D.buyerErr) {
      return isRoleMissing(D.buyerErr) ? roleGate("buyer") : errGate(D.buyerErr.status, D.buyerErr.error);
    }
    var data = D.buyer || {};
    var st = data.stats || {};
    var my = (data.rfqs || []).map(function (r) {
      return '<div class="row"><div class="main"><div class="t">' + esc(r.category || r.vertical || "RFQ") + " · " + esc(r.market || "—") + "</div>" +
        '<div class="meta">' + esc(r.quantity || "—") + (r.message ? " · " + esc(String(r.message).slice(0, 110)) : "") + "</div>" + stepBar(r.status) + "</div>" +
        '<div class="side">' + statusBadge(r.status) + '<span class="tier">' + esc(fmtDate(r.submittedAt)) + "</span></div></div>";
    }).join("");
    return '<div class="kpis">' +
        kpiCard("accent", t("kMyRfqs"), st.rfqs == null ? 0 : st.rfqs, t("kMyRfqsS")) +
        kpiCard("", t("kQuoted"), st.quoted == null ? 0 : st.quoted, t("kQuotedS")) +
        kpiCard("", t("kSamples"), st.samples == null ? 0 : st.samples, t("kSamplesS")) +
        kpiCard("", t("kShips"), st.shipments == null ? 0 : st.shipments, t("kShipsS")) +
      "</div>" +
      '<section class="card sect"><div class="head"><h2>' + esc(t("myRfqs")) + '</h2><div class="sp"></div><span class="note">' + esc(t("myRfqsNote")) + "</span></div>" +
        (my ? '<div class="list">' + my + "</div>"
            : '<div class="empty"><b>' + esc(t("noMyRfqs")) + "</b>" + esc(t("noMyRfqsB")) +
              '<div class="actions"><a class="btn btn-primary btn-sm" href="https://b2b.aidodo.kr/?' + langQuery() + '#inquiry">' + esc(t("goInquiry")) + "</a></div></div>") +
      "</section>" +
      '<section class="card sect"><div class="head"><h2>' + esc(t("offersPublic")) + ' <span class="badge">' + esc(lang === "en" ? "no floor price" : "하한가 없음") + '</span></h2><div class="sp"></div><span class="note">' + esc(t("offersPublicNote")) + "</span></div>" +
        publicOffersTable(data.publicOffers) + "</section>" +
      '<section class="card sect"><div class="head"><h2>' + esc(t("samples")) + '</h2></div><div class="empty"><b>' + esc(t("emptySamples")) + "</b>" + esc(t("emptySamplesB")) + "</div></section>" +
      '<section class="card sect"><div class="head"><h2>' + esc(t("ships")) + '</h2></div><div class="empty"><b>' + esc(t("emptyShips")) + "</b>" + esc(t("emptyShipsB")) + "</div></section>" +
      boundaryOf(data, t("boundaryBuy"));
  }

  function isRoleMissing(err) {
    return Boolean(err && err.status === 403 && err.error === "role_not_permitted");
  }

  // ── 렌더 ─────────────────────────────────────────────
  function render() {
    var root = $("#desk");
    if (!root) return;
    var body = "";
    if (D.status === "loading") {
      body = header(D.session) + '<main><div class="card pad gate"><div class="icon">·</div><h1>' + esc(t("loading")) + "</h1></div></main>" + footer();
      root.innerHTML = body;
      return;
    }
    if (D.status === "login") {
      body = header(D.session) + "<main>" + loginGate() + "</main>" + footer();
      root.innerHTML = body;
      return;
    }
    if (D.status === "error") {
      body = header(D.session) + "<main>" + errGate(D._errStatus, D._errDetail) + "</main>" + footer();
      root.innerHTML = body;
      return;
    }
    var panel = D.tab === "supply" ? supplyHtml() : D.tab === "buy" ? buyHtml() : overviewHtml();
    body = header(D.session) + "<main>" + hero() + tabs() + '<div class="um-panel" data-um-panel="' + esc(D.tab) + '">' + panel + "</div></main>" + footer();
    root.innerHTML = body;
    bindCommon();
  }

  function bindCommon() {
    var sel = $("#deskLang");
    if (sel) {
      sel.addEventListener("change", function () {
        try { localStorage.setItem(LANG_KEY, sel.value); } catch (e) { /* noop */ }
        lang = sel.value === "en" ? "en" : "ko";
        try { document.documentElement.setAttribute("lang", lang); } catch (e2) { /* noop */ }
        render();
      });
    }
    var reload = $("#deskReload");
    if (reload) reload.addEventListener("click", function () { load(); });
  }

  function setTab(tab) {
    if (TABS.indexOf(tab) < 0) tab = "overview";
    D.tab = tab;
    try {
      var u = new URL(location.href);
      u.searchParams.set("section", tab);
      u.hash = "";
      history.replaceState(null, "", u.pathname + u.search);
    } catch (e) { /* noop */ }
    render();
  }

  async function addRole(role) {
    if (D.busy) return;
    D.busy = true;
    try {
      var res = await fetch(API + "/v1/account/roles", {
        method: "POST", credentials: "include",
        headers: { "Content-Type": "application/json", Accept: "application/json" },
        body: JSON.stringify({ role: role, site: "b2b" })
      });
      if (res.ok) { toast(t("roleAdded")); setTimeout(function () { D.busy = false; load(); }, 500); return; }
      if (res.status === 401) { D.busy = false; location.href = loginUrl(); return; }
      toast(t("roleAddFail"));
    } catch (e) {
      toast(t("roleAddFail"));
    }
    D.busy = false;
  }
  async function addBoth() {
    if (D.busy) return;
    D.busy = true;
    try {
      for (var i = 0; i < 2; i++) {
        var role = i === 0 ? "supplier" : "buyer";
        var res = await fetch(API + "/v1/account/roles", {
          method: "POST", credentials: "include",
          headers: { "Content-Type": "application/json", Accept: "application/json" },
          body: JSON.stringify({ role: role, site: "b2b" })
        });
        if (res.status === 401) { D.busy = false; location.href = loginUrl(); return; }
      }
      toast(t("roleAdded"));
      setTimeout(function () { D.busy = false; load(); }, 500);
    } catch (e) {
      toast(t("roleAddFail"));
      D.busy = false;
    }
  }

  // ── 이벤트 위임 ──────────────────────────────────────
  document.addEventListener("click", function (ev) {
    var tabBtn = ev.target.closest ? ev.target.closest("[data-umtab]") : null;
    if (tabBtn) { setTab(tabBtn.getAttribute("data-umtab")); return; }
    var actBtn = ev.target.closest ? ev.target.closest("[data-umact]") : null;
    if (actBtn) {
      var act = actBtn.getAttribute("data-umact");
      if (act === "reload") { load(); return; }
      if (act === "add-role") { addRole(actBtn.getAttribute("data-role")); return; }
      if (act === "add-both") { addBoth(); return; }
    }
  });

  // ── 로드 ─────────────────────────────────────────────
  async function fetchDesk(role) {
    try {
      var res = await fetch(API + "/v1/desk/b2b/" + role, { credentials: "include", cache: "no-store", headers: { Accept: "application/json" } });
      var data = await res.json().catch(function () { return null; });
      if (res.status === 401) return { ok: false, status: 401, error: inferApiError(data) || "not_authenticated" };
      if (res.status === 403) return { ok: false, status: 403, error: inferApiError(data) || "forbidden", payload: data };
      if (!res.ok || !data || !data.ok) return { ok: false, status: res.status, error: inferApiError(data) };
      return { ok: true, status: 200, data: data };
    } catch (e) {
      return { ok: false, status: 0, error: "network" };
    }
  }

  async function load() {
    D.status = "loading";
    render();
    var session = null;
    try {
      var sres = await fetch(API + "/v1/account/session?probe=1", { credentials: "include", cache: "no-store", headers: { Accept: "application/json" } });
      if (sres.ok) session = await sres.json().catch(function () { return null; });
    } catch (e) { session = null; }
    D.session = session;

    var out = await Promise.all([fetchDesk("supplier"), fetchDesk("buyer")]);
    var sr = out[0], br = out[1];
    if (sr.status === 401 && br.status === 401) {
      D.status = "login";
      render();
      return;
    }
    if (sr.status === 0 && br.status === 0) {
      D.status = "error"; D._errStatus = 0; D._errDetail = "network";
      render();
      return;
    }
    D.supplierErr = sr.ok ? null : { status: sr.status, error: sr.error };
    D.buyerErr = br.ok ? null : { status: br.status, error: br.error };
    D.supplier = sr.ok ? sr.data : null;
    D.buyer = br.ok ? br.data : null;
    if (!sr.ok && !br.ok && !isRoleMissing(D.supplierErr) && !isRoleMissing(D.buyerErr)) {
      D.status = "error"; D._errStatus = sr.status || br.status; D._errDetail = sr.error || br.error;
      render();
      return;
    }
    D.loaded = true;
    D.status = "ready";
    render();
  }

  load();
})();
