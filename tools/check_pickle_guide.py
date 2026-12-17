# -*- coding: utf-8 -*-
"""PANC × Pickle 3줄 가이드(#pickle-guide) 검증 — 레이아웃·다국어·콘솔.

사용:
    python3 tools/check_pickle_guide.py [BASE_URL] [OUT_DIR]
"""
import json
import re
import sys
import os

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
      // 스크롤 컨테이너 내부는 제외
      let p = el.parentElement, scroller = false;
      while (p && p !== document.body) {
        const cs = getComputedStyle(p);
        if (cs.overflowX === 'auto' || cs.overflowX === 'scroll') { scroller = true; break; }
        p = p.parentElement;
      }
      if (!scroller) offenders.push((el.className || el.tagName) + ' @' + Math.round(r.left) + '..' + Math.round(r.right));
    }
  });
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
    # 가이드 카드 확대 캡처
    page.locator("#pickle-guide").scroll_into_view_if_needed()
    page.wait_for_timeout(250)
    page.locator("#pickle-guide").screenshot(path=f"{OUT}/guide-{tag}.png")
    # 사전 조율 영역 머리(가이드 + 제목) 캡처
    page.evaluate("() => { const s = document.getElementById('pre-negotiation'); window.scrollTo(0, s.offsetTop - 20); }")
    page.wait_for_timeout(250)
    page.screenshot(path=f"{OUT}/section-top-{tag}.png")
    # 접기/펼치기 동작과 한 줄 여부
    page.locator("#pickle-guide summary").click()
    page.wait_for_timeout(200)
    closed_h = page.evaluate("document.getElementById('pickle-guide').getBoundingClientRect().height")
    page.locator("#pickle-guide summary").click()
    page.wait_for_timeout(200)
    reopened = page.evaluate("document.getElementById('pickle-guide').open")
    info.update({"lang": html_lang, "errors": errs, "closedH": round(closed_h), "reopen": reopened, "tag": tag})
    report[tag] = info
    browser.close()


with sync_playwright() as pw:
    for (w, h) in ((1440, 900), (390, 844)):
        for lang in ("ko", "en"):
            run(pw, w, h, lang)

print(json.dumps(report, ensure_ascii=False, indent=1))
