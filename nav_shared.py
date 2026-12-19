# -*- coding: utf-8 -*-
"""Shared left rail + slim header + 🥒 피클 연동 sheet for every b2b.aidodo.kr page.

2026-12-17 통합 개편:
  · 상단 헤더는 로고 · 🌐 KO · 통합 계정 / 피클 연동만 남긴다.
  · 사이드바(좌측 레일, 모바일에서는 ☰ 서랍)에 테마별 메뉴를 묶는다.
  · 레일 라벨은 KO/EN 을 한 줄에 같이 적는다 — 페이지마다 다른 i18n 사전을
    건드리지 않고 어느 언어에서나 같은 모양으로 읽히게 하기 위해서다.
  · 피클 연동 시트는 assets/pickle.js 가 그린다(위임 토큰 dt_ 발급·원클릭 복사).

이 파일은 build_pages.py · build_guide.py · build_status.py 가 함께 쓰고,
손으로 쓴 index.html · safety/index.html · 404.html 은 tools/patch_shell.py 가
같은 마크업으로 갈아 끼운다. 마크업이 두 벌로 갈라지지 않게 여기만 고친다.
"""

SITE = "https://b2b.aidodo.kr"

# 업종 전용관 7개 — 영도 님이 메뉴에 안 보인다고 짚으신 /compliance/ 포함.
# 영문 라벨은 서랍이 영어 모드에서 단독으로 쓰는 문구다(짧고 업계 표준 용어로).
VERTICALS = [
    ("cosmetics", "/cosmetics/", "화장품", "Cosmetics"),
    ("semiconductor", "/semiconductor/", "반도체·부품", "Semiconductor &amp; parts"),
    ("ingredients", "/ingredients/", "원료·소재", "Ingredients &amp; materials"),
    ("healthcare", "/healthcare/", "건강기능식품", "Health supplements"),
    ("logistics", "/logistics/", "수출 물류·통관", "Export logistics &amp; customs"),
    ("manufacturing", "/manufacturing/", "제조·임가공", "Manufacturing &amp; OEM"),
    ("compliance", "/compliance/", "수출 인증·규제", "Export compliance"),
]

DESK = [
    ("my", "/my/", "내 B2B MY · 공급+바이어", "My B2B MY · supply + buy"),
    ("pre-negotiation", "/#pre-negotiation", "AI 사전 조율", "AI pre-negotiation"),
    ("safety", "/safety/", "안전거래 표준", "Safe-trade standard"),
    ("guide", "/guide/", "이용안내", "How it works"),
    ("status", "/status/", "진행조회·문서함", "Status &amp; documents"),
]

# AIDODO 플랫폼 — 테마 3줄, 각 줄 안에 실제 사이트 링크.
PLATFORMS = [
    ("거래·매출", "Trade &amp; revenue",
     [("https://b2b.aidodo.kr/", "B2B"), ("https://pro.aidodo.kr/", "PRO"), ("https://pay.aidodo.kr/", "Pay")]),
    ("AI 운영·BPO", "AI ops &amp; BPO",
     [("https://cloud.aidodo.kr/", "AX Cloud"), ("https://bpo.aidodo.kr/", "BPO"), ("https://cs.aidodo.kr/", "CS")]),
    ("매장·검색·기록", "Places · search · records",
     [("https://kamf.aidodo.kr/", "KAMF"), ("https://geo.aidodo.kr/", "GEO"),
      ("https://showcase.aidodo.kr/", "Showcase"), ("https://axc.aidodo.kr/", "AXC")]),
]

BRAND_SVG = ('<svg class="brand-mark" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="13" fill="#0F172A"/>'
             '<path d="M18 45 32 18l14 27" stroke="#fff" stroke-width="4.2" fill="none"/>'
             '<rect x="42" y="43" width="8" height="8" fill="#B08344"/></svg>')


def _item(key, href, ko, en, active):
    """레일 한 줄 — 한국어는 .rail-ko, 영어는 .rail-en 으로 둘 다 담고,
    영어 모드에서는 CSS(html[lang="en"])가 한국어를 감춘다(2026-12-18)."""
    cur = ' aria-current="page"' if key == active else ""
    return (f'      <a class="rail-a" href="{href}"{cur}>'
            f'<span class="rail-ko">{ko}</span><i class="rail-en">{en}</i></a>\n')


