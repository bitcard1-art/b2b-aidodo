# -*- coding: utf-8 -*-
"""PANC × Pickle 3줄 가이드(#pickle-guide) 검증 — 레이아웃·다국어·콘솔·판크 링크.

사용:
    python3 tools/check_pickle_guide.py [BASE_URL] [OUT_DIR]
"""
import json
import os
import sys

from playwright.sync_api import sync_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8765/"
OUT = sys.argv[2] if len(sys.argv) > 2 else "downloads/pickle-guide"
os.makedirs(OUT, exist_ok=True)

PROBE = """
() => {
  const g = document.getElementById('pickle-guide');
  const de = document.documentElement;
  const box = g.getBoundingClientRect();
  const li = [...g.querySelectorAll('.pg-steps li')].map(x => {
    const b = x.getBoundingClientRect();
    return {h: Math.round(b.height), w: Math.round(b.width)};
  });
  const ko = (g.innerText.match(/[\\uAC00-\\uD7A3]/g) || []).length;
  const bodyKo = (document.body.innerText.match(/[\\uAC00-\\uD7A3]/g) || []).length;
  const offenders = [];
  document.querySelectorAll('body *').forEach(el => {
    const r = el.getBoundingClientRect();
    if (!r.width || !r.height) return;
    if (r.right > de.clientWidth + 0.5 || r.left < -0.5) {
      let p = el.parentElement, scroller = false;
      while (p && p !== document.body) {
        const cs = getComputedStyle(p);
        if (cs.overflowX === 'auto' || cs.overflowX === 'scroll') { scroller = true; break; }
        p = p.parentElement;
      }
      if (!scroller) offenders.push((el.className || el.tagName) + ' @' + Math.round(r.left) + '..' + Math.round(r.right));
    }
  });
  // 판크 링크: href/target/rel/표시문구/스타일, 그리고 문자열로 노출된 태그(<a ...>) 여부
  const a = g.querySelector('.pg-t a');
  let link = null;
  if (a) {
    const cs = getComputedStyle(a);
    const noteA = g.querySelector('.pg-note a');
    const ncs = noteA ? getComputedStyle(noteA) : null;
    link = {
      href: a.getAttribute('href'),
      text: a.textContent.trim(),
      target: a.getAttribute('target'),
      rel: a.getAttribute('rel'),
      color: cs.color,
      weight: cs.fontWeight,
      deco: cs.textDecorationLine,
      borderBottom: cs.borderBottomColor + ' ' + cs.borderBottomWidth,
      noteColor: ncs ? ncs.color : null,
      noteBorderBottom: ncs ? ncs.borderBottomColor + ' ' + ncs.borderBottomWidth : null,
      rect: (r => ({l: Math.round(r.left), r: Math.round(r.right), t: Math.round(r.top), h: Math.round(r.height)}))(a.getBoundingClientRect()),
    };
  }
  const rawTags = (g.innerText.match(/<a\\s|&lt;a\\s/g) || []).length;
  return {
    open: g.open,
    text: g.innerText.replace(/\\s*\\n\\s*/g, ' | '),
    box: {top: Math.round(box.top), w: Math.round(box.width), h: Math.round(box.height)},
    li: li,
    ko: ko,
    bodyKo: bodyKo,
    docScroll: de.scrollWidth,
    docClient: de.clientWidth,
    offenders: offenders.slice(0, 8),
    nOffenders: offenders.length,
    link: link,
    rawTags: rawTags,
  };
}
"""

report = {}


def run(pw, width, height, lang):
    browser = pw.chromium.launch()
    ctx = browser.new_context(viewport={"width": width, "height": height}, device_scale_factor=1)
    page = ctx.new_page()
    errs = []
    page.on("console", lambda m: errs.append(f"{m.type}: {m.text}") if m.type == "error" else None)
    page.on("pageerror", lambda e: errs.append(f"pageerror: {e}"))
    page.goto(BASE, wait_until="load")
    page.wait_for_timeout(1800)
    if lang == "en":
        page.select_option("select[data-lang-select]", "en")
        page.wait_for_timeout(500)
    html_lang = page.evaluate("document.documentElement.lang")
    info = page.evaluate(PROBE)
    tag = f"{width}x{height}-{lang}"
    page.locator("#pickle-guide").scroll_into_view_if_needed()
    page.wait_for_timeout(250)
    page.locator("#pickle-guide").screenshot(path=f"{OUT}/guide-{tag}.png")
    page.evaluate("() => { const s = document.getElementById('pre-negotiation'); window.scrollTo(0, s.offsetTop - 20); }")
    page.wait_for_timeout(250)
    page.screenshot(path=f"{OUT}/section-top-{tag}.png")

    # 판크 링크 클릭 → 새 탭으로 https://panc.krsys.net 열림 확인
    clicked = {}
    try:
        with ctx.expect_page(timeout=15000) as pinfo:
            page.locator("#pickle-guide .pg-t a").click()
        pop = pinfo.value
        pop.wait_for_load_state("domcontentloaded", timeout=20000)
        clicked = {"url": pop.url, "title": pop.title(), "popup": True}
        pop.close()
    except Exception as exc:  # noqa: BLE001
        clicked = {"popup": False, "error": f"{type(exc).__name__}: {str(exc)[:160]}"}

    page.locator("#pickle-guide summary").click()
    page.wait_for_timeout(200)
    closed_h = page.evaluate("document.getElementById('pickle-guide').getBoundingClientRect().height")
    page.locator("#pickle-guide summary").click()
    page.wait_for_timeout(200)
    reopened = page.evaluate("document.getElementById('pickle-guide').open")
    info.update({"lang": html_lang, "errors": errs, "closedH": round(closed_h),
                 "reopen": reopened, "tag": tag, "click": clicked})
    report[tag] = info
    browser.close()


with sync_playwright() as pw:
    for (w, h) in ((1440, 900), (390, 844)):
        for lang in ("ko", "en"):
            run(pw, w, h, lang)

print(json.dumps(report, ensure_ascii=False, indent=1))
