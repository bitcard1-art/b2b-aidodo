/* AIDODO Global Trade — AI 사전 조율 (PANC × 피클) · 실서버 연동. 2026-12-17.
   ────────────────────────────────────────────────────────────────
   예전에는 브라우저 안에서 데모 숫자만 돌렸다. 지금은 실제 백엔드가 한다.

     GET  https://api.aidodo.kr/v1/b2b/pre-negotiation/presets
          7개 수출 업종의 담당 판크 명함 · MOQ · 납기 · 수량 구간 단가 · PPR 공개 기준
     POST https://api.aidodo.kr/v1/b2b/pre-negotiation
          조율 1회 — commit:false(기본)이면 아무것도 저장하지 않는다(원장 무변경)
     POST https://api.aidodo.kr/v1/b2b/pre-negotiation/commit
          같은 입력으로 문의 · 영업기회(OPP) · 가견적 초안(QT) · TRACE 등록.
          「이 합의안으로 문의 시작」을 실제 사용자가 회사명·이메일과 함께 누를 때만 부른다.

   지키는 선
     · 이 화면이 만드는 것은 '합의안'이지 견적·계약이 아니다. 가격·납기 확정은 대표 승인 뒤에만 나간다.
     · 업종별 내부 하한가는 서버가 판정에만 쓰고 응답에 싣지 않는다(화면도 만들지 않는다).
     · 매장·에이전시 사례는 뺐다. 7개 수출 업종만 다룬다.
   ──────────────────────────────────────────────────────────────── */