def rail_html(active=""):
    out = ['<aside class="b2b-rail" id="b2bRail" aria-label="B2B 메뉴 · B2B menu">\n',
           '  <div class="rail-top">\n',
           f'    <a class="rail-brand" href="/" aria-label="AIDODO Global Trade — home">{BRAND_SVG}'
           '<span><b>AIDODO</b><i>Global Trade · B2B</i></span></a>\n',
           '    <button class="rail-x" type="button" data-rail-close aria-label="닫기 · Close">✕</button>\n',
           '  </div>\n',
           '  <nav class="rail-nav">\n',
           '    <div class="rail-grp">\n',
           '      <p class="rail-h"><span class="rail-ko">B2B 업종 전용관</span><i class="rail-en">Verticals</i></p>\n']
    for key, href, ko, en in VERTICALS:
        out.append(_item(key, href, ko, en, active))
    out.append('    </div>\n    <div class="rail-grp">\n')
    out.append('      <p class="rail-h"><span class="rail-ko">B2B 실무 · 안전거래</span>'
               '<i class="rail-en">Desk &amp; safe trade</i></p>\n')
    for key, href, ko, en in DESK:
        out.append(_item(key, href, ko, en, active))
    out.append('    </div>\n    <div class="rail-grp">\n')
    out.append('      <p class="rail-h"><span class="rail-ko">AIDODO 플랫폼</span>'
               '<i class="rail-en">Platforms</i></p>\n')
    for ko, en, links in PLATFORMS:
        out.append(f'      <div class="rail-plat"><span class="rail-plat-k">'
                   f'<span class="rail-ko">{ko}</span><i class="rail-en">{en}</i></span>'
                   '<span class="rail-plat-l">'
                   + "".join(f'<a href="{h}">{n}</a>' for h, n in links)
                   + '</span></div>\n')
    out.append('    </div>\n')
    out.append('    <div class="rail-grp">\n')
    out.append('      <p class="rail-h"><span class="rail-ko">내 계정</span><i class="rail-en">Account</i></p>\n')
    out.append('      <a class="rail-a" data-b2b-acc href="https://cloud.aidodo.kr/account/?site=b2b&amp;next=https%3A%2F%2Fb2b.aidodo.kr%2Fmy%2F"><span class="rail-ko" data-b2b-acc-ko>로그인</span><i class="rail-en" data-b2b-acc-en>Log in</i></a>\n')
    out.append('    </div>\n')
    out.append('    <a class="rail-cta" href="/#inquiry"><span>'
               '<span class="rail-ko">문의하기</span><i class="rail-en">Send an inquiry</i>'
               '</span><b aria-hidden="true">→</b></a>\n')
    out.append('  </nav>\n</aside>\n<div class="rail-veil" data-rail-close hidden></div>\n')
    return "".join(out)


LANG_DD = """    <label class="lang-dd" title="언어 선택 · Language">
      <svg class="lang-dd-ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="8.2"/><path d="M3.8 12h16.4M12 3.8c2.2 2.3 3.3 5.1 3.3 8.2s-1.1 5.9-3.3 8.2c-2.2-2.3-3.3-5.1-3.3-8.2s1.1-5.9 3.3-8.2Z"/></svg>
      <span class="lang-dd-code" data-lang-code>KO</span>
      <svg class="lang-dd-arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M7 10l5 5 5-5"/></svg>
      <select class="lang-dd-sel" data-lang-select aria-label="언어 선택 · Language">
        <option value="ko" selected>한국어 (KO)</option>
        <option value="en">English (EN)</option>
      </select>
    </label>
"""


def header_html(brand_sub_en="Global Trade · B2B Desk", brand_sub_ko="글로벌 트레이드 · B2B 데스크", brand_i18n=True):
    """상단 헤더 — ☰(모바일) · 로고 · 🥒 피클 연동 · 🌐 KO · 통합 계정. 메뉴 링크는 없다."""
    sub_attr = ' data-i18n="brandSub"' if brand_i18n else ""
    return f"""<header class="site-header">
  <div class="nav-inner">
    <button class="rail-toggle" type="button" data-rail-open aria-controls="b2bRail" aria-expanded="false" aria-label="메뉴 열기 · Open menu">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
    </button>
    <a class="brand" href="/" aria-label="AIDODO Global Trade — home">
      {BRAND_SVG}
      <span class="brand-txt">
        <span class="brand-name">AIDODO</span>
        <span class="brand-sub"{sub_attr}>{brand_sub_en}</span>
      </span>
    </a>
    <div class="nav-right">
      <button class="pickle-btn" type="button" data-pickle-open aria-haspopup="dialog" aria-controls="pickleModal"
              aria-label="피클 연동 · 내 AI 비서 연결" title="피클 연동 · 내 AI 비서 연결">
        <span class="pickle-e" aria-hidden="true">🥒</span><span class="pickle-l" data-pickle-label>피클 연동<i>Pickle</i></span>
      </button>
{LANG_DD}      <div id="aidodoAccount" data-aidodo-account data-site="b2b" data-theme="light"></div>
    </div>
  </div>
</header>
"""


PICKLE_SHEET = """<div class="pk-modal" id="pickleModal" role="dialog" aria-modal="true" aria-labelledby="pickleTitle" hidden>
  <div class="pk-veil" data-pickle-close></div>
  <div class="pk-card" role="document">
    <div class="pk-head">
      <div>
        <h3 id="pickleTitle">피클 연동 · 내 AI 비서 연결</h3>
        <p id="pickleLead">내 피클(또는 다른 AI 비서)이 이 B2B 데스크를 내 계정으로 씁니다 — 문의 접수, 진행조회, 사전 조율.</p>
      </div>
      <button class="pk-x" type="button" data-pickle-close aria-label="닫기 · Close">✕</button>
    </div>
    <div class="pk-body" id="pickleBody">
      <p class="pk-loading">연결 상태를 확인하는 중… · Checking the link…</p>
    </div>
  </div>
</div>
"""


def shell(active="", brand_i18n=True):
    """레일 + 헤더 + 피클 시트 — <body> 바로 뒤에 넣는다."""
    return rail_html(active) + header_html(brand_i18n=brand_i18n) + PICKLE_SHEET


# 모든 페이지가 같은 버전의 스크립트를 쓴다.
JS = ('<script src="/assets/rail.js?v=20261218en"></script>\n'
      '<script src="/assets/pickle.js?v=20261218en"></script>\n'
      '<script src="https://cloud.aidodo.kr/assets/account-widget.js?v=20261213role" defer></script>')
