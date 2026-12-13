/* AIDODO B2B — 공급사 · 바이어 데스크 (정적 페이지 + /v1/desk/b2b API)
   두 페이지가 이 파일 하나를 쓴다: <body data-desk-role="supplier|buyer">
   · 로그인(SSO 쿠키 aidodo_sid)이 없으면 로그인 안내, 역할이 없으면 403 안내 + 역할 추가
   · 서버가 자르는 경계를 화면도 그대로 보여 준다(공급사=내 하한가 포함 / 바이어=하한가 없음) */
(function () {
  "use strict";
  var API = String(window.AIDODO_API_BASE || "https://api.aidodo.kr").replace(/\/+$/, "");
  var ACCOUNT = "https://cloud.aidodo.kr/account/";
  var role = document.body.getAttribute("data-desk-role") === "buyer" ? "buyer" : "supplier";
  var LANG_KEY = "aidodo-b2b-lang";

  function normLang(v) {
    var s = String(v || "").toLowerCase();
    if (s.indexOf("en") === 0) return "en";
    return "ko";
  }
  function queryLang() {
    try { return normLang(new URLSearchParams(location.search).get("lang")); } catch (e) { return ""; }
  }
  var lang = queryLang() || normLang(localStorage.getItem(LANG_KEY) || document.documentElement.getAttribute("lang"));

  var T = {
    ko: {
      title: { supplier: "B2B 공급사 데스크", buyer: "B2B 바이어 데스크" },
      sub: {
        supplier: "내 제품·MOQ·내부 하한가와 내 업종의 바이어 RFQ 를 봅니다. 내 단가표와 하한가는 이 데스크 밖으로 나가지 않습니다.",
        buyer: "내 견적 요청·샘플·선적을 봅니다. 공급사의 내부 하한가는 이 화면에 오지 않습니다."
      },
      preview: "관리자 미리보기",
      reload: "새로고침",
      back: "B2B 홈",
      account: "계정",
      loginTitle: "로그인이 필요합니다",
      loginBody: "AIDODO 통합 계정으로 로그인하면 이 데스크가 열립니다. 로그인 후 이 화면으로 바로 돌아옵니다.",
      loginBtn: "로그인하고 이 화면 열기",
      roleTitle: "이 계정에는 {role} 역할이 없습니다",
      roleBody: "한 계정에 역할을 더하면 이 데스크를 쓸 수 있습니다. 지금 추가하면 이 화면으로 바로 돌아옵니다.",
      roleBtn: "{role} 역할 추가하기",
      roleAdded: "역할을 추가했습니다. 데스크를 여는 중…",
      errTitle: "데스크를 불러오지 못했습니다",
      errBody: "잠시 뒤 새로고침해 주세요. 계속되면 문의해 주십시오.",
      loadFail: "불러오지 못했습니다",
      kOffers: "내 단가표", kOffersS: "등록된 SKU",
      kRfqs: "맞는 바이어 RFQ", kRfqsS: "내 업종 기준",
      kNew: "새 RFQ", kNewS: "아직 응답 전",
      kPending: "응답 검토", kPendingS: "1차 검토 중",
      offers: "내 단가표 (내부 하한가 포함)",
      offersNote: "하한가·목표마진은 공급사에게만 표시됩니다",
      thSku: "SKU", thItem: "제품", thMoq: "MOQ", thFob: "공개 단가(FOB)", thFloor: "내부 하한가", thLead: "리드타임", thNote: "비고",
      thAlias: "바이어", thMarket: "시장", thCat: "카테고리", thQty: "수량", thWhen: "접수", thStatus: "상태", thMsg: "문의 내용",
      rfqs: "나에게 맞는 바이어 RFQ", rfqsNote: "연락처는 응답 전까지 공개되지 않습니다",
      noOffers: "아직 등록된 단가표가 없습니다",
      noOffersB: "단가표를 등록하면 이 화면에 SKU·MOQ·하한가가 나오고, 그 업종의 바이어 RFQ 가 매칭됩니다.",
      noRfqs: "지금은 맞는 RFQ 가 없습니다",
      noRfqsB: "새 바이어 요청이 내 업종으로 들어오면 여기에 쌓입니다.",
      masked: "연락처 비공개",
      hasMsg: "내용 있음",
      kMyRfqs: "내 견적 요청", kMyRfqsS: "내가 접수한 RFQ",
      kQuoted: "회신 받은 견적", kQuotedS: "견적·성사",
      kSamples: "샘플", kSamplesS: "요청·발송",
      kShips: "선적", kShipsS: "추적 중",
      myRfqs: "내 견적 요청", myRfqsNote: "내가 접수한 요청만 보입니다",
      noMyRfqs: "아직 접수한 요청이 없습니다",
      noMyRfqsB: "B2B 홈에서 요청을 보내면 여기에 진행 상태가 쌓입니다. 영업일 기준 1일 안에 1차 검토 결과를 드립니다.",
      goInquiry: "B2B 홈에서 요청하기",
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
      unit: "개"
    },
    en: {
      title: { supplier: "B2B supplier desk", buyer: "B2B buyer desk" },
      sub: {
        supplier: "Your products, MOQ, internal floor price and buyer RFQs in your categories. Floor prices and other suppliers' sheets never leave this desk.",
        buyer: "Your quotes, samples and shipments. A supplier's internal floor price never reaches this screen."
      },
      preview: "ADMIN PREVIEW",
      reload: "Refresh",
      back: "B2B home",
      account: "Account",
      loginTitle: "Please sign in",
      loginBody: "Sign in with your AIDODO account and this desk opens. You come straight back here after signing in.",
      loginBtn: "Sign in and open this desk",
      roleTitle: "This account has no {role} role",
      roleBody: "Add the role to this account to use this desk. We bring you back here right after.",
      roleBtn: "Add the {role} role",
      roleAdded: "Role added. Opening the desk…",
      errTitle: "Could not load the desk",
      errBody: "Please refresh in a moment. If it continues, contact us.",
      loadFail: "Could not load",
      kOffers: "My price sheet", kOffersS: "registered SKUs",
      kRfqs: "Matched RFQs", kRfqsS: "in my categories",
      kNew: "New RFQs", kNewS: "awaiting response",
      kPending: "In review", kPendingS: "first screening",
      offers: "My price sheet (internal floor price included)",
      offersNote: "Floor price and target margin are visible to the supplier only",
      thSku: "SKU", thItem: "Product", thMoq: "MOQ", thFob: "Public FOB", thFloor: "Internal floor", thLead: "Lead time", thNote: "Note",
      thAlias: "Buyer", thMarket: "Market", thCat: "Category", thQty: "Quantity", thWhen: "Received", thStatus: "Status", thMsg: "Message",
      rfqs: "Buyer RFQs that match me", rfqsNote: "Contact details stay private until you respond",
      noOffers: "No price sheet registered yet",
      noOffersB: "Once your price sheet is registered, SKUs, MOQ and your floor price appear here and matching RFQs are routed to you.",
      noRfqs: "No matching RFQs right now",
      noRfqsB: "New buyer requests in your categories land here.",
      masked: "Contact hidden",
      hasMsg: "Has message",
      kMyRfqs: "My RFQs", kMyRfqsS: "requests I filed",
      kQuoted: "Quotes received", kQuotedS: "quoted or won",
      kSamples: "Samples", kSamplesS: "requested or sent",
      kShips: "Shipments", kShipsS: "in transit",
      myRfqs: "My quote requests", myRfqsNote: "Only requests filed by me",
      noMyRfqs: "No requests yet",
      noMyRfqsB: "Send a request from the B2B home and its status appears here. First screening within one business day.",
      goInquiry: "Send a request on the B2B home",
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
      unit: "pcs"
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
  function roleName() {
    return role === "supplier" ? (lang === "en" ? "B2B supplier" : "B2B 공급사") : (lang === "en" ? "Overseas buyer" : "해외 바이어");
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
    return "$" + (n >= 100 ? n.toFixed(2) : n.toFixed(2)).replace(/\.00$/, "");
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

  // ── 화면 골격 ─────────────────────────────────────────
  function header(session) {
    var who = session && session.user ? (session.user.name || session.user.email) : "";
    return '' +
      '<header class="site"><div class="inner">' +
        '<a class="brand" href="/"><svg viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="13" fill="#0F172A"/><path d="M18 45 32 18l14 27" stroke="#fff" stroke-width="4.2" fill="none"/><rect x="42" y="43" width="8" height="8" fill="#B08344"/></svg>' +
          '<span class="bn">AIDODO<span class="bs">B2B · ' + esc(role === "supplier" ? "Supplier" : "Buyer") + ' desk</span></span></a>' +
        '<span class="chip ' + (role === "supplier" ? "gold" : "") + '">' + esc(roleName()) + "</span>" +
        '<span class="head-right">' +
          (who ? '<span class="chip" style="background:rgba(255,255,255,.08);font-weight:700">' + esc(String(who).slice(0, 24)) + "</span>" : "") +
          '<label class="lang-dd" style="display:inline-flex;align-items:center"><select id="deskLang" class="lang" aria-label="Language">' +
            '<option value="ko"' + (lang === "ko" ? " selected" : "") + '>KO</option>' +
            '<option value="en"' + (lang === "en" ? " selected" : "") + '>EN</option></select></label>' +
          '<a class="ghost" href="' + ACCOUNT + '?site=b2b" style="text-decoration:none">' + esc(t("account")) + "</a>" +
          '<a class="ghost" href="/" style="text-decoration:none">' + esc(t("back")) + "</a>" +
        "</span></div></header>";
  }
  function hero(data) {
    var preview = data && data.preview;
    return '<div class="hero"><div><h1>' + esc(t("title")[role]) + (preview ? ' <span class="chip preview">' + esc(t("preview")) + "</span>" : "") + "</h1>" +
      "<p>" + esc(t("sub")[role]) + "</p></div><div class=\"spacer\"></div>" +
      '<button type="button" class="btn btn-ghost btn-sm" id="deskReload">' + esc(t("reload")) + "</button></div>";
  }
  function boundaryOf(data) {
    var b = data && data.boundary;
    if (!b) return "";
    var vis = (b.visible || []).map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("");
    var hid = (b.hidden || []).map(function (x) { return "<li>" + esc(x) + "</li>"; }).join("");
    return '<div class="boundary"><b>' + esc(roleName()) + " · " + esc(t("updated")) + " " + esc(fmtDate(data.generatedAt)) + "</b>" +
      '<div class="cols"><div><h4>' + esc(t("visible")) + "</h4><ul>" + vis + "</ul></div>" +
      '<div><h4>' + esc(t("hidden")) + "</h4><ul class=\"private-list\">" + hid + "</ul></div></div></div>";
  }
  function footer() {
    return '<footer class="site"><div class="inner"><span>AIDODO Global Trade · B2B desk</span><span>·</span><a href="/">b2b.aidodo.kr</a><span>·</span><a href="https://cloud.aidodo.kr/account/?site=b2b">cloud.aidodo.kr/account</a><span>·</span><span>주식회사 케이알시스 (KRSYS Inc.)</span></div></footer>';
  }

  // ── 게이트(로그인·역할 없음) ──────────────────────────
  function loginUrl() {
    return ACCOUNT + "?site=b2b&role=" + encodeURIComponent(role) + "&next=" + encodeURIComponent(location.href);
  }
  function gate(kind, extra) {
    var title = kind === "login" ? t("loginTitle") : t("roleTitle", { role: roleName() });
    var body = kind === "login" ? t("loginBody") : t("roleBody");
    var btn = kind === "login"
      ? '<a class="btn btn-primary" href="' + loginUrl() + '">' + esc(t("loginBtn")) + "</a>"
      : '<button type="button" class="btn btn-primary" id="addRoleBtn">' + esc(t("roleBtn", { role: roleName() })) + "</button> " +
        '<a class="btn btn-ghost" href="' + loginUrl() + '">' + esc(t("loginBtn")) + "</a>";
    return '<div class="card pad gate"><div class="icon">' + (kind === "login" ? "🔒" : "＋") + "</div>" +
      "<h1>" + esc(title) + "</h1><p>" + esc(body) + "</p><div class=\"actions\" style=\"justify-content:center\">" + btn + "</div>" +
      (extra ? '<p class="mono" style="margin-top:14px;font-size:11px;color:#8a95a8">' + esc(extra) + "</p>" : "") +
      "</div>";
  }

  // ── 공급사 화면 ──────────────────────────────────────
  function supplierView(data) {
    var st = data.stats || {};
    var rows = (data.offers || []).map(function (o) {
      var tiers = o.fobUsd ? Object.keys(o.fobUsd).map(function (q) { return Number(q).toLocaleString() + " → " + money(o.fobUsd[q]); }).join(" · ") : "—";
      return '<tr><td class="sku" data-l="' + esc(t("thSku")) + '">' + esc(o.sku || "—") + (o.demo ? ' <span class="demo">DEMO</span>' : "") + "</td>" +
        '<td data-l="' + esc(t("thItem")) + '">' + esc(o.title || "") + (o.titleEn ? '<div class="tier">' + esc(o.titleEn) + "</div>" : "") + "</td>" +
        '<td class="num" data-l="' + esc(t("thMoq")) + '">' + esc(o.moq == null ? "—" : Number(o.moq).toLocaleString()) + "</td>" +
        '<td class="tier" data-l="' + esc(t("thFob")) + '">' + esc(tiers) + "</td>" +
        '<td class="num" data-l="' + esc(t("thFloor")) + '"><span class="floor">' + esc(money(o.floorUsd)) + '</span> <span class="private-tag">' + esc(lang === "en" ? "PRIVATE" : "내부") + "</span></td>" +
        '<td class="num" data-l="' + esc(t("thLead")) + '">' + esc(o.leadTimeDays == null ? "—" : o.leadTimeDays + "d") + "</td>" +
        '<td class="tier" data-l="' + esc(t("thNote")) + '">' + esc(o.note || "") + "</td></tr>";
    }).join("");

    var rfqRows = (data.rfqs || []).map(function (r) {
      return '<div class="row"><div class="main"><div class="t">' + esc(r.category || r.vertical || "RFQ") + " · " + esc(r.market || "—") + "</div>" +
        '<div class="meta">' + esc(r.alias || t("thAlias")) + " · " + esc(r.quantity || "—") + (r.hasMessage ? " · " + esc(t("hasMsg")) : "") + "</div></div>" +
        '<div class="side">' + statusBadge(r.status) + '<span class="tier">' + esc(fmtDate(r.receivedAt)) + '</span><span class="tier">' + esc(t("masked")) + "</span></div></div>";
    }).join("");

    return hero(data) +
      '<div class="kpis">' +
        '<div class="kpi gold"><div class="k">' + esc(t("kOffers")) + '</div><div class="v">' + esc(st.offers == null ? 0 : st.offers) + '</div><div class="s">' + esc(t("kOffersS")) + "</div></div>" +
        '<div class="kpi accent"><div class="k">' + esc(t("kRfqs")) + '</div><div class="v">' + esc(st.matchedRfqs == null ? 0 : st.matchedRfqs) + '</div><div class="s">' + esc(t("kRfqsS")) + "</div></div>" +
        '<div class="kpi"><div class="k">' + esc(t("kNew")) + '</div><div class="v">' + esc(st.newRfqs == null ? 0 : st.newRfqs) + '</div><div class="s">' + esc(t("kNewS")) + "</div></div>" +
        '<div class="kpi"><div class="k">' + esc(t("kPending")) + '</div><div class="v">' + esc(st.pendingQuotes == null ? 0 : st.pendingQuotes) + '</div><div class="s">' + esc(t("kPendingS")) + "</div></div>" +
      "</div>" +

      '<section class="card sect"><div class="head"><h2>' + esc(t("offers")) + ' <span class="private-tag">' + esc(lang === "en" ? "SUPPLIER ONLY" : "공급사 전용") + '</span></h2><div class="sp"></div><span class="note">' + esc(t("offersNote")) + "</span></div>" +
        (rows
          ? '<div class="tbl-wrap"><table><thead><tr><th>' + esc(t("thSku")) + "</th><th>" + esc(t("thItem")) + '</th><th class="num">' + esc(t("thMoq")) + '</th><th>' + esc(t("thFob")) + '</th><th class="num">' + esc(t("thFloor")) + '</th><th class="num">' + esc(t("thLead")) + "</th><th>" + esc(t("thNote")) + "</th></tr></thead><tbody>" + rows + "</tbody></table></div>"
          : '<div class="empty"><b>' + esc(t("noOffers")) + "</b>" + esc(t("noOffersB")) + "</div>") +
      "</section>" +

      '<section class="card sect"><div class="head"><h2>' + esc(t("rfqs")) + '</h2><div class="sp"></div><span class="note">' + esc(t("rfqsNote")) + "</span></div>" +
        (rfqRows ? '<div class="list">' + rfqRows + "</div>" : '<div class="empty"><b>' + esc(t("noRfqs")) + "</b>" + esc(t("noRfqsB")) + "</div>") +
      "</section>" + boundaryOf(data);
  }

  // ── 바이어 화면 ──────────────────────────────────────
  function buyerView(data) {
    var st = data.stats || {};
    var my = (data.rfqs || []).map(function (r) {
      return '<div class="row"><div class="main"><div class="t">' + esc(r.category || r.vertical || "RFQ") + " · " + esc(r.market || "—") + "</div>" +
        '<div class="meta">' + esc(r.quantity || "—") + (r.message ? " · " + esc(String(r.message).slice(0, 110)) : "") + "</div></div>" +
        '<div class="side">' + statusBadge(r.status) + '<span class="tier">' + esc(fmtDate(r.submittedAt)) + "</span></div></div>";
    }).join("");

    var offers = (data.publicOffers || []).map(function (o) {
      var tiers = (o.priceTiers || []).map(function (x) { return Number(x.qty).toLocaleString() + " → " + money(x.priceUsd); }).join(" · ");
      return '<tr><td class="sku" data-l="' + esc(t("thSku")) + '">' + esc(o.sku || "—") + (o.demo ? ' <span class="demo">DEMO</span>' : "") + "</td>" +
        '<td data-l="' + esc(t("thItem")) + '">' + esc(o.title || "") + (o.titleEn ? '<div class="tier">' + esc(o.titleEn) + "</div>" : "") + "</td>" +
        '<td class="num" data-l="' + esc(t("thMoq")) + '">' + esc(o.moq == null ? "—" : Number(o.moq).toLocaleString()) + "</td>" +
        '<td class="num" data-l="' + esc(t("thFrom")) + '"><b>' + esc(money(o.priceFromUsd)) + "</b></td>" +
        '<td class="tier" data-l="' + esc(t("thTiers")) + '">' + esc(tiers || "—") + "</td>" +
        '<td class="num" data-l="' + esc(t("thLead")) + '">' + esc(o.leadTimeDays == null ? "—" : o.leadTimeDays + "d") + "</td></tr>";
    }).join("");

    return hero(data) +
      '<div class="kpis">' +
        '<div class="kpi accent"><div class="k">' + esc(t("kMyRfqs")) + '</div><div class="v">' + esc(st.rfqs == null ? 0 : st.rfqs) + '</div><div class="s">' + esc(t("kMyRfqsS")) + "</div></div>" +
        '<div class="kpi"><div class="k">' + esc(t("kQuoted")) + '</div><div class="v">' + esc(st.quoted == null ? 0 : st.quoted) + '</div><div class="s">' + esc(t("kQuotedS")) + "</div></div>" +
        '<div class="kpi"><div class="k">' + esc(t("kSamples")) + '</div><div class="v">' + esc(st.samples == null ? 0 : st.samples) + '</div><div class="s">' + esc(t("kSamplesS")) + "</div></div>" +
        '<div class="kpi"><div class="k">' + esc(t("kShips")) + '</div><div class="v">' + esc(st.shipments == null ? 0 : st.shipments) + '</div><div class="s">' + esc(t("kShipsS")) + "</div></div>" +
      "</div>" +

      '<section class="card sect"><div class="head"><h2>' + esc(t("myRfqs")) + '</h2><div class="sp"></div><span class="note">' + esc(t("myRfqsNote")) + "</span></div>" +
        (my ? '<div class="list">' + my + "</div>"
            : '<div class="empty"><b>' + esc(t("noMyRfqs")) + "</b>" + esc(t("noMyRfqsB")) +
              '<div class="actions"><a class="btn btn-primary btn-sm" href="/#inquiry">' + esc(t("goInquiry")) + "</a></div></div>") +
      "</section>" +

      '<section class="card sect"><div class="head"><h2>' + esc(t("offersPublic")) + ' <span class="badge">' + esc(lang === "en" ? "no floor price" : "하한가 없음") + '</span></h2><div class="sp"></div><span class="note">' + esc(t("offersPublicNote")) + "</span></div>" +
        (offers
          ? '<div class="tbl-wrap"><table><thead><tr><th>' + esc(t("thSku")) + "</th><th>" + esc(t("thItem")) + '</th><th class="num">' + esc(t("thMoq")) + '</th><th class="num">' + esc(t("thFrom")) + "</th><th>" + esc(t("thTiers")) + '</th><th class="num">' + esc(t("thLead")) + "</th></tr></thead><tbody>" + offers + "</tbody></table></div>"
          : '<div class="empty"><b>' + esc(t("noOffers")) + "</b>" + esc(t("noOffersB")) + "</div>") +
      "</section>" +

      '<section class="card sect"><div class="head"><h2>' + esc(t("samples")) + "</h2></div>" +
        '<div class="empty"><b>' + esc(t("emptySamples")) + "</b>" + esc(t("emptySamplesB")) + "</div></section>" +
      '<section class="card sect"><div class="head"><h2>' + esc(t("ships")) + "</h2></div>" +
        '<div class="empty"><b>' + esc(t("emptyShips")) + "</b>" + esc(t("emptyShipsB")) + "</div></section>" +
      boundaryOf(data);
  }

  // ── 실행 ─────────────────────────────────────────────
  function render(session, data) {
    var root = $("#desk");
    root.innerHTML = header(session) + "<main>" + (role === "supplier" ? supplierView(data) : buyerView(data)) + "</main>" + footer();
    bindCommon();
  }

  function bindCommon() {
    var sel = $("#deskLang");
    if (sel) {
      sel.addEventListener("change", function () {
        try { localStorage.setItem(LANG_KEY, sel.value); } catch (e) { /* noop */ }
        location.reload();
      });
    }
    var reload = $("#deskReload");
    if (reload) reload.addEventListener("click", function () { load(); });
    var addRole = $("#addRoleBtn");
    if (addRole) {
      addRole.addEventListener("click", async function () {
        addRole.disabled = true;
        try {
          var res = await fetch(API + "/v1/account/roles", {
            method: "POST",
            credentials: "include",
            headers: { "Content-Type": "application/json", Accept: "application/json" },
            body: JSON.stringify({ role: role, site: "b2b" })
          });
          if (res.ok) {
            toast(t("roleAdded"));
            setTimeout(function () { location.reload(); }, 700);
            return;
          }
          if (res.status === 401) { location.href = loginUrl(); return; }
          toast(t("loadFail"));
        } catch (e) {
          toast(t("loadFail"));
        }
        addRole.disabled = false;
      });
    }
  }

  async function load() {
    var root = $("#desk");
    if (!root) return;
    var session = null;
    try {
      var sres = await fetch(API + "/v1/account/session?probe=1", { credentials: "include", cache: "no-store", headers: { Accept: "application/json" } });
      if (sres.ok) session = await sres.json().catch(function () { return null; });
    } catch (e) { session = null; }

    var res;
    try {
      res = await fetch(API + "/v1/desk/b2b/" + role, { credentials: "include", cache: "no-store", headers: { Accept: "application/json" } });
    } catch (e) {
      root.innerHTML = header(session) + '<main><div class="card pad gate"><div class="icon">!</div><h1>' + esc(t("errTitle")) + "</h1><p>" + esc(t("errBody")) + '</p><div class="actions" style="justify-content:center"><button class="btn btn-ghost" onclick="location.reload()">' + esc(t("reload")) + "</button></div></div></main>" + footer();
      return;
    }

    if (res.status === 401) {
      root.innerHTML = header(session) + "<main>" + gate("login") + "</main>" + footer();
      return;
    }
    var data = await res.json().catch(function () { return null; });
    if (res.status === 403 && inferApiError(data) === "role_not_permitted") {
      root.innerHTML = header(session) + "<main>" + gate("role") + "</main>" + footer();
      bindCommon();
      return;
    }
    if (!res.ok || !data || !data.ok) {
      root.innerHTML = header(session) + '<main><div class="card pad gate"><div class="icon">!</div><h1>' + esc(t("errTitle")) + "</h1><p>" + esc(t("errBody")) +
        '</p><p class="mono" style="font-size:11px">HTTP ' + esc(res.status) + " " + esc(inferApiError(data)) + "</p></div></main>" + footer();
      return;
    }
    render(session, data);
  }

  load();
})();
