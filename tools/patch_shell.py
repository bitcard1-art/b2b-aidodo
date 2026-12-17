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

VER = "20261218en"
RAIL_JS = f'<script src="/assets/rail.js?v={VER}"></script>\n'
PICKLE_JS = f'<script src="/assets/pickle.js?v={VER}"></script>\n'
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
    # veil 은 <div class="rail-veil" ...></div> 한 줄이라 _end_of_div 로 통째로 자른다.
    # (예전엔 첫 '>' 까지만 잘라 '</div>' 고아 태그를 본문에 남겼다 — 2026-12-17 정정)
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


# 예전 패처가 <aside> 안쪽만 잘라 남긴 고아 닫는 태그(</aside></div> 반복).
# 2026-12-17 — index·safety·404 의 <body> 와 <main> 사이에 남아 있던 잔여 마크업을 걷어낸다.
# 정규식으로 중간을 잘라내면 태그가 반 토막 나므로, 그 구간이 "공백 + 닫는 태그" 뿐일 때만 통째로 비운다.
RESIDUE_OK = re.compile(r'(?:\s|</aside>|</div>)*\Z')


def _clean_body_residue(src: str):
    """<body …> 와 첫 <main> 사이가 고아 닫는 태그뿐이면 그 구간을 비우고 (본문, 넣을 자리)를 준다.

    셸(레일·헤더·피클 시트)은 <body> 바로 뒤에 넣으므로, 그 구간에 실제 내용이 있으면
    (= RESIDUE_OK 가 아니면) 손대지 않고 None 을 돌려준다.
    """
    mb = re.search(r'<body[^>]*>', src)
    mi = src.find("<main")
    if not mb or mi <= mb.end():
        return src, None
    residue = src[mb.end():mi]
    if not RESIDUE_OK.match(residue):
        return src, None
    return src[:mb.end()] + "\n" + src[mi:], mb.end() + 1


def patch(path: Path, active: str) -> str:
    src = path.read_text(encoding="utf-8")
    shell = NAV.rail_html(active) + NAV.header_html() + NAV.PICKLE_SHEET

    src, pos = _strip_shell(src)
    src, clean_pos = _clean_body_residue(src)
    if clean_pos is not None:
        pos = clean_pos

    if pos is not None:
        # 이미 셸이 있던 자리(또는 <body> 바로 뒤)에 새로 넣는다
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

    # 에셋 버전 — 손으로 쓴 페이지는 다시 만들어지지 않으므로 여기서 같이 맞춘다.
    # (CSS·레일·피클 스크립트의 캐시를 한 번에 갱신: 2026-12-18)
    for pat, base in ((r'/assets/rail\.js\?v=[^"]+', "/assets/rail.js?v="),
                      (r'/assets/pickle\.js\?v=[^"]+', "/assets/pickle.js?v="),
                      (r'/assets/b2b\.css\?v=[^"]+', "/assets/b2b.css?v=")):
        src = re.sub(pat, base + VER, src)

    # 셸을 넣은 자리에 남는 빈 줄만 정리한다 — 여러 번 돌려도 파일이 자라지 않게.
    # (다음 줄의 들여쓰기를 먹지 않도록 빈 줄만 매칭한다. 인라인 <style> 들여쓰기 보존)
    cut = src.find("<main")
    if cut > 0:
        src = re.sub(r'\n(?:[ \t]*\n){2,}', '\n\n', src[:cut]) + src[cut:]

    path.write_text(src, encoding="utf-8")
    opened, closed = src.count("<div"), src.count("</div>")
    warn = "" if opened == closed else f"  ⚠ div {opened}/{closed} 짝 안 맞음"
    return f"{path}: patched ({len(src)} bytes){warn}"


if __name__ == "__main__":
    for rel, act in PAGES:
        print(patch(ROOT / rel, act))
    # 검증 — 중복 id 가 없어야 한다
    for rel, _ in PAGES:
        s = (ROOT / rel).read_text(encoding="utf-8")
        dup = {k: s.count(k) for k in ('id="b2bRail"', 'id="pickleModal"', 'class="rail-veil"') if s.count(k) > 1}
        print(rel, "duplicates:", dup or "none")
