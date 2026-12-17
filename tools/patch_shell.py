# -*- coding: utf-8 -*-
"""손으로 쓴 세 페이지(index.html · safety/index.html · 404.html)의 헤더를
nav_shared 의 새 셸(레일 + 단순 헤더 + 피클 시트)로 갈아 끼우고 스크립트를 붙인다.

2026-12-17 — build_pages/build_guide/build_status 가 만드는 페이지와 같은 마크업을 쓰게
하기 위한 패처. 여러 번 돌려도 결과가 같다(idempotent): 이미 셸이 있으면 그 블록을
통째로 지우고 새로 넣는다(레일·모달이 두 벌로 겹치지 않게).
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import nav_shared as NAV

ROOT = Path(__file__).resolve().parent.parent
PAGES = [
    ("index.html", ""),
    ("safety/index.html", "safety"),
    ("404.html", ""),
]

RAIL_JS = '<script src="/assets/rail.js?v=20261217rail"></script>\n'
PICKLE_JS = '<script src="/assets/pickle.js?v=20261217b2b"></script>\n'
WIDGET = '<script src="https://cloud.aidodo.kr/assets/account-widget.js?v=20261213role" defer></script>\n'


def _end_of_div(src: str, start: int) -> int:
    """start 가 가리키는 '<div' 의 짝이 되는 </div> 뒤 위치를 돌려준다."""
    depth = 0
    i = start
    while i < len(src):
        m = re.compile(r'<div\b|</div>').search(src, i)
        if not m:
            return len(src)
        if m.group(0) == "</div>":
            depth -= 1
            if depth == 0:
                return m.end()
        else:
            depth += 1
        i = m.end()
    return len(src)


def _cut(src: str, start: int, tag: str) -> int:
    """start 가 가리키는 블록의 닫는 </tag> 뒤 위치."""
    if tag == "aside":
        j = src.find("</aside>", start)
        return j + len("</aside>") if j >= 0 else len(src)
    if tag == "nav":
        j = src.find("</nav>", start)
        return j + len("</nav>") if j >= 0 else len(src)
    if tag == "header":
        j = src.find("</header>", start)
        return j + len("</header>") if j >= 0 else len(src)
    if tag == "veil":
        j = src.find(">", start)
        return j + 1 if j >= 0 else len(src)
    return _end_of_div(src, start)


def _strip_shell(src: str):
    """레일·헤더·피클 시트가 몇 벌 있든 전부 지우고 (남은 본문, 넣을 자리)를 돌려준다.

    2026-12-17 정정: <aside> 안쪽 <div> 를 세던 예전 방식이 레일 뒤쪽을 남겨
    페이지 본문에 메뉴 덩어리가 겹쳐 보였다. 이제 태그별로 정확히 자른다.
    """
    pos = None
    targets = (
        ('<aside class="b2b-rail"', "aside"),
        ('<nav class="rail-nav">', "nav"),
        ('<div class="rail-veil"', "veil"),
        ('<div class="pk-modal" id="pickleModal"', "div"),
        ('<header class="site-header">', "header"),
    )
    guard = 0
    while guard < 40:
        guard += 1
        hits = [(src.find(b), b) for b, _ in targets]
        hits = [(i, b) for i, b in hits if i >= 0]
        if not hits:
            break
        i, b = min(hits)
        tag = dict((x, y) for x, y in targets)[b]
        end = _cut(src, i, tag)
        if pos is None:
            pos = i
        src = src[:i] + src[end:]
    return src, pos


def patch(path: Path, active: str) -> str:
    src = path.read_text(encoding="utf-8")
    shell = NAV.rail_html(active) + NAV.header_html() + NAV.PICKLE_SHEET

    src, pos = _strip_shell(src)

    if pos is not None:
        # 이미 셸이 있던 자리에 새로 넣는다
        src = src[:pos] + shell + src[pos:]
    else:
        # 헤더 자리(첫 <header class="site-header"> … </header>)에 셸을 넣는다.
        m = re.search(r'<header class="site-header">.*?</header>\n', src, re.S)
        if not m:
            return f"{path}: header not found"
        src = src[:m.start()] + shell + src[m.end():]

    # 본문 클래스
    src = re.sub(r'<body(?![^>]*\bclass=)', '<body class="has-rail"', src, count=1)
    src = re.sub(r'<body class="([^"]*)"',
                 lambda mm: '<body class="' + (mm.group(1) if "has-rail" in mm.group(1) else (mm.group(1) + " has-rail").strip()) + '"',
                 src, count=1)

    # 스크립트 — 레일 토글 · 피클 시트 (계정 위젯은 이미 있으면 다시 넣지 않는다)
    add = RAIL_JS + PICKLE_JS
    if "account-widget.js" not in src:
        add += WIDGET
    if "/assets/rail.js" not in src:
        src = src.replace("</body>", add + "</body>", 1)

    path.write_text(src, encoding="utf-8")
    return f"{path}: patched ({len(src)} bytes)"


if __name__ == "__main__":
    for rel, act in PAGES:
        print(patch(ROOT / rel, act))
    # 검증 — 중복 id 가 없어야 한다
    for rel, _ in PAGES:
        s = (ROOT / rel).read_text(encoding="utf-8")
        dup = {k: s.count(k) for k in ('id="b2bRail"', 'id="pickleModal"', 'class="rail-veil"') if s.count(k) > 1}
        print(rel, "duplicates:", dup or "none")
