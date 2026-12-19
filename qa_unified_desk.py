#!/usr/bin/env python3
"""b2b.aidodo.kr 내 B2B MY (공급+바이어 통합 데스크) 로컬 QA — API 응답 고정.

검사: /my/ · /supplier/ · /buyer/ (같은 통합 데스크, 기본 섹션만 다름) · 비로그인 게이트 ·
      공급+바이어 한 화면(통합 현황) · 공급 탭(내 단가표·하한가·RFQ) · 바이어 탭(내 RFQ·공개 단가 밴드·하한가 미노출) ·
      역할 없음(403) → 역할 추가 · 관리자 미리보기 · KO/EN · 1440/390 가로 넘침 0 · 콘솔/페이지 에러 0.
"""
import json, os, functools, http.server, socketserver, threading

os.environ.setdefault("LD_LIBRARY_PATH", "/workspace/.libs/ext/usr/lib/x86_64-linux-gnu")
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
PORT = 8132
CHROME = "/workspace/tools/chrome-headless-shell-linux64/chrome-headless-shell"
OUT = os.path.join(ROOT, "screenshots", "unified-desk")
os.makedirs(OUT, exist_ok=True)

SESSION = {"authenticated": True, "user": {"name": "김대표", "email": "qa-desk@example.com", "role": "supplier"}}

SUPPLIER = {
    "ok": True, "authenticated": True, "role": "supplier", "preview": False,
    "supplier": {"key": "qa-supplier", "name": "QA 제조", "vertical": "cosmetics", "demo": True},
    "registrationRequired": False,
    "offers": [
        {"sku": "QA-COS-001", "title": "수분 크림 50ml", "titleEn": "Moisture Barrier Cream 50ml", "unit": "개", "moq": 3000,
         "floorUsd": 1.58, "targetMarginPct": 7, "fobUsd": {"3000": 2.4, "10000": 1.95}, "leadTimeDays": 45,
         "note": "샘플 2개 무상", "demo": True},
    ],
    "rfqs": [
        {"id": "r1", "alias": "바****", "market": "VN", "category": "K-Beauty & Cosmetics", "quantity": "5000 개",
         "receivedAt": "2026-12-17T10:02:43Z", "status": "new", "hasMessage": True},
        {"id": "r2", "alias": "수****", "market": "ID", "category": "K-Beauty & Cosmetics", "quantity": "2000 개",
         "receivedAt": "2026-12-16T09:00:00Z", "status": "screening", "hasMessage": False},
    ],
    "stats": {"offers": 1, "matchedRfqs": 2, "newRfqs": 1, "pendingQuotes": 1},
    "boundary": {"role": "supplier", "visible": ["내 제품·MOQ", "내부 하한가"], "hidden": ["다른 공급사의 단가표"]},
    "generatedAt": "2026-12-19T01:00:00Z", "apiVersion": "1.0.0",
}

BUYER = {
    "ok": True, "authenticated": True, "role": "buyer", "preview": False,
    "buyer": {"email": "qa-desk@example.com"},
    "rfqs": [
        {"id": "b1", "company": "QA 수입사", "category": "K-Beauty & Cosmetics", "market": "베트남", "quantity": "1000 개",
         "message": "세럼 견적 요청합니다.", "submittedAt": "2026-12-18T02:00:00Z", "status": "quoted"},
    ],
    "publicOffers": [
        {"sku": "QB-PUB-001", "title": "세럼 30ml", "moq": 1000, "priceFromUsd": 3.2,
         "priceTiers": [{"qty": 1000, "priceUsd": 3.6}, {"qty": 5000, "priceUsd": 3.2}], "leadTimeDays": 21, "demo": True},
    ],
    "samples": [], "shipments": [],
    "stats": {"rfqs": 1, "quoted": 1, "samples": 0, "shipments": 0},
    "boundary": {"role": "buyer", "visible": ["내 견적 요청"], "hidden": ["공급사 내부 하한가"]},
    "generatedAt": "2026-12-19T01:00:00Z", "apiVersion": "1.0.0",
}


