#!/usr/bin/env python3
"""b2b.aidodo.kr — 정적 계정 링크(로그인 ↔ B2B MY) · 위젯 B2B MY 표기 · 기본 언어 KO 로컬 QA.

검사: index.html 정적 HTML 에 https://cloud.aidodo.kr/account/?site=b2b&next=... 링크 존재 ·
      비로그인 → '로그인' + next 링크 / 로그인 → 'B2B MY' + ?site=b2b&stay=1 ·
      공통 위젯 로그인 상태 표시 'B2B MY' · 기본 언어 ?lang/저장값 없으면 KO(브라우저 en-US 여도) · 390 넘침 0.
"""
import json, os, functools, http.server, socketserver, threading

os.environ.setdefault("LD_LIBRARY_PATH", "/workspace/.libs/ext/usr/lib/x86_64-linux-gnu")
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.abspath(__file__))
PORT = 8137
CHROME = "/workspace/tools/chrome-headless-shell-linux64/chrome-headless-shell"
WIDGET = open("/workspace/work/kr-ax-cloud/assets/account-widget.js", encoding="utf-8").read()
OUT = os.path.join(ROOT, "screenshots", "unified-desk")
os.makedirs(OUT, exist_ok=True)

LOGIN_PREFIX = "https://cloud.aidodo.kr/account/?site=b2b&next="
MY_URL = "https://cloud.aidodo.kr/account/?site=b2b&stay=1"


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
    res = {"checks": [], "fail": [], "console_errors": [], "page_errors": []}

    def check(name, cond, detail=""):
        res["checks"].append({"name": name, "ok": bool(cond), "detail": str(detail)[:300]})
        if not cond:
            res["fail"].append(name)
        print(("PASS " if cond else "FAIL ") + name + ((" :: " + str(detail)[:200]) if detail and not cond else ""))

    # static HTML 검사
    idx = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    check("S1 index.html 정적 HTML 에 account/?site=b2b&next= 링크", LOGIN_PREFIX in idx.replace("&amp;", "&") or "cloud.aidodo.kr/account/?site=b2b&amp;next=" in idx)
    check("S2 정적 링크 기본 표기 '로그인'", "로그인</span>" in idx or ">로그인</a>" in idx)
    cos = open(os.path.join(ROOT, "cosmetics/index.html"), encoding="utf-8").read()
    check("S3 업종 페이지 레일에도 정적 계정 링크", "data-b2b-acc" in cos and "site=b2b" in cos)

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox", "--disable-dev-shm-usage"])

        def new_page(authed, vp=None, locale="ko-KR", admin=True):
            ctx = browser.new_context(viewport=vp or {"width": 1440, "height": 900}, device_scale_factor=1, locale=locale)
            page = ctx.new_page()
            page.on("console", lambda m: res["console_errors"].append(m.text[:200]) if (m.type == "error" and "status of 401" not in m.text) else None)
            page.on("pageerror", lambda e: res["page_errors"].append(str(e)[:200]))
            page.route("**/assets/account-widget.js*", lambda r, q=None: r.fulfill(status=200, content_type="application/javascript", body=WIDGET))
            page.route("**/v1/account/session*", lambda r, q=None: r.fulfill(status=200, content_type="application/json", body=json.dumps(
                ({"authenticated": True, "user": {"name": "이영도", "email": "bitcard1@gmail.com", "isAdmin": True, "role": "admin"},
                  "roles": ["admin", "supplier", "buyer"], "canTestAllRoles": True} if admin else
                 {"authenticated": True, "user": {"name": "김공급", "email": "supply@example.com", "isAdmin": False, "role": "supplier"},
                  "roles": ["supplier"], "activeRole": "supplier"}) if authed else {"authenticated": False})))
            page.route("**/v1/account/config*", lambda r, q=None: r.fulfill(status=200, content_type="application/json", body=json.dumps({"site": "aidodo"})))
            page.route("**/v1/account/tax-profile*", lambda r, q=None: r.fulfill(status=200, content_type="application/json", body=json.dumps({"ok": True, "profile": None})))
            page.route("**/v1/b2b/pre-negotiation/**", lambda r, q=None: r.fulfill(status=200, content_type="application/json", body=json.dumps({"ok": True, "presets": [], "items": []})))
            page.route("**/v1/desk/b2b/**", lambda r, q=None: r.fulfill(status=200, content_type="application/json", body=json.dumps({"ok": True, "items": [], "supplier": {}, "buyer": {}})))
            return ctx, page

        # ── A. 비로그인 ─────────────────────────────────────────
        ctx, page = new_page(False)
        page.goto(f"http://127.0.0.1:{PORT}/index.html", wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(1500)
        page.locator("[data-rail-open]").first.click()
        page.wait_for_timeout(300)
        rail = page.locator("#b2bRail [data-b2b-acc]")
        check("A1 비로그인 → 레일 계정 링크 '로그인'", rail.is_visible() and "로그인" in rail.inner_text(), rail.inner_text())
        _h = rail.get_attribute("href")
        check("A2 비로그인 → href ?site=b2b&next=...(/my/)", _h.startswith(LOGIN_PREFIX) and _h.endswith("%2Fmy%2F"), _h)
        page.locator("[data-rail-close]").first.click()
        foot = page.locator("footer [data-b2b-acc]")
        check("A3 비로그인 → 푸터 계정 링크 '로그인'", foot.count() == 1 and foot.inner_text().strip() == "로그인", foot.inner_text() if foot.count() else "none")
        # 위젯: 게스트 '로그인' 버튼
        wbtn = page.evaluate("() => { const r=document.getElementById('aidodoAccount').shadowRoot; const b=r && r.querySelector('.aw-btn'); return b ? b.textContent.trim() : null; }")
        check("A4 위젯 비로그인 버튼 '로그인'", wbtn is not None and "로그인" in wbtn, wbtn)
        ctx.close()

        # ── B. 로그인 상태 ──────────────────────────────────────
        for tag, vp in [("1440", {"width": 1440, "height": 900}), ("390", {"width": 390, "height": 844})]:
            ctx, page = new_page(True, vp)
            page.goto(f"http://127.0.0.1:{PORT}/index.html", wait_until="domcontentloaded", timeout=60000)
            page.wait_for_timeout(1800)
            page.locator("[data-rail-open]").first.click()
            page.wait_for_timeout(300)
            rail = page.locator("#b2bRail [data-b2b-acc]")
            check(f"B {tag} 로그인 → 레일 표기 'B2B MY'", "B2B MY" in rail.inner_text(), rail.inner_text())
            check(f"B {tag} 로그인 → href ?site=b2b&stay=1", rail.get_attribute("href") == MY_URL, rail.get_attribute("href"))
            page.locator("[data-rail-close]").first.click()
            foot = page.locator("footer [data-b2b-acc]")
            check(f"B {tag} 로그인 → 푸터 표기 'B2B MY'", foot.count() == 1 and foot.inner_text().strip() == "B2B MY", foot.inner_text() if foot.count() else "none")
            wbtn = page.evaluate("() => { const r=document.getElementById('aidodoAccount').shadowRoot; const b=r && r.querySelector('.aw-btn'); return b ? b.textContent.trim() : null; }")
            check(f"B {tag} 위젯 로그인 상태 'B2B MY' 표기", wbtn is not None and "B2B MY" in wbtn, wbtn)
            sw = page.evaluate("() => ({sw: document.documentElement.scrollWidth, iw: innerWidth})")
            check(f"B {tag} 홈 390/1440 넘침 0", sw["sw"] <= sw["iw"], sw)
            page.screenshot(path=os.path.join(OUT, f"b2b-home-loggedin-{tag}.png"), full_page=True)
            ctx.close()

        # ── C. 기본 언어 KO ─────────────────────────────────────
        ctx, page = new_page(False, locale="en-US")
        page.goto(f"http://127.0.0.1:{PORT}/cosmetics/index.html", wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(1200)
        check("C1 브라우저 en-US 여도 기본 언어 KO", page.evaluate("document.documentElement.lang") == "ko", page.evaluate("document.documentElement.lang"))
        check("C2 기본 화면 문구 KO", "화장품" in page.locator("body").inner_text()[:4000], page.locator("body").inner_text()[:120])
        ctx.close()
        ctx, page = new_page(False, locale="en-US")
        page.goto(f"http://127.0.0.1:{PORT}/cosmetics/index.html?lang=en", wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(1200)
        check("C3 ?lang=en → EN", page.evaluate("document.documentElement.lang") == "en", page.evaluate("document.documentElement.lang"))
        ctx.close()
        ctx, page = new_page(False, locale="en-US")
        page.add_init_script("localStorage.setItem('aidodo-b2b-lang','en');")
        page.goto(f"http://127.0.0.1:{PORT}/cosmetics/index.html", wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(1200)
        check("C4 저장 선택 en → EN 유지", page.evaluate("document.documentElement.lang") == "en", page.evaluate("document.documentElement.lang"))
        ctx.close()

        # ── E. 일반 회원(비관리자) — 위젯 단순 메뉴 + B2B MY 표기 ──
        ctx, page = new_page(True, locale="ko-KR", admin=False)
        page.goto(f"http://127.0.0.1:{PORT}/index.html", wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(1700)
        wbtn = page.evaluate("() => { const r=document.getElementById('aidodoAccount').shadowRoot; const b=r && r.querySelector('.aw-btn'); return b ? b.textContent.trim() : null; }")
        check("E1 비관리자 로그인 → 위젯 버튼 'B2B MY'", wbtn is not None and "B2B MY" in wbtn, wbtn)
        page.evaluate("() => { const r=document.getElementById('aidodoAccount').shadowRoot; r.querySelector('.aw-btn').click(); }")
        page.wait_for_timeout(350)
        menu = page.evaluate("""() => { const p=document.querySelector('[data-aidodo-account-portal]'); const r=p && p.shadowRoot; const m=r && r.querySelector('.aw-menu'); if(!m||m.hidden) return null;
            return {items:[...m.querySelectorAll('a.aw-item, button.aw-item')].map(x=>x.textContent.trim()), text:m.innerText, secs:[...m.querySelectorAll('.aw-sec')].map(x=>x.textContent.trim())}; }""")
        check("E2 비관리자 위젯 메뉴 — B2B MY·계정 설정·전체 서비스 보기·로그아웃", menu is not None and menu["items"] == ["B2B MY", "계정 설정", "전체 서비스 보기 →", "로그아웃"], menu["items"] if menu else None)
        check("E3 서비스 MY 나열·역할 그리드 없음", menu is not None and not menu["secs"] and "서비스 MY" not in menu["text"], menu["secs"] if menu else None)
        page.screenshot(path=os.path.join(OUT, "b2b-widget-member-1440.png"))
        ctx.close()

        browser.close()

    res["ok"] = len(res["fail"]) == 0 and len(res["console_errors"]) == 0 and len(res["page_errors"]) == 0
    with open(os.path.join(ROOT, "qa_b2b_account_link_result.json"), "w", encoding="utf-8") as f:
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
