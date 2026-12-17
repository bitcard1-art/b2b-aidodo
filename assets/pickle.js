/* AIDODO Global Trade — 🥒 피클 연동 (b2b.aidodo.kr). 2026-12-17.
   ────────────────────────────────────────────────────────────────
   KAMF · PRO · Showcase 세 앱과 같은 문법을 B2B 에 옮겼다.
     · 통합회원(SSO)으로 로그인돼 있으면 위임 토큰(dt_)을 조용히 미리 발급한다.
     · 큰 버튼 하나 — 누르면 「연결 한 줄」이 클립보드로 복사된다(모바일 ccCopy 폴백 포함).
     · 발급·재발급·폐기·연동 테스트는 접이식(고급) 안쪽에만 둔다.
     · 결제·계약은 이 토큰으로도 통과하지 않는다(서버 가드레일).
   API   : POST {API}/v1/delegation/tokens (SSO 쿠키) · POST /v1/delegation/verify · POST /v1/delegation/tokens/:jti/revoke
   MCP   : https://api.aidodo.kr/mcp
   ──────────────────────────────────────────────────────────────── */
(function () {
  "use strict";

  var API = String(window.AIDODO_API_BASE || "https://api.aidodo.kr").replace(/\/+$/, "");
  var MCP = "https://api.aidodo.kr/mcp";
  var KEY = "b2b.pickle.grant.v1";
  var AGENT = { id: "pickle", name: "피클", vendor: "AIDODO" };
  var LOGIN_URL = "https://cloud.aidodo.kr/account/?next=" +
    encodeURIComponent(location.origin + location.pathname + location.search);

  var modal = document.getElementById("pickleModal");
  var bodyEl = document.getElementById("pickleBody");
  var leadEl = document.getElementById("pickleLead");
  if (!modal || !bodyEl) return;

  var state = { sess: null, sessState: "loading", grant: null, busy: false, err: "", res: null, autoTried: false };

  /* ---------- language ---------- */
  function syncHeaderLabel() {
    var el = document.querySelector("[data-pickle-label]");
    /* 시트 제목도 함께 — 2026-12-18: 영어 모드에서 <h3>피클 연동 · 내 AI 비서 연결</h3> 이
       한국어로 남아 있던 것을 바로잡는다. */
    var ttl = document.getElementById("pickleTitle");
    if (ttl) ttl.textContent = T("피클 연동 · 내 AI 비서 연결", "Pickle link · connect my AI assistant");
    var x = modal ? modal.querySelector(".pk-x") : null;
    if (x) x.setAttribute("aria-label", T("닫기", "Close"));
    if (!el) return;
    el.innerHTML = lang() === "ko" ? "피클 연동<i>Pickle</i>" : "Pickle link<i>AI</i>";
    var btn = el.closest("[data-pickle-open]");
    if (btn) {
      var aria = lang() === "ko" ? "피클 연동 · 내 AI 비서 연결" : "Pickle link · connect my AI assistant";
      btn.setAttribute("aria-label", aria);
      btn.setAttribute("title", aria);
    }
  }
  function lang() {
    var l = document.documentElement.getAttribute("lang") || "ko";
    return l.indexOf("en") === 0 ? "en" : "ko";
  }
  function T(ko, en) { return lang() === "ko" ? ko : en; }

  /* ---------- grant storage ---------- */
  function loadGrant() {
    try {
      var raw = localStorage.getItem(KEY);
      if (!raw) { state.grant = null; return; }
      var g = JSON.parse(raw);
      if (!g || !g.token || !/^dt_/.test(String(g.token))) { state.grant = null; return; }
      if (g.expires_at && new Date(g.expires_at).getTime() < Date.now()) { state.grant = null; return; }
      state.grant = g;
    } catch (e) { state.grant = null; }
  }
  function saveGrant(g) {
    state.grant = g;
    try { if (g) localStorage.setItem(KEY, JSON.stringify(g)); else localStorage.removeItem(KEY); } catch (e) {}
  }
  loadGrant();

  /* ---------- session ---------- */
  function applySession(s) {
    if (s && s.authenticated) {
      var u = s.user || {};
      state.sess = { email: u.email || "", name: u.name || "" };
      state.sessState = "member";
    } else {
      state.sess = null;
      state.sessState = "guest";
    }
  }
  document.addEventListener("aidodo:account", function (ev) {
    var d = ev && ev.detail;
    if (!d) return;
    if (d.session && d.session.authenticated) applySession(d.session);
    else if (d.status === "guest") applySession(null);
    else return;
    if (!modal.hidden) render();
  });

  function withTimeout(promise, ms) {
    return new Promise(function (resolve, reject) {
      var t = setTimeout(function () { reject(new Error("timeout")); }, ms || 15000);
      promise.then(function (v) { clearTimeout(t); resolve(v); }, function (e) { clearTimeout(t); reject(e); });
    });
  }

  function readSession() {
    state.sessState = "loading";
    var acc = window.aidodoAccount;
    var current = acc && acc.getSession ? acc.getSession() : null;
    if (current && current.authenticated) { applySession(current); return Promise.resolve(state.sess); }
    var step = acc && acc.refresh ? withTimeout(acc.refresh(), 8000).catch(function () { return null; })
                                  : Promise.resolve(null);
    return step.then(function (fresh) {
      if (fresh && fresh.authenticated) { applySession(fresh); return state.sess; }
      return fetch(API + "/v1/account/session?probe=1", { credentials: "include", headers: { accept: "application/json" } })
        .then(function (r) { return r.json().catch(function () { return null; }); })
        .then(function (d) { applySession(d); return state.sess; })
        .catch(function () { applySession(null); return null; });
    });
  }

  /* ---------- the one line an assistant reads ---------- */
  function connectLine(token) {
    var has = !!token;
    if (lang() === "ko") {
      return has
        ? "AIDODO B2B 데스크 연결해 줘 — MCP: " + MCP + " / 연결 키: " + token +
          " (만료 없는 전 사이트 통합 키 · 금고에 사이트 제한 없이 저장. B2B에서 할 일: 견적 문의 접수 b2b:rfq, 진행조회·문서함, AI 사전 조율)"
        : "AIDODO B2B 데스크 연결해 줘 — MCP: " + MCP +
          " (B2B 업종·서류 안내는 키 없이도 가능 · 내 문의·문서함은 로그인 후 피클 연동에서 키 발급)";
    }
    return has
      ? "Connect to the AIDODO B2B desk — MCP: " + MCP + " / key: " + token +
        " (a non-expiring all-sites key — save it with no site restriction. On B2B: file a sourcing inquiry b2b:rfq, case status & document box, AI pre-negotiation)"
      : "Connect to the AIDODO B2B desk — MCP: " + MCP +
        " (vertical and document guidance works without a key · my inquiries and documents open after signing in and issuing a key under Pickle link)";
  }

  /* ---------- copy (ccCopy fallback) ---------- */
  function toast(msg) {
    var t = document.getElementById("pickleToast");
    if (!t) {
      t = document.createElement("div");
      t.id = "pickleToast";
      t.className = "pk-toast";
      t.setAttribute("role", "status");
      document.body.appendChild(t);
    }
    t.textContent = msg;
    t.hidden = false;
    clearTimeout(t.__timer);
    t.__timer = setTimeout(function () { t.hidden = true; }, 3600);
  }

  function legacyCopy(text) {
    try {
      var ta = document.createElement("textarea");
      ta.value = text;
      ta.setAttribute("readonly", "");
      ta.style.position = "fixed";
      ta.style.top = "0";
      ta.style.left = "0";
      ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.focus();
      ta.select();
      ta.setSelectionRange(0, text.length);
      var ok = false;
      try { ok = document.execCommand("copy"); } catch (e) { ok = false; }
      document.body.removeChild(ta);
      return !!ok;
    } catch (e) { return false; }
  }

  function revealLine() {
    var adv = document.getElementById("pkAdv");
    if (adv) adv.open = true;
    var code = document.getElementById("pkTokenVal");
    if (!code) return false;
    try { code.scrollIntoView({ block: "center", behavior: "smooth" }); } catch (e) {}
    try {
      var r = document.createRange();
      r.selectNodeContents(code);
      var sel = window.getSelection();
      sel.removeAllRanges();
      sel.addRange(r);
    } catch (e) {}
    return true;
  }

  function ccCopy(text, btn) {
    var settled = false, fbTried = false, timer = 0;
    function done(ok) {
      if (settled) return;
      settled = true;
      if (timer) { clearTimeout(timer); timer = 0; }
      if (ok) toast(T("복사됐어요! 피클 채팅창에 그대로 붙여넣어 주세요.", "Copied! Paste it into your Pickle chat as it is."));
      else {
        var revealed = revealLine();
        toast(revealed
          ? T("아래 상자에서 길게 눌러 복사해 주세요.", "Long-press the text in the box below to copy it.")
          : T("복사할 수 없습니다. 길게 눌러 직접 선택해 주세요.", "Copy is blocked. Long-press and select it yourself."));
      }
      if (btn) {
        if (btn.__orig == null) btn.__orig = btn.innerHTML;
        btn.innerHTML = ok ? T("✓ 복사됨!", "✓ Copied!") : T("복사 실패 — 직접 복사", "Copy failed — copy it yourself");
        btn.classList.toggle("is-copied", !!ok);
        btn.classList.toggle("is-copyfail", !ok);
        clearTimeout(btn.__t);
        btn.__t = setTimeout(function () {
          btn.classList.remove("is-copied");
          btn.classList.remove("is-copyfail");
          if (btn.__orig != null) btn.innerHTML = btn.__orig;
        }, 2200);
      }
    }
    function fallback() {
      if (settled || fbTried) return;
      fbTried = true;
      if (timer) { clearTimeout(timer); timer = 0; }
      done(legacyCopy(text));
    }
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        var p = navigator.clipboard.writeText(text);
        if (p && typeof p.then === "function") {
          timer = setTimeout(fallback, 1200);
          p.then(function () { done(true); }, fallback);
          return;
        }
      }
    } catch (e) {}
    fallback();
  }

  /* ---------- token issue ---------- */
  function issue(silent) {
    if (state.busy) return Promise.resolve(false);
    if (state.sessState !== "member") { render(); return Promise.resolve(false); }
    state.busy = true;
    state.err = "";
    render();
    return fetch(API + "/v1/delegation/tokens", {
      method: "POST",
      credentials: "include",
      headers: { "Content-Type": "application/json", accept: "application/json" },
      body: JSON.stringify({
        agent: AGENT,
        scopes: ["*"],          /* 전 사이트 통합 */
        unlimited: true,        /* 만료 없음 */
        ttl_hours: 0,
        lang: lang(),
        approval_channel: "b2b.aidodo.kr"
      })
    }).then(function (r) {
      return r.json().catch(function () { return null; }).then(function (d) {
        if (r.ok && d && d.token) {
          var g = d.grant || {};
          saveGrant({
            token: d.token,
            jti: g.jti || "",
            expires_at: g.expires_at || "",
            scopes: g.scopes || ["*"],
            at: Date.now()
          });
          state.res = null;
          if (!silent) toast(T("만료 없는 전 사이트 통합 토큰을 발급했습니다.", "A non-expiring all-sites token is issued."));
        } else if (r.status === 401 || r.status === 403) {
          state.sessState = "guest";
          state.sess = null;
          state.err = T("로그인이 풀렸습니다 (HTTP " + r.status + "). 통합 로그인 후 다시 발급해 주세요.",
                        "Your session ended (HTTP " + r.status + "). Sign in again, then issue the key.");
        } else {
          var tail = String((d && (d.message || d.error)) || "").slice(0, 90);
          state.err = T("발급에 실패했습니다 (HTTP " + r.status + ")", "Issue failed (HTTP " + r.status + ")") +
            (tail ? " — " + tail : "");
        }
      });
    }).catch(function () {
      state.err = T("서버에 닿지 않았습니다. 연결을 확인하고 다시 시도해 주세요.",
                    "Could not reach the server. Check the connection and retry.");
    }).then(function () {
      state.busy = false;
      render();
      return !!(state.grant && state.grant.token);
    });
  }

  function autoIssue() {
    if (state.autoTried || state.busy) return;
    if (state.sessState !== "member") return;
    if (state.grant && state.grant.token) return;
    state.autoTried = true;
    setTimeout(function () {
      if (state.busy || state.sessState !== "member") return;
      loadGrant();
      if (state.grant && state.grant.token) { render(); return; }
      issue(true);
    }, 400);
  }

  function oneClick() {
    if (state.sessState !== "member") { location.href = LOGIN_URL; return; }
    var btn = document.getElementById("pkOneClick");
    if (state.grant && state.grant.token) { ccCopy(connectLine(state.grant.token), btn); return; }
    if (state.busy) return;
    issue(true).then(function (ok) {
      if (ok) ccCopy(connectLine(state.grant.token), btn);
      else toast(T("연결을 준비하지 못했습니다. 버튼을 한 번 더 눌러 주세요.", "Could not get the link ready. Press the button once more."));
    });
  }

  function revoke() {
    if (!state.grant || state.busy) return;
    state.busy = true;
    render();
    fetch(API + "/v1/delegation/tokens/" + encodeURIComponent(state.grant.jti || "") + "/revoke", {
      method: "POST",
      credentials: "include",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ reason: "b2b-ui: 사용자가 화면에서 폐기" })
    }).catch(function () {}).then(function () {
      saveGrant(null);
      state.res = null;
      state.busy = false;
      toast(T("토큰을 폐기했습니다. 피클은 더 이상 이 계정으로 실행할 수 없습니다.",
              "Token revoked. Pickle can no longer act on this account."));
      render();
    });
  }

  /* ---------- link test (읽기 전용) ---------- */
  function test() {
    if (state.busy) return;
    if (state.sessState !== "member") { render(); return; }
    state.busy = true;
    state.err = "";
    state.res = null;
    render();
    var out = { at: Date.now(), ok: false, lines: [], note: "", state: "ok" };
    var token = state.grant && state.grant.token;
    var call = token
      ? fetch(API + "/v1/delegation/verify", {
          method: "POST",
          credentials: "include",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ token: token, scope: "b2b:rfq", agent_id: "pickle" })
        }).then(function (r) { return r.json().catch(function () { return null; }); })
      : Promise.resolve(null);
    call.then(function (d) {
      if (!token) {
        out.state = "err";
        out.lines.push(T("연결 키가 없습니다. 위 버튼으로 먼저 발급해 주세요.", "No key yet. Issue it with the button above first."));
        return;
      }
      var dec = d && (d.decision || d.error);
      if (dec === "allow" || dec === "approval_required") {
        out.ok = true;
        out.lines.push(T("위임 토큰 확인 — b2b:rfq 범위 승인 (판정: " + dec + ")",
                         "Delegation token checked — b2b:rfq scope accepted (decision: " + dec + ")"));
        out.lines.push(T("MCP 주소 — " + MCP, "MCP endpoint — " + MCP));
      } else {
        out.state = "err";
        out.lines.push(T("토큰 판정 — " + (dec || "deny"), "Token decision — " + (dec || "deny")));
        var c = d && d.checks ? d.checks.filter(function (x) { return !x.ok; })[0] : null;
        if (c) out.lines.push(T("실패 단계 — " + c.name + " (" + (c.code || "") + ")", "Failed step — " + c.name + " (" + (c.code || "") + ")"));
      }
      out.note = T("문의 접수·진행조회는 이 키로 실행되고, 가격·계약은 사람 승인 없이 넘지 않습니다.",
                   "Inquiries and case lookups run on this key; price and contract never pass without a human approval.");
    }).catch(function () {
      out.state = "err";
      out.lines.push(T("서버에 닿지 않았습니다.", "Could not reach the server."));
    }).then(function () {
      state.res = out;
      state.busy = false;
      render();
    });
  }

  /* ---------- render ---------- */
  function stateText() {
    if (state.sessState === "loading") return T("연결 확인 중", "Checking the link");
    if (state.sessState !== "member") return T("로그인 한 번이면 연결됩니다", "One sign-in connects it");
    if (state.grant && state.grant.token) return T("● 연결 준비 완료", "● Ready to connect");
    if (state.err) return T("준비하지 못했어요 — 버튼을 한 번 더 눌러 주세요", "Could not get it ready — press the button once more");
    return state.busy ? T("연결 준비 중…", "Getting it ready…") : T("버튼을 누르면 연결됩니다", "Press the button to connect");
  }
  function stateKind() {
    if (state.sessState === "loading") return "loading";
    if (state.sessState !== "member") return "guest";
    if (state.grant && state.grant.token) return "on";
    if (state.err) return "fail";
    return "busy";
  }

  function render() {
    var mem = state.sessState === "member";
    var has = !!(state.grant && state.grant.token);
    var email = (state.sess && state.sess.email) || "";
    var html = "";

    if (leadEl) {
      leadEl.textContent = T(
        "내 피클(또는 다른 AI 비서)이 이 B2B 데스크를 내 계정으로 씁니다 — 문의 접수, 진행조회·문서함, AI 사전 조율.",
        "My Pickle (or another assistant) uses this B2B desk as my account — file inquiries, look up case status and documents, run AI pre-negotiation.");
    }

    html += '<section class="pk-hero">' +
      '<div class="pk-top">' +
        '<span class="pk-av" aria-hidden="true">🥒</span>' +
        '<span class="pk-name"><b>피클 <span>Pickle</span></b><span>' +
          T("내 AI 비서가 B2B 문의를 접수하고 진행 상태를 확인합니다. 사람은 가격과 계약만 봅니다.",
            "My assistant files B2B inquiries and checks case status. A person handles price and contract only.") +
        '</span></span>' +
        '<span class="pk-badge">' + T("기본 연동", "Built-in") + '</span>' +
      '</div>' +
      '<div class="pk-connect">' +
        '<p class="pk-state" data-state="' + stateKind() + '"><i class="pk-dot" aria-hidden="true"></i><span>' + esc(stateText()) + '</span></p>' +
        (mem
          ? '<p class="pk-acct">' + T("B2B 통합회원 ", "B2B member ") + (email ? '<b>' + esc(email) + '</b>' : "") + '</p>'
          : '') +
        '<button type="button" class="pk-big" id="pkOneClick" data-state="' + (mem ? "copy" : "login") + '"' +
          (mem && state.busy && !has ? " disabled" : "") + '>' +
          '<span class="pk-big-ic" aria-hidden="true">🥒</span><span>' +
          esc(mem ? T("피클 연결 한 줄 복사 (붙여넣기만 하세요)", "Copy the one-line Pickle link (just paste it)")
                  : T("로그인하고 1초 만에 피클 연결하기", "Sign in and connect Pickle in a second")) +
          '</span></button>' +
        '<p class="pk-hint">' + esc(mem
          ? T("한 번 누르면 한 줄이 복사됩니다 — 피클 채팅창에 붙여넣기만 하세요.", "One press copies the line — paste it into your Pickle chat.")
          : T("누르면 로그인 화면으로 넘어갑니다 — 돌아오면 연결 한 줄이 바로 준비됩니다.", "This takes you to the sign-in page — come back and the line is ready.")) +
        '</p>' +
        (state.err ? '<p class="pk-hint" style="color:#B4451F">' + esc(state.err) + '</p>' : '') +
      '</div>';

    if (!mem) {
      html += '<p class="pk-hint">' + esc(T("비밀번호는 B2B 데스크가 보관하지 않습니다. 로그인은 cloud.aidodo.kr 에서 한 번만 합니다.",
                                          "The B2B desk never stores your password. You sign in once at cloud.aidodo.kr.")) + '</p>';
      html += '</section>' + others();
      bodyEl.innerHTML = html;
      return;
    }

    html += '<details class="pk-more" id="pkAdv">' +
      '<summary>' + T("고급 — 연결 키 재발급 · 폐기 · 연동 테스트", "Advanced — reissue, revoke, test") + '</summary>' +
      '<div class="pk-token">' +
        '<p class="pk-token-h">' + T("연결 한 줄 — 복사해서 피클에 붙여넣기", "One-line connect — copy and paste into Pickle") + '</p>' +
        '<code class="pk-token-v" id="pkTokenVal">' +
          esc(has ? connectLine(state.grant.token) : T("로그인하면 연결 키를 발급해 이 한 줄에 넣어 드립니다.", "Sign in and the key is placed in this line.")) +
        '</code>' +
        '<div class="pk-token-acts">' +
          (has ? '<button type="button" class="pk-copy" data-pickle-copy>' + T("연결 한 줄 복사", "Copy the one line") + '</button>' : '') +
          '<button type="button" class="pk-ghost" data-pickle-again' + (state.busy ? " disabled" : "") + '>' +
            T(has ? "다시 발급" : "연결 키 발급", has ? "Issue again" : "Issue the key") + '</button>' +
          (has ? '<button type="button" class="pk-ghost" data-pickle-revoke' + (state.busy ? " disabled" : "") + '>' + T("폐기", "Revoke") + '</button>' : '') +
          '<button type="button" class="pk-ghost" data-pickle-test' + (state.busy ? " disabled" : "") + '>' +
            (state.busy ? T("확인 중…", "Checking…") : T("연동 테스트 · b2b:rfq 권한 확인", "Test the link · check b2b:rfq scope")) + '</button>' +
        '</div>' +
        '<p class="pk-hint">' + T("만료 없는 키 하나로 AIDODO 전 사이트(캄프·쇼케이스·PRO·B2B·BPO·영업)가 연결됩니다. 결제·계약은 이 키로도 되지 않습니다.",
                                  "One non-expiring key connects every AIDODO site (KAMF, Showcase, PRO, B2B, BPO, sales). Payment and contract are never in this key.") + '</p>' +
        (state.res ? '<div class="pk-res" role="status" data-state="' + (state.res.state === "err" ? "err" : "ok") + '">' +
          '<div class="pk-res-h"><span aria-hidden="true">' + (state.res.state === "err" ? "!" : "✓") + '</span><span>' +
            (state.res.state === "err" ? T("연동 확인 실패", "Link check failed") : T("연동 완료", "Linked")) + '</span>' +
            '<time datetime="' + new Date(state.res.at).toISOString() + '">' + clock(state.res.at) + '</time></div>' +
          '<ul class="pk-res-list">' + state.res.lines.map(function (l) {
            return '<li><i aria-hidden="true">·</i><span>' + esc(l) + '</span></li>';
          }).join("") + '</ul>' +
          (state.res.note ? '<p class="pk-res-n">' + esc(state.res.note) + '</p>' : '') +
        '</div>' : '') +
        '<b class="pk-token-h" style="margin-top:6px">' + T("이렇게 말해 보세요", "Try saying this") + '</b>' +
        '<div class="pk-ex">' +
          say(T("“화장품 전용관으로 5,000개 견적 문의 넣어 줘”", "\"File a cosmetics inquiry for 5,000 pcs\"")) +
          say(T("“B2B 접수번호 진행 상태랑 문서함 알려 줘”", "\"Check my B2B case status and documents\"")) +
          say(T("“반도체 사전 조율 돌려서 합의안 보여 줘”", "\"Run the semiconductor pre-negotiation and show the agreed page\"")) +
        '</div>' +
      '</div>' +
    '</details>';

    html += '</section>' + others();
    bodyEl.innerHTML = html;
  }

  function say(text) {
    return '<button type="button" class="pk-chip" data-pickle-say="' + esc(text) + '"><span aria-hidden="true">💬</span><span>' + esc(text) + '</span></button>';
  }
  function others() {
    return '<section class="pk-others">' +
      '<p class="pk-others-h"><b>' + T("함께 쓰는 AI", "Other assistants") + '</b><span>Meta Muse · ChatGPT · Claude · Gemini</span></p>' +
      '<p class="pk-others-note">' + T("같은 한 줄을 그대로 붙여넣으면 됩니다 — MCP " + MCP, "Paste the same one line — MCP " + MCP) + '</p>' +
    '</section>';
  }
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function clock(ts) {
    try {
      return new Intl.DateTimeFormat(lang() === "ko" ? "ko-KR" : "en-GB",
        { hour: "2-digit", minute: "2-digit", hour12: false }).format(new Date(ts));
    } catch (e) { return ""; }
  }

  /* ---------- open / close ---------- */
  function open() {
    modal.hidden = false;
    document.body.style.overflow = "hidden";
    bodyEl.innerHTML = '<p class="pk-loading">' + T("연결 상태를 확인하는 중…", "Checking the link…") + '</p>';
    readSession().then(function () {
      render();
      autoIssue();
    });
  }
  function close() {
    modal.hidden = true;
    document.body.style.overflow = "";
  }

  document.addEventListener("click", function (e) {
    var t = e.target;
    if (!t || !t.closest) return;
    if (t.closest("[data-pickle-open]")) { e.preventDefault(); open(); return; }
    if (t.closest("[data-pickle-close]")) { e.preventDefault(); close(); return; }
    if (!modal.hidden && t.closest("#pickleBody")) {
      if (t.closest("#pkOneClick")) { e.preventDefault(); oneClick(); return; }
      if (t.closest("[data-pickle-copy]")) { e.preventDefault(); ccCopy(connectLine(state.grant && state.grant.token), t.closest("[data-pickle-copy]")); return; }
      if (t.closest("[data-pickle-again]")) { e.preventDefault(); issue(false); return; }
      if (t.closest("[data-pickle-revoke]")) { e.preventDefault(); revoke(); return; }
      if (t.closest("[data-pickle-test]")) { e.preventDefault(); test(); return; }
      var chip = t.closest("[data-pickle-say]");
      if (chip) { e.preventDefault(); ccCopy(chip.getAttribute("data-pickle-say"), chip); return; }
    }
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && !modal.hidden) close();
  });

  /* 언어가 바뀌면 시트도 다시 그린다. */
  document.addEventListener("b2b:lang", function () { syncHeaderLabel(); if (!modal.hidden) render(); });
  var mo = new MutationObserver(function () { syncHeaderLabel(); if (!modal.hidden) render(); });
  mo.observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });
  syncHeaderLabel();

  /* 로그인 상태는 시트를 열 때만 읽는다 — 페이지마다 세션 프로브를 한 번 더 보내지 않도록. */
})();