class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def serve():
    handler = functools.partial(Handler, directory=ROOT)
    socketserver.ThreadingTCPServer.allow_reuse_address = True
    httpd = socketserver.ThreadingTCPServer(("127.0.0.1", PORT), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def main():
    httpd = serve()
    res = {"checks": [], "fail": [], "console_errors": [], "expected_console": [], "page_errors": []}

    def check(name, cond, detail=""):
        res["checks"].append({"name": name, "ok": bool(cond), "detail": str(detail)[:300]})
        if not cond:
            res["fail"].append(name)
        print(("PASS " if cond else "FAIL ") + name + ((" :: " + str(detail)[:200]) if detail and not cond else ""))

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox", "--disable-dev-shm-usage"])

        def new_page(path, vp=None, lang="ko", authed=True, roles=("supplier", "buyer"), admin=False):
            ctx = browser.new_context(viewport=vp or {"width": 1440, "height": 900}, device_scale_factor=1)
            page = ctx.new_page()

            def on_console(m):
                if m.type != "error":
                    return
                t = m.text[:200]
                if "status of 401" in t or "status of 403" in t:
                    res["expected_console"].append(t)
                else:
                    res["console_errors"].append(t)
            page.on("console", on_console)
            page.on("pageerror", lambda e: res["page_errors"].append(str(e)[:200]))

            roles_state = {"roles": list(roles)}

            def session_route(route, request=None):
                route.fulfill(status=200, content_type="application/json", body=json.dumps(SESSION if authed else {"authenticated": False}))
            page.route("**/v1/account/session*", session_route)

            def desk_role(role, data):
                def h(route, request=None):
                    if not authed:
                        route.fulfill(status=401, content_type="application/json", body=json.dumps({"ok": False, "authenticated": False, "error": "not_authenticated"}))
                        return
                    if admin or role in roles_state["roles"]:
                        d = json.loads(json.dumps(data))
                        d["preview"] = bool(admin)
                        route.fulfill(status=200, content_type="application/json", body=json.dumps(d))
                    else:
                        route.fulfill(status=403, content_type="application/json", body=json.dumps({"ok": False, "authenticated": True, "error": "role_not_permitted", "wanted": role}))
                return h
            page.route("**/v1/desk/b2b/supplier*", desk_role("supplier", SUPPLIER))
            page.route("**/v1/desk/b2b/buyer*", desk_role("buyer", BUYER))

            def roles_route(route, request=None):
                if request is not None and request.method == "POST":
                    try:
                        body = json.loads(request.post_data or "{}")
                    except Exception:
                        body = {}
                    r = body.get("role")
                    if r and r not in roles_state["roles"]:
                        roles_state["roles"].append(r)
                route.fulfill(status=200, content_type="application/json", body=json.dumps({"ok": True, "roles": roles_state["roles"]}))
            page.route("**/v1/account/roles*", roles_route)

            page.goto(f"http://127.0.0.1:{PORT}{path}", wait_until="domcontentloaded", timeout=60000)
            page.wait_for_timeout(1200)
            return ctx, page

        # ── A. /my/ 통합 현황 (1440 · KO · 양쪽 역할) ───────────────
        ctx, page = new_page("/my/")
        body = page.locator("body").inner_text()
        check("A1 /my/ 통합 제목·칩", "내 B2B MY" in body and "공급 + 바이어 통합" in body, body[:200])
        check("A2 탭 3개", page.locator(".um-tabs [data-umtab]").count() == 3, page.locator(".um-tabs [data-umtab]").all_inner_texts())
        check("A3 통합 현황 — 공급·바이어 두 카드", page.locator(".um-side").count() == 2)
        ov = page.locator(".um-panel").inner_text()
        check("A4 공급 카드 수치(단가표 1 · 맞는 RFQ 2)", "1" in page.locator("[data-um-side='supply']").inner_text() and "2" in page.locator("[data-um-side='supply']").inner_text(), page.locator("[data-um-side='supply']").inner_text()[:200])
        check("A5 바이어 카드 수치(내 RFQ 1)", "1" in page.locator("[data-um-side='buy']").inner_text())
        check("A6 진행 상태 — 공급·바이어 모두", "진행 상태 한눈에" in ov and "K-Beauty & Cosmetics" in ov and "베트남" in ov, ov[:300])
        check("A7 b2b 데스크 바로가기 링크", page.locator("a[href='https://b2b.aidodo.kr/my/?lang=ko']").count() >= 1)
        sw = page.evaluate("() => ({sw: document.documentElement.scrollWidth, iw: innerWidth})")
        check("A8 1440 넘침 0", sw["sw"] <= sw["iw"], sw)
        page.screenshot(path=os.path.join(OUT, "desk-1440-overview.png"), full_page=True)

        # ── B. 공급 탭 ─────────────────────────────────────────────
        page.locator("button[data-umtab='supply']").first.click()
        page.wait_for_timeout(300)
        st = page.locator(".um-panel").inner_text()
        check("B1 공급 탭 — 단가표·하한가(내부)·RFQ", "QA-COS-001" in st and "1.58" in st and "내부" in st and "바****" in st, st[:250])
        check("B2 tab 전환 URL ?section=supply", "section=supply" in page.url, page.url)
        page.screenshot(path=os.path.join(OUT, "desk-1440-supply.png"), full_page=True)
        sw = page.evaluate("() => ({sw: document.documentElement.scrollWidth, iw: innerWidth})")
        check("B3 1440 공급 탭 넘침 0", sw["sw"] <= sw["iw"], sw)

        # ── C. 바이어 탭 ────────────────────────────────────────────
        page.locator("button[data-umtab='buy']").first.click()
        page.wait_for_timeout(300)
        bt = page.locator(".um-panel").inner_text()
        check("C1 바이어 탭 — 내 RFQ·진행 단계", "세럼 견적 요청합니다" in bt and "접수" in bt and "견적" in bt and "성사" in bt)
        check("C2 공개 단가 밴드·하한가 없음", "QB-PUB-001" in bt and "하한가 없음" in bt and "1.58" not in bt)
        page.screenshot(path=os.path.join(OUT, "desk-1440-buy.png"), full_page=True)
        sw = page.evaluate("() => ({sw: document.documentElement.scrollWidth, iw: innerWidth})")
        check("C3 1440 바이어 탭 넘침 0", sw["sw"] <= sw["iw"], sw)
        ctx.close()

        # ── D. /supplier/ · /buyer/ → 같은 통합 데스크 + 기본 섹션 ──
        ctx, page = new_page("/supplier/")
        check("D1 /supplier/ → 통합 데스크 열림(공급 기본)", page.locator(".um-panel").inner_text().find("내 단가표") >= 0 and page.locator("button[data-umtab='supply'].on").count() == 1)
        check("D2 /supplier/ 에서도 바이어 탭 존재", page.locator("button[data-umtab='buy']").count() == 1)
        ctx.close()
        ctx, page = new_page("/buyer/")
        check("D3 /buyer/ → 통합 데스크 열림(바이어 기본)", "내 견적 요청" in page.locator(".um-panel").inner_text() and page.locator("button[data-umtab='buy'].on").count() == 1)
        check("D4 /buyer/ 에서도 공급 탭 존재", page.locator("button[data-umtab='supply']").count() == 1)
        ctx.close()

        # ── E. 비로그인 게이트 ─────────────────────────────────────
        ctx, page = new_page("/my/", authed=False)
        g = page.locator(".gate").inner_text()
        check("E1 비로그인 → 로그인 게이트", "로그인이 필요합니다" in g and page.locator(".gate a.btn-primary").get_attribute("href").startswith("https://cloud.aidodo.kr/account/?site=b2b&next="), g[:200])
        ctx.close()

        # ── F. 역할 없음(403) → 역할 추가 ─────────────────────────
        ctx, page = new_page("/my/", roles=("supplier",))
        ov = page.locator(".um-panel").inner_text()
        check("F1 바이어 역할 없음 → 추가 버튼", "해외 바이어 역할 추가하기" in ov and page.locator("[data-umact='add-role'][data-role='buyer']").count() == 1, ov[:250])
        page.locator("[data-umact='add-role'][data-role='buyer']").click()
        page.wait_for_timeout(1200)
        check("F2 역할 추가 후 바이어 카드 열림", "1" in page.locator("[data-um-side='buy']").inner_text() and page.locator("[data-um-side='buy'] .gate").count() == 0, page.locator("[data-um-side='buy']").inner_text()[:200])
        ctx.close()

        # ── G. 관리자 미리보기 · EN ─────────────────────────────────
        ctx, page = new_page("/my/", admin=True)
        check("G1 관리자 미리보기 배지", "관리자 미리보기" in page.locator(".hero").inner_text(), page.locator(".hero").inner_text()[:120])
        ctx.close()
        ctx, page = new_page("/my/?lang=en")
        check("G2 EN 제목·탭", "My B2B MY" in page.locator("body").inner_text() and "Supply · sell" in page.locator("body").inner_text() and "Buyer · buy" in page.locator("body").inner_text())
        ctx.close()

        # ── H. 390 모바일 ──────────────────────────────────────────
        ctx, page = new_page("/my/", {"width": 390, "height": 844})
        for tab in ["overview", "supply", "buy"]:
            page.locator(f".um-tabs button[data-umtab='{tab}']").click()
            page.wait_for_timeout(300)
            ovr = page.evaluate("() => ({sw: document.documentElement.scrollWidth, iw: innerWidth})")
            check(f"H 390 {tab} 넘침 0", ovr["sw"] <= ovr["iw"], ovr)
            bad = page.evaluate("""() => {
              const bad = [];
              document.querySelectorAll('.um-panel .private-tag, .um-panel .badge, .um-panel .chip, .um-panel .floor, .um-panel .demo').forEach((p) => {
                const card = p.closest('.card, .row, .kpi, td');
                if (!card) return;
                const cr = card.getBoundingClientRect(), r = p.getBoundingClientRect();
                if (r.right > cr.right + 1 || r.left < cr.left - 1) bad.push({t: p.textContent.slice(0, 20), r: Math.round(r.right), c: Math.round(cr.right)});
              });
              return bad;
            }""")
            check(f"H 390 {tab} 배지 카드 경계 넘침 0", len(bad) == 0, bad[:3])
            page.screenshot(path=os.path.join(OUT, f"desk-390-{tab}.png"), full_page=True)
        ctx.close()

        browser.close()

    res["ok"] = len(res["fail"]) == 0 and len(res["console_errors"]) == 0 and len(res["page_errors"]) == 0
    with open(os.path.join(ROOT, "qa_unified_desk_result.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    print("TOTAL", len(res["checks"]), "FAIL", len(res["fail"]), "CONSOLE", len(res["console_errors"]), "PAGEERR", len(res["page_errors"]))
    if res["fail"]:
        print("FAILED:", res["fail"])
    if res["console_errors"]:
        print("CONSOLE:", res["console_errors"][:5])
    if res["page_errors"]:
        print("PAGEERR:", res["page_errors"][:5])
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