(function () {
  "use strict";

  var root = document.getElementById("pnLab");
  if (!root) return;

  var API = String(window.B2B_API || "https://api.aidodo.kr").replace(/\/+$/, "");
  var EP_PRESETS = API + "/v1/b2b/pre-negotiation/presets";
  var EP_RUN = API + "/v1/b2b/pre-negotiation";
  var EP_COMMIT = API + "/v1/b2b/pre-negotiation/commit";

  var tabsEl = document.getElementById("pnTabs");
  var partiesEl = document.getElementById("pnParties");
  var controlsEl = document.getElementById("pnControls");
  var logEl = document.getElementById("pnLog");
  var docEl = document.getElementById("pnDoc");
  var statusEl = document.getElementById("pnStatus");
  var replayBtn = document.getElementById("pnReplay");

  var reduceMotion = false;
  try { reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches; } catch (e) {}

  function lang() {
    var l = document.documentElement.getAttribute("lang") || "ko";
    return l.indexOf("en") === 0 ? "en" : "ko";
  }
  function T(ko, en) { return lang() === "ko" ? ko : en; }
  function pick(ko, en) { return lang() === "ko" ? (ko || en) : (en || ko); }

  var state = {
    presets: null,
    verticals: [],
    current: 0,
    values: {},          /* vertical -> {qty, price, lead, split, item} */
    result: null,
    busy: false,
    err: "",
    loaded: false,
    commitOpen: false,
    commitBusy: false,
    commitErr: "",
    commitRes: null,
    commitEmail: ""
  };

  /* ---------- helpers ---------- */
  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  }
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function commas(n) {
    var parts = String(n).split(".");
    parts[0] = parts[0].replace(/\B(?=(\d{3})+(?!\d))/g, ",");
    return parts.join(".");
  }
  function money(v, cur) {
    if (v == null || v === "") return "—";
    var n = Number(v);
    if (isNaN(n)) return String(v);
    var s = cur === "KRW" ? "₩" + commas(Math.round(n)) : "$" + n.toFixed(2);
    return s;
  }
  function stamp(iso) {
    if (!iso) return "";
    var d = new Date(iso);
    if (isNaN(d.getTime())) return "";
    try {
      return new Intl.DateTimeFormat(lang() === "ko" ? "ko-KR" : "en-GB", {
        year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit", hour12: false
      }).format(d);
    } catch (e) { return iso.slice(0, 16).replace("T", " "); }
  }

  function setStatus(text, kind) {
    if (!statusEl) return;
    statusEl.innerHTML = text || "";
    statusEl.setAttribute("data-kind", kind || "");
    statusEl.hidden = !text;
  }

  /* ---------- presets ---------- */
  function loadPresets() {
    setStatus(T("서버에서 7개 업종 기준을 불러오는 중…", "Loading the seven export verticals from the server…"), "load");
    return fetch(EP_PRESETS, { headers: { accept: "application/json" } })
      .then(function (r) {
        if (!r.ok) throw new Error("HTTP " + r.status);
        return r.json();
      })
      .then(function (d) {
        if (!d || !Array.isArray(d.verticals) || !d.verticals.length) throw new Error("empty presets");
        state.presets = d;
        state.verticals = d.verticals;
        state.loaded = true;
        state.err = "";
        setStatus("");
        paintTabs();
        paint();
      })
      .catch(function (e) {
        state.err = T("사전 조율 서버에 연결하지 못했습니다", "Could not reach the pre-negotiation server");
        setStatus(
          '<b>' + esc(state.err) + '</b> — ' + esc(String(e && e.message || e)) +
          ' · <button type="button" class="pn-retry" data-pn-retry>' + T("다시 시도", "Retry") + '</button>',
          "err");
        renderFallbackTabs();
      });
  }

  /* 서버가 없을 때도 메뉴는 보이게 — 업종 이름만 로컬 목록으로 그린다(눌러도 서버 호출). */
  var FALLBACK = [
    ["cosmetics", "K-뷰티·화장품 수출 소싱", "K-Beauty & Cosmetics export sourcing"],
    ["semiconductor", "반도체·부품 소싱", "Semiconductor & parts sourcing"],
    ["ingredients", "기능성 원료·소재", "Functional ingredients & materials"],
    ["healthcare", "건강기능식품·헬스케어", "Health supplements & healthcare"],
    ["logistics", "수출 물류·통관", "Export logistics & customs"],
    ["manufacturing", "제조·임가공", "Custom manufacturing & machining"],
    ["compliance", "수출 인증·규제", "Export compliance & certification"]
  ];
  function renderFallbackTabs() {
    if (!tabsEl) return;
    tabsEl.innerHTML = "";
    FALLBACK.forEach(function (f, i) {
      var b = el("button", "pn-tab");
      b.type = "button";
      b.setAttribute("role", "tab");
      b.setAttribute("aria-selected", i === 0 ? "true" : "false");
      b.appendChild(el("span", "pn-tab-n", f[0].toUpperCase()));
      b.appendChild(el("span", "pn-tab-t", T(f[1], f[2])));
      b.addEventListener("click", function () { loadPresets(); });
      tabsEl.appendChild(b);
    });
  }

  /* ---------- tabs ---------- */
  function paintTabs() {
    if (!tabsEl) return;
    tabsEl.innerHTML = "";
    state.verticals.forEach(function (v, i) {
      var b = el("button", "pn-tab");
      b.type = "button";
      b.setAttribute("role", "tab");
      b.setAttribute("aria-selected", i === state.current ? "true" : "false");
      b.appendChild(el("span", "pn-tab-n", (v.code || "") + " · " + (i + 1) + "/" + state.verticals.length));
      b.appendChild(el("span", "pn-tab-t", pick(v.label_ko, v.label_en)));
      b.appendChild(el("span", "pn-tab-s", (v.owner && (pick(v.owner.name_ko, v.owner.name_en) + " · " + pick(v.owner.title_ko, v.owner.title_en))) || ""));
      b.addEventListener("click", function () {
        if (i === state.current) return;
        state.current = i;
        state.commitOpen = false;
        state.commitRes = null;
        state.commitErr = "";
        paintTabs();
        paint();
      });
      tabsEl.appendChild(b);
    });
  }

  /* ---------- values ---------- */
  function valuesOf(v) {
    var key = v.case;
    if (!state.values[key]) {
      var tiers = v.tiers || [];
      var mid = tiers.length ? tiers[Math.min(1, tiers.length - 1)] : null;
      var list = mid ? mid.list : 0;
      state.values[key] = {
        qty: v.moq || (mid ? mid.min_qty : 1000),
        price: list ? Number((list * 0.95).toFixed(2)) : 0,
        lead: v.standard_lead_weeks || 6,
        split: true,
        item: ""
      };
    }
    return state.values[key];
  }

  /* ---------- parties ---------- */
  function paintParties(v) {
    if (!partiesEl) return;
    var owner = v.owner || {};
    partiesEl.innerHTML =
      '<div class="pn-party pn-party--b"><b>' + esc(T("바이어 AI", "Buyer AI")) + '</b><span>' +
        esc(T("내 문의 조건을 등록 · 이 화면", "Registers my terms · this screen")) + '</span></div>' +
      '<span class="pn-vs">AI ⇄ AI</span>' +
      '<div class="pn-party pn-party--s"><b>' + esc(pick(owner.name_ko, owner.name_en)) + '</b><span>' +
        esc(pick(owner.title_ko, owner.title_en)) + '</span></div>';
  }

  /* ---------- controls ---------- */
  function paintControls(v) {
    if (!controlsEl) return;
    var val = valuesOf(v);
    controlsEl.innerHTML = "";

    /* 품목 */
    var c1 = el("div", "pn-ctl");
    var l1 = el("label", null, T("품목 · 사양", "Item · spec"));
    var i1 = document.createElement("input");
    i1.type = "text";
    i1.id = "pnItem";
    i1.maxLength = 120;
    i1.placeholder = T("예: 비타민C 세럼 30mL", "e.g. Vitamin C serum 30 mL");
    i1.value = val.item;
    i1.addEventListener("input", function () { val.item = i1.value; schedule(); });
    l1.setAttribute("for", "pnItem");
    c1.appendChild(l1); c1.appendChild(i1);
    controlsEl.appendChild(c1);

    /* 수량 */
    var c2 = el("div", "pn-ctl");
    var l2 = el("label", null, T("수량", "Quantity"));
    var s2 = document.createElement("select");
    s2.id = "pnQty";
    (v.tiers || []).forEach(function (t) {
      var o = document.createElement("option");
      o.value = t.min_qty;
      o.textContent = commas(t.min_qty) + (v.unit_ko ? " " + (lang() === "ko" ? v.unit_ko : v.unit_en) : "") +
        " · " + pick(t.tier_ko, t.tier_en) + " · " + money(t.list, v.base_currency);
      if (String(t.min_qty) === String(val.qty)) o.selected = true;
      s2.appendChild(o);
    });
    if (!(v.tiers || []).length) {
      var o0 = document.createElement("option");
      o0.value = val.qty; o0.textContent = commas(val.qty);
      s2.appendChild(o0);
    }
    s2.addEventListener("change", function () {
      val.qty = Number(s2.value);
      schedule();
    });
    l2.setAttribute("for", "pnQty");
    c2.appendChild(l2); c2.appendChild(s2);
    controlsEl.appendChild(c2);

    /* 희망 단가 */
    var c3 = el("div", "pn-ctl");
    var l3 = el("label", null, T("희망 단가 (FOB)", "Target unit price (FOB)"));
    var i3 = document.createElement("input");
    i3.type = "number";
    i3.id = "pnPrice";
    i3.min = "0";
    i3.step = "0.01";
    i3.inputMode = "decimal";
    i3.value = val.price;
    i3.addEventListener("input", function () {
      val.price = i3.value === "" ? 0 : Number(i3.value);
      schedule();
    });
    l3.setAttribute("for", "pnPrice");
    c3.appendChild(l3); c3.appendChild(i3);
    c3.appendChild(el("p", "pn-ctl-hint", T("수량 구간 제시 단가 아래로 두면 보류·거절로 판정됩니다.", "Below the tier quote, the item is held or refused.")));
    controlsEl.appendChild(c3);

    /* 납기 */
    var c4 = el("div", "pn-ctl");
    var l4 = el("label", null, T("희망 납기(주)", "Lead time (weeks)"));
    var s4 = document.createElement("select");
    s4.id = "pnLead";
    [2, 4, 6, 8, 10, 12, 16].forEach(function (w) {
      var o = document.createElement("option");
      o.value = w;
      o.textContent = T(w + "주", w + " weeks") + (w === v.standard_lead_weeks ? T(" · 표준", " · standard") : "");
      if (w === val.lead) o.selected = true;
      s4.appendChild(o);
    });
    s4.addEventListener("change", function () { val.lead = Number(s4.value); schedule(); });
    l4.setAttribute("for", "pnLead");
    c4.appendChild(l4); c4.appendChild(s4);
    controlsEl.appendChild(c4);

    /* 분할 선적 */
    var c5 = el("div", "pn-ctl pn-ctl--seg");
    var cap = el("span", "pn-ctl-lab", T("분할 선적", "Split shipment"));
    var grp = el("div", "pn-seg");
    grp.setAttribute("role", "radiogroup");
    [["1", T("허용", "Allowed")], ["0", T("불가", "Not allowed")]].forEach(function (opt) {
      var id = "pnSplit_" + opt[0];
      var input = document.createElement("input");
      input.type = "radio"; input.name = "pnSplit"; input.id = id; input.value = opt[0];
      input.checked = String(val.split ? "1" : "0") === opt[0];
      var lb = document.createElement("label");
      lb.setAttribute("for", id); lb.textContent = opt[1];
      input.addEventListener("change", function () {
        if (!input.checked) return;
        val.split = opt[0] === "1";
        schedule();
      });
      grp.appendChild(input); grp.appendChild(lb);
    });
    c5.appendChild(cap); c5.appendChild(grp);
    controlsEl.appendChild(c5);
  }

  /* ---------- run ---------- */
  var timer = 0;
  function schedule() {
    clearTimeout(timer);
    timer = setTimeout(run, 420);
  }

  function payload(v, val) {
    var obj = {
      vertical: v.case,
      /* 미리보기용 이름 — 저장되지 않는다(commit:false). 실제 회사명은 「문의 시작」에서 받는다. */
      company: T("방문 바이어 (이 화면)", "Visitor buyer (this screen)"),
      item: (val.item || "").trim() || T("사양 미지정", "Spec not specified"),
      qty: Number(val.qty) || v.moq,
      target_price: Number(val.price) || undefined,
      currency: v.base_currency || "USD",
      lead_weeks: Number(val.lead) || undefined,
      allow_split: !!val.split,
      lang: lang(),
      commit: false,
      source: "b2b.aidodo.kr#pre-negotiation",
      agent_name: "AIDODO B2B desk (browser)"
    };
    return obj;
  }

  function run() {
    var v = state.verticals[state.current];
    if (!v) return;
    var val = valuesOf(v);
    state.busy = true;
    setStatus(T("판크 기준으로 조율 중…", "Reconciling on PANC terms…"), "load");
    fetch(EP_RUN, {
      method: "POST",
      headers: { "content-type": "application/json", accept: "application/json" },
      body: JSON.stringify(payload(v, val))
    }).then(function (r) {
      return r.json().catch(function () { return null; }).then(function (d) {
        if (!r.ok || !d || !d.ok) throw new Error((d && (d.message || d.error)) || ("HTTP " + r.status));
        return d;
      });
    }).then(function (d) {
      state.result = d;
      state.err = "";
      setStatus("");
      paintResult(v, d);
    }).catch(function (e) {
      state.err = T("조율 응답을 받지 못했습니다", "No answer from the desk");
      setStatus('<b>' + esc(state.err) + '</b> — ' + esc(String(e && e.message || e)) +
        ' · <button type="button" class="pn-retry" data-pn-retry>' + T("다시 시도", "Retry") + '</button>', "err");
    }).then(function () {
      state.busy = false;
    });
  }

  /* ---------- log ---------- */
  function sideClass(side) {
    if (side === "buyer") return "pn-who--b";
    if (side === "supplier") return "pn-who--s";
    return "pn-who--sys";
  }
  function sideLabel(side) {
    if (side === "buyer") return T("바이어", "BUYER");
    if (side === "supplier") return T("공급사", "DESK");
    return T("세션", "SESSION");
  }
  function tagClass(tag) {
    if (tag === "agreed") return "pn-tag--agree";
    if (tag === "adjusted") return "pn-tag--adjust";
    if (tag === "held") return "pn-tag--hold";
    if (tag === "refused") return "pn-tag--refuse";
    return "";
  }
  function tagLabel(tag) {
    if (tag === "agreed") return T("합의", "agreed");
    if (tag === "adjusted") return T("조정", "adjusted");
    if (tag === "held") return T("보류", "held");
    if (tag === "refused") return T("거절", "refused");
    return tag;
  }

  function paintLog(lines, animate) {
    if (!logEl) return;
    logEl.innerHTML = "";
    (lines || []).forEach(function (line, i) {
      var li = el("li", "pn-line");
      li.appendChild(el("span", "pn-who " + sideClass(line.side), sideLabel(line.side)));
      var txt = el("span", "pn-txt", pick(line.text_ko, line.text_en));
      if (line.tag) {
        txt.appendChild(document.createTextNode(" "));
        txt.appendChild(el("span", "pn-tag " + tagClass(line.tag), tagLabel(line.tag)));
      }
      li.appendChild(txt);
      logEl.appendChild(li);
      if (animate) setTimeout(function () { li.classList.add("is-in"); }, 30 + i * 70);
      else li.classList.add("is-in");
    });
    logEl.scrollTop = 0;
  }

  /* ---------- agreement one-pager ---------- */
  function paintDoc(v, d) {
    if (!docEl) return;
    var owner = (d.parties && d.parties.supplier && d.parties.supplier.owner) || v.owner || {};
    var agreed = d.agreed || [];
    var held = (d.held || []).concat(d.refused || []);
    var html = "";

    html += '<div class="pn-doc-head">' +
      '<div class="pn-doc-head-l">' +
        '<p class="pn-doc-kicker">' + esc(T("대표님 승인 요청 · AI 사전 조율", "For the principal · AI pre-negotiation")) + '</p>' +
        '<h3>' + esc(pick(v.label_ko, v.label_en)) + '</h3>' +
        '<p class="pn-doc-meta">' + esc(d.session || "") + ' · ' + esc(stamp(d.generated_at)) + ' · ' +
          esc((d.parties && d.parties.buyer && d.parties.buyer.company) || T("이 화면의 바이어 AI", "buyer AI on this screen")) +
          ' ⇄ ' + esc(pick(owner.name_ko, owner.name_en)) + ' · ' +
          esc(T("로그 " + ((d.log || []).length) + "줄 · 사람 개입 0", (d.log || []).length + " log lines · 0 human interventions")) +
        '</p>' +
      '</div>' +
      '<span class="pn-doc-badge">' + esc(T("양쪽 대표 승인 대기", "Awaiting both principals")) + '</span>' +
    '</div>';

    html += '<div class="pn-doc-cols">';
    html += section(T("합의 항목", "Agreed items"), agreed.length, false, agreed.map(function (r) {
      return { k: pick(r.label_ko, r.label_en), v: pick(r.value_ko, r.value_en) };
    }));
    html += section(T("보류·거절 항목", "Held & refused"), held.length, true, held.map(function (r) {
      return { k: pick(r.label_ko, r.label_en), v: pick(r.value_ko, r.value_en), why: pick(r.why_ko, r.why_en) };
    }));
    html += '</div>';

    /* 가격 근거 · PPR 공개 기준 */
    var pb = d.price_basis || {};
    var tier = pb.tier || {};
    var lines = [];
    lines.push(T("수량 구간 ", "Tier ") + pick(tier.tier_ko, tier.tier_en) +
      (tier.min_qty ? " (" + commas(tier.min_qty) + ")" : "") +
      " · " + T("제시 단가 ", "quote ") + money(pb.list_price, pb.currency) +
      " · " + T("희망 ", "asked ") + money(d.input && d.input.target_price, pb.currency) +
      " · " + (pb.price_agreed ? T("단가 합의", "price agreed") : T("단가 미합의", "price not agreed")));
    lines.push(T("합계 ", "Amount ") + money(pb.quote_amount, pb.currency) + " · " +
      T(d.summary && d.summary.ko ? d.summary.ko : "", d.summary && d.summary.en ? d.summary.en : ""));
    if (d.fx && d.fx.note_ko) lines.push(pick(d.fx.note_ko, d.fx.note_en));
    (d.ppr && (d.ppr.public_lines_ko || d.ppr.public_lines_en) || []).forEach(function (p, i) {
      lines.push(pick((d.ppr.public_lines_ko || [])[i], (d.ppr.public_lines_en || [])[i]));
    });

    html += '<div class="pn-doc-basis">' +
      '<p class="pn-doc-sec-t">' + esc(T("가격 근거 · PPR 공개 기준", "Price basis · PPR disclosure")) + '</p>' +
      '<ul>' + lines.filter(Boolean).map(function (l) { return '<li>' + esc(l) + '</li>'; }).join("") + '</ul>' +
    '</div>';

    html += '<div class="pn-doc-trace">' +
      '<span class="pn-trace-k">TRACE</span>' +
      '<code>' + esc((d.session || "") + " · API v" + (d.api_version || "") + " · mode " + (d.mode || "preview")) + '</code>' +
      '<span class="pn-trace-note">' + esc(T("미리보기입니다 — 아무것도 저장하지 않았습니다. 문의를 시작해야 원장(문의·OPP·QT 초안)에 상정됩니다.",
                                               "This is a preview — nothing is stored. The ledger (inquiry, OPP, QT draft) is written only when you start the inquiry.")) + '</span>' +
    '</div>';

    html += '<p class="pn-doc-sign">' + esc(T("결정은 사람 몫입니다. 양쪽 대표가 승인해야 그다음에 계약과 프로포마 인보이스로 넘어갑니다.",
                                              "The decision stays with a person: both principals approve, then — and only then — do contract and proforma invoice follow.")) + '</p>';

    docEl.innerHTML = html;

    function section(title, count, isHeld, rows) {
      var out = '<section class="pn-doc-sec' + (isHeld ? " pn-doc-sec--held" : "") + '">' +
        '<h4><i class="' + (isHeld ? "warn" : "ok") + '"></i>' + esc(title) + ' <span>' + count + '</span></h4>';
      if (!rows.length) {
        out += '<dl><div><dt>—</dt><dd>' + esc(T("해당 없음", "None")) + '</dd></div></dl>';
        return out + '</section>';
      }
      out += '<dl>' + rows.map(function (r) {
        return '<div><dt>' + esc(r.k) + '</dt><dd>' + esc(r.v) +
          (r.why ? '<em>' + esc(r.why) + '</em>' : '') + '</dd></div>';
      }).join("") + '</dl></section>';
      return out;
    }
  }

  /* ---------- commit (실제 문의 시작) ---------- */
  function commitBlock() {
    var d = state.result;
    if (!d) return "";
    var v = state.verticals[state.current];
    if (state.commitRes) {
      var c = state.commitRes.commit || {};
      return '<div class="pn-commit is-done">' +
        '<p class="pn-commit-h">✓ ' + esc(T("문의가 접수되었습니다", "Inquiry filed")) + '</p>' +
        '<ul class="pn-commit-list">' +
          '<li>' + esc(T("접수번호 ", "Request ")) + '<b>' + esc(c.request_id || c.requestId || "—") + '</b></li>' +
          (c.opp_code ? '<li>' + esc(T("영업기회 ", "Opportunity ")) + '<b>' + esc(c.opp_code) + '</b></li>' : '') +
          (c.quote_no ? '<li>' + esc(T("가견적 초안 ", "Quote draft ")) + '<b>' + esc(c.quote_no) + '</b></li>' : '') +
          '<li>' + esc(T("승인 단계 ", "Approval tier ")) + '<b>' + esc(c.approval_tier || "owner_required") + '</b></li>' +
        '</ul>' +
        '<p class="pn-commit-n">' + esc(T("초안은 대표 승인 전에는 발행·발송되지 않습니다. 진행 상태는 접수번호와 이메일로 /status/ 에서 확인합니다.",
                                          "The draft is not issued or sent until the principal approves. Track it with the request id and email on /status/.")) + '</p>' +
        '<a class="btn btn-primary btn-sm" href="/status/?request_id=' + encodeURIComponent(c.request_id || "") + '&email=' + encodeURIComponent(state.commitEmail || "") + '">' +
          esc(T("진행조회·문서함 열기 ↗", "Open case status & documents ↗")) + '</a>' +
      '</div>';
    }
    if (!state.commitOpen) {
      return '<div class="pn-commit">' +
        '<button type="button" class="btn btn-primary" data-pn-commit-open>' + esc(T("이 합의안으로 문의 시작", "Start an inquiry with this agreement")) + '</button>' +
        '<p class="pn-commit-n">' + esc(T("누르면 회사명·이메일을 받고, 그때 처음으로 데스크 원장에 문의·영업기회·가견적 초안이 상정됩니다. 그 전까지는 아무것도 저장되지 않습니다.",
                                          "It asks for your company and email, and only then writes the inquiry, opportunity and quote draft to the desk ledger. Until then nothing is stored.")) + '</p>' +
      '</div>';
    }
    return '<form class="pn-commit is-open" data-pn-commit-form novalidate>' +
      '<p class="pn-commit-h">' + esc(T("문의 시작 — 회사명과 이메일", "Start the inquiry — company and email")) + '</p>' +
      '<div class="pn-commit-grid">' +
        '<label>' + esc(T("회사명 *", "Company *")) + '<input type="text" id="pnCompany" name="company" autocomplete="organization" required></label>' +
        '<label>' + esc(T("이메일 *", "Email *")) + '<input type="email" id="pnEmail" name="email" autocomplete="email" required></label>' +
      '</div>' +
      '<p class="pn-commit-n">' + esc(T("업종 ", "Vertical ")) + '<b>' + esc(pick(v.label_ko, v.label_en)) + '</b> · ' +
        esc(T("합의안 ", "Agreement ")) + '<b>' + esc(d.session || "") + '</b></p>' +
      (state.commitErr ? '<p class="pn-commit-err">' + esc(state.commitErr) + '</p>' : '') +
      '<div class="pn-commit-acts">' +
        '<button type="submit" class="btn btn-primary" data-pn-commit-submit' + (state.commitBusy ? " disabled" : "") + '>' +
          esc(state.commitBusy ? T("상정 중…", "Filing…") : T("이 합의안으로 문의 접수", "File this inquiry")) + '</button>' +
        '<button type="button" class="btn btn-outline" data-pn-commit-cancel>' + esc(T("취소", "Cancel")) + '</button>' +
      '</div>' +
    '</form>';
  }

  function paintCommit() {
    var host = document.getElementById("pnCommit");
    if (!host) return;
    host.innerHTML = commitBlock();
  }

  function submitCommit(form) {
    var d = state.result;
    var v = state.verticals[state.current];
    if (!d || !v) return;
    var company = (form.querySelector("#pnCompany").value || "").trim();
    var email = (form.querySelector("#pnEmail").value || "").trim();
    if (!company || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) {
      state.commitErr = T("회사명과 이메일을 확인해 주세요.", "Please check the company name and email.");
      paintCommit();
      return;
    }
    var val = valuesOf(v);
    var body = payload(v, val);
    body.commit = true;
    body.company = company;
    body.email = email;
    state.commitBusy = true;
    state.commitErr = "";
    paintCommit();
    fetch(EP_COMMIT, {
      method: "POST",
      headers: { "content-type": "application/json", accept: "application/json" },
      body: JSON.stringify(body)
    }).then(function (r) {
      return r.json().catch(function () { return null; }).then(function (j) {
        if (!r.ok || !j || !j.ok) throw new Error((j && (j.message || j.error)) || ("HTTP " + r.status));
        return j;
      });
    }).then(function (j) {
      state.commitRes = j;
      state.commitEmail = email;
      state.commitOpen = false;
      state.commitBusy = false;
      paintCommit();
    }).catch(function (e) {
      state.commitBusy = false;
      state.commitErr = T("접수하지 못했습니다 — ", "Could not file it — ") + String(e && e.message || e);
      paintCommit();
    });
  }

  /* ---------- paint ---------- */
  function paint() {
    var v = state.verticals[state.current];
    if (!v) return;
    paintParties(v);
    paintControls(v);
    paintCommit();
    run();
  }

  function paintResult(v, d) {
    if (d.case && d.case !== v.case) return;   /* 늦게 도착한 다른 업종 응답은 버린다 */
    paintLog(d.log, !reduceMotion);
    paintDoc(v, d);
    paintCommit();
  }

  /* ---------- events ---------- */
  document.addEventListener("click", function (e) {
    var t = e.target;
    if (!t || !t.closest || !root.contains(t)) return;
    if (t.closest("[data-pn-retry]")) {
      e.preventDefault();
      if (!state.loaded) loadPresets();
      else run();
      return;
    }
    if (t.closest("[data-pn-commit-open]")) {
      e.preventDefault();
      state.commitOpen = true;
      state.commitErr = "";
      paintCommit();
      var inp = document.getElementById("pnCompany");
      if (inp) inp.focus();
      return;
    }
    if (t.closest("[data-pn-commit-cancel]")) {
      e.preventDefault();
      state.commitOpen = false;
      state.commitErr = "";
      paintCommit();
      return;
    }
  });
  document.addEventListener("submit", function (e) {
    var f = e.target;
    if (f && f.matches && f.matches("[data-pn-commit-form]")) {
      e.preventDefault();
      submitCommit(f);
    }
  });

  if (replayBtn) {
    replayBtn.addEventListener("click", function () { run(); });
  }
  document.addEventListener("b2b:lang", function () {
    if (!state.loaded) { renderFallbackTabs(); return; }
    paintTabs();
    paintParties(state.verticals[state.current]);
    paintControls(state.verticals[state.current]);
    if (state.result) {
      paintLog(state.result.log, false);
      paintDoc(state.verticals[state.current], state.result);
      paintCommit();
      /* 문구는 서버가 ko/en 두 벌로 주지만 미리보기 회사명 같은 입력값은 다시 받아야 맞는다. */
      schedule();
    }
  });

  /* ---------- first sight ---------- */
  var started = false;
  function start() {
    if (started) return;
    started = true;
    loadPresets();
  }
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { io.disconnect(); start(); }
      });
    }, { rootMargin: "200px 0px", threshold: 0.02 });
    io.observe(root);
    setTimeout(start, 3000);
  } else {
    start();
  }
})();
