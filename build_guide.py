# -*- coding: utf-8 -*-
"""Builds the AIDODO Global Trade visitor guide (/guide/) and its Korean path stub.

Run from work/b2b-aidodo:
    python3 build_guide.py

Outputs:
    guide/index.html
    이용가이드/index.html   (redirect stub)
"""
import json
import re
from pathlib import Path

from build_pages import COMMON, CARD, MAIL, ROOT, SITE, esc, footer, header, pair, ecosystem
import nav_shared as NAV
from guide_content import GUIDE

CSS_VER = "20261217drawer"
JS_VER = "20261217lang"


def strip_tags(s: str) -> str:
    return re.sub(r"<[^>]+>", "", s)


def head(KO):
    g = GUIDE
    slug = g["slug"]
    url = f"{SITE}/{slug}/"
    title_en, title_ko = esc(g["title"][0]), g["title"][1]
    desc_en, desc_ko = esc(g["desc"][0]), g["desc"][1]
    KO["metaTitle"] = title_ko
    KO["metaDesc"] = desc_ko

    faq_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": strip_tags(q_en),
             "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a_en)}}
            for (q_en, q_ko, a_en, a_ko) in g["faq"]["items"]
        ],
    }
    page_ld = {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": g["title"][0],
        "url": url,
        "description": g["desc"][0],
        "inLanguage": ["en", "ko"],
        "isPartOf": {"@type": "WebSite", "name": "AIDODO Global Trade",
                     "url": "https://b2b.aidodo.kr/"},
        "publisher": {"@type": "Organization", "name": "AIDODO Global Trade",
                      "parentOrganization": {"@type": "Organization", "name": "KRSYS Inc.",
                                             "url": "https://krsys.net"},
                      "founder": {"@type": "Person", "name": "Youngdo Lee",
                                  "jobTitle": "Founder and Chairman, KRSYS Inc."},
                      "email": MAIL},
    }
    ld = json.dumps(page_ld, ensure_ascii=False)
    ld2 = json.dumps(faq_ld, ensure_ascii=False)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title_en}</title>
<meta name="description" content="{desc_en}">
<meta name="author" content="Youngdo Lee · KRSYS Inc.">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{url}">
<link rel="alternate" hreflang="ko" href="{url}#ko">
<meta name="theme-color" content="#0F172A">
<meta property="og:type" content="article">
<meta property="og:site_name" content="AIDODO Global Trade">
<meta property="og:locale" content="en_US">
<meta property="og:locale:alternate" content="ko_KR">
<meta property="og:title" content="{title_en}">
<meta property="og:description" content="{desc_en}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og-b2b.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title_en}">
<meta name="twitter:description" content="{desc_en}">
<meta name="twitter:image" content="{SITE}/assets/og-b2b.jpg">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='12' fill='%230F172A'/%3E%3Cpath d='M20 44 32 20l12 24' stroke='%23fff' stroke-width='4' fill='none' stroke-linecap='square'/%3E%3Crect x='41' y='43' width='7' height='7' fill='%23B08344'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="../assets/b2b.css?v={CSS_VER}">
<script type="application/ld+json">
{ld}
</script>
<script type="application/ld+json">
{ld2}
</script>
</head>
<body>
"""


def hero(KO):
    g = GUIDE
    out = [f"""
<main id="top">
  <section class="hero hero--ind">
    <div class="container hero-in">
      <p class="crumb"><a href="../" data-i18n="crumbHome">{pair(KO, "crumbHome", COMMON["crumbHome"])}</a><span class="sep">/</span><b data-i18n="crumbGuide">{pair(KO, "crumbGuide", ("Visitor guide", "이용안내"))}</b></p>
      <p class="eyebrow" data-i18n="eyebrow">{pair(KO, "eyebrow", g["eyebrow"])}</p>
      <h1 data-i18n="h1">{pair(KO, "h1", g["h1"])}</h1>
      <p class="hero-sub" data-i18n="sub">{pair(KO, "sub", g["sub"])}</p>
      <div class="hero-cta">
        <a class="btn btn-light" href="../#inquiry" data-i18n="cta1">{pair(KO, "cta1", g["cta1"])}</a>
        <a class="btn btn-ghost-light" href="#checklist" data-i18n="cta2">{pair(KO, "cta2", g["cta2"])}</a>
      </div>
      <p class="hero-note" data-i18n="note">{pair(KO, "note", g["note"])}</p>
      <div class="board">"""]
    for i, (t_en, t_ko, v_en, v_ko, s_en, s_ko) in enumerate(g["board"], start=1):
        KO[f"b{i}t"] = t_ko
        KO[f"b{i}v"] = v_ko + "<small>" + s_ko + "</small>"
        out.append(f"""
        <div>
          <dt data-i18n="b{i}t">{esc(t_en)}</dt>
          <dd data-i18n="b{i}v">{esc(v_en)}<small>{esc(s_en)}</small></dd>
        </div>""")
    out.append("""
      </div>
    </div>
  </section>

  <div class="trust">
    <div class="container">
      <div class="trust-in">""")
    out.append(f"""
        <span data-i18n="trustOp">{pair(KO, "trustOp", COMMON["trustOp"])}</span>
        <span class="trust-sep"></span>
        <span data-i18n="trustArch">{pair(KO, "trustArch", COMMON["trustArch"])}</span>
        <span class="trust-sep"></span>
        <span data-i18n="trustPat">{pair(KO, "trustPat", COMMON["trustPat"])}</span>
        <span class="trust-sep"></span>
        <a href="https://krsys.net" target="_blank" rel="noopener" data-i18n="trustKrsys">{pair(KO, "trustKrsys", COMMON["trustKrsys"])}</a>
      </div>
    </div>
  </div>
""")
    KO["crumbGuide"] = "이용안내"
    return "".join(out)


def model(KO):
    m = GUIDE["model"]
    out = [f"""
  <section class="section" id="model">
    <div class="container">
      <div class="sec-head">
        <p class="eyebrow" data-i18n="mEyebrow">{pair(KO, "mEyebrow", m["eyebrow"])}</p>
        <h2 data-i18n="mH2">{pair(KO, "mH2", m["h2"])}</h2>
        <p class="lead" data-i18n="mLead">{pair(KO, "mLead", m["lead"])}</p>
      </div>
      <div class="specs">"""]
    for i, (k_en, k_ko, h_en, h_ko, p_en, p_ko, tags) in enumerate(m["cards"], start=1):
        KO[f"m{i}k"] = k_ko
        KO[f"m{i}h"] = h_ko
        KO[f"m{i}p"] = p_ko
        KO[f"m{i}t"] = "".join(f"<span>{esc(t[1])}</span>" for t in tags)
        out.append(f"""
        <article class="spec">
          <span class="k" data-i18n="m{i}k">{esc(k_en)}</span>
          <h3 data-i18n="m{i}h">{esc(h_en)}</h3>
          <p data-i18n="m{i}p">{esc(p_en)}</p>
          <div class="taglist" data-i18n="m{i}t">{"".join(f"<span>{esc(t[0])}</span>" for t in tags)}</div>
        </article>""")
    out.append("""
      </div>
    </div>
  </section>
""")
    return "".join(out)


def flow_block(track, key, id_attr):
    """One 4-step track (buyer or manufacturer)."""
    t = GUIDE[track]
    out = [f"""
      <div class="guide-block" id="{id_attr}">
        <div class="guide-sub">
          <div>
            <p class="eyebrow" data-i18n="{key}Eyebrow">{pair(KO_G, key + "Eyebrow", t["eyebrow"])}</p>
            <h3 data-i18n="{key}H2">{pair(KO_G, key + "H2", t["h2"])}</h3>
            <p data-i18n="{key}Lead">{pair(KO_G, key + "Lead", t["lead"])}</p>
          </div>
        </div>
        <div class="flow">"""]
    for i, (h_en, h_ko, p_en, p_ko) in enumerate(t["steps"], start=1):
        KO_G[f"{key}{i}h"] = h_ko
        KO_G[f"{key}{i}p"] = p_ko
        out.append(f"""
          <div>
            <span class="n">{"0" + str(i)}</span>
            <h3 data-i18n="{key}{i}h">{esc(h_en)}</h3>
            <p data-i18n="{key}{i}p">{esc(p_en)}</p>
          </div>""")
    KO_G[f"{key}Cap"] = t["cap"][1]
    out.append(f"""
        </div>
        <p class="flow-cap" data-i18n="{key}Cap">{esc(t["cap"][0])}</p>
      </div>""")
    return "".join(out)


KO_G = {}


def flow():
    out = [f"""
  <section class="section section--soft" id="flow">
    <div class="container">
      <div class="sec-head">
        <p class="eyebrow" data-i18n="fEyebrow">{pair(KO_G, "fEyebrow", ("Two tracks, one gate", "두 개의 트랙, 하나의 관문"))}</p>
        <h2 data-i18n="fH2">{pair(KO_G, "fH2", ("The same four steps, whichever side of the desk you are on.",
                                               "데스크의 어느 쪽에 서 있든, 같은 네 단계."))}</h2>
        <p class="lead" data-i18n="fLead">{pair(KO_G, "fLead", (
            "A buyer and a manufacturer walk the same four steps in opposite directions. They meet at the NCNDA, and "
            "neither is introduced to the other before it is signed.",
            "바이어와 제조사는 같은 네 단계를 서로 반대 방향으로 걷습니다. 만나는 지점은 NCNDA이고, 체결 전에는 어느 쪽도 "
            "서로에게 소개되지 않습니다."))}</p>
      </div>"""]
    out.append(flow_block("buyer", "by", "buyers"))
    out.append(flow_block("maker", "mk", "manufacturers"))
    out.append("""
    </div>
  </section>
""")
    return "".join(out)


def checklist():
    c = GUIDE["checklist"]
    out = [f"""
  <section class="section" id="checklist">
    <div class="container">
      <div class="sec-head">
        <p class="eyebrow" data-i18n="cEyebrow">{pair(KO_G, "cEyebrow", c["eyebrow"])}</p>
        <h2 data-i18n="cH2">{pair(KO_G, "cH2", c["h2"])}</h2>
        <p class="lead" data-i18n="cLead">{pair(KO_G, "cLead", c["lead"])}</p>
      </div>
      <div class="chk-grid">"""]
    for side in ("buyer", "maker"):
        d = c[side]
        k = "cb" if side == "buyer" else "cm"
        KO_G[f"{k}H"] = d["h"][1]
        KO_G[f"{k}P"] = d["p"][1]
        out.append(f"""
        <div class="chk-card">
          <h3 data-i18n="{k}H">{esc(d["h"][0])}</h3>
          <p data-i18n="{k}P">{esc(d["p"][0])}</p>
          <ul class="chk">""")
        for i, (b_en, b_ko, s_en, s_ko) in enumerate(d["items"], start=1):
            KO_G[f"{k}{i}"] = f"<b>{esc(b_ko)}</b><small>{esc(s_ko)}</small>"
            out.append(f"""
            <li data-i18n="{k}{i}"><b>{esc(b_en)}</b><small>{esc(s_en)}</small></li>""")
        out.append("""
          </ul>
        </div>""")
    out.append("""
      </div>""")

    t = c["table"]
    cols = t["cols"]
    out.append(f"""
      <div class="guide-block">
        <div class="guide-sub">
          <div>
            <h3 data-i18n="ctH">{pair(KO_G, "ctH", t["h"])}</h3>
            <p data-i18n="ctP">{pair(KO_G, "ctP", t["p"])}</p>
          </div>
        </div>
        <div class="tbl-wrap">
          <table class="tbl">
            <thead>
              <tr>""")
    for i, (c_en, c_ko) in enumerate(cols, start=1):
        KO_G[f"ctc{i}"] = c_ko
        out.append(f'<th scope="col" data-i18n="ctc{i}">{esc(c_en)}</th>')
    out.append("""
              </tr>
            </thead>
            <tbody>""")
    for i, (n_en, n_ko, d_en, d_ko, ch_en, ch_ko) in enumerate(t["rows"], start=1):
        KO_G[f"ctr{i}a"] = f"<b>{esc(n_ko)}</b>"
        KO_G[f"ctr{i}b"] = d_ko
        KO_G[f"ctr{i}c"] = ch_ko
        out.append(f"""
              <tr>
                <td data-i18n="ctr{i}a"><b>{esc(n_en)}</b></td>
                <td data-i18n="ctr{i}b">{esc(d_en)}</td>
                <td data-i18n="ctr{i}c">{esc(ch_en)}</td>
              </tr>""")
    out.append("""
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </section>
""")
    return "".join(out)


def faq():
    f = GUIDE["faq"]
    out = [f"""
  <section class="section section--soft" id="faq">
    <div class="container">
      <div class="sec-head">
        <p class="eyebrow" data-i18n="qEyebrow">{pair(KO_G, "qEyebrow", f["eyebrow"])}</p>
        <h2 data-i18n="qH2">{pair(KO_G, "qH2", f["h2"])}</h2>
        <p class="lead" data-i18n="qLead">{pair(KO_G, "qLead", f["lead"])}</p>
      </div>
      <div class="faq">"""]
    for i, (q_en, q_ko, a_en, a_ko) in enumerate(f["items"], start=1):
        KO_G[f"q{i}q"] = q_ko
        KO_G[f"q{i}a"] = a_ko
        out.append(f"""
        <details{" open" if i == 1 else ""}>
          <summary data-i18n="q{i}q">{esc(q_en)}</summary>
          <div class="a"><p data-i18n="q{i}a">{esc(a_en)}</p></div>
        </details>""")
    out.append("""
      </div>
    </div>
  </section>
""")
    return "".join(out)


def start():
    s = GUIDE["start"]
    out = [f"""
  <section class="section" id="start">
    <div class="container">
      <div class="exec">
        <div class="exec-a">
          <p class="eyebrow" data-i18n="stEyebrow">{pair(KO_G, "stEyebrow", s["eyebrow"])}</p>
          <h2 data-i18n="stH2">{pair(KO_G, "stH2", s["h2"])}</h2>
          <p data-i18n="stP">{pair(KO_G, "stP", s["p"])}</p>
          <div class="hero-cta" style="margin-top:22px">
            <a class="btn btn-light" href="../#inquiry" data-i18n="stB1">{pair(KO_G, "stB1", s["btn1"])}</a>
            <a class="btn btn-ghost-light" href="../#verticals" data-i18n="stB2">{pair(KO_G, "stB2", s["btn2"])}</a>
          </div>
        </div>
        <div class="exec-b">
          <ul>"""]
    for i, (b_en, b_ko, p_en, p_ko) in enumerate(s["list"], start=1):
        KO_G[f"st{i}"] = f"<b>{esc(b_ko)}</b><span>{esc(p_ko)}</span>"
        out.append(f"""
            <li data-i18n="st{i}"><b>{esc(b_en)}</b><span>{esc(p_en)}</span></li>""")
    out.append(f"""
          </ul>
        </div>
      </div>
    </div>
  </section>
</main>
""")
    return "".join(out)


def js_block():
    ko_json = json.dumps(KO_G, ensure_ascii=False, indent=2)
    meta = json.dumps({"industry": {"en": "Visitor guide", "ko": "이용안내"}, "mail": MAIL},
                      ensure_ascii=False)
    return f"""
<script>
window.B2B_KO = {ko_json};
window.B2B_META = {meta};
</script>
<script src="../assets/b2b.js?v={JS_VER}"></script>
{NAV.JS}
</body>
</html>
"""


def build_guide():
    KO_G.clear()
    parts = [head(KO_G), header(KO_G, guide_page=True), hero(KO_G), model(KO_G), flow(), checklist(), faq(), start()]
    html = "".join(parts)
    # footer() registers its own keys, so it is called after the body is rendered.
    html += footer(KO_G, guide_page=True, card="../#desk-contacts", eco=ecosystem(KO_G, "b2b")) + js_block()
    d = ROOT / GUIDE["slug"]
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(html, encoding="utf-8")
    print("built", GUIDE["slug"], len(html), "bytes")


def build_stub():
    g = GUIDE
    slug, ko_slug = g["slug"], g["ko_slug"]
    title = esc(g["title"][1])
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="{SITE}/{slug}/">
<meta http-equiv="refresh" content="0; url=../{slug}/">
<link rel="alternate" hreflang="en" href="{SITE}/{slug}/">
<link rel="stylesheet" href="../assets/b2b.css?v={CSS_VER}">
<style>
  body{{display:flex;align-items:center;justify-content:center;min-height:100vh;background:#0F172A;color:#fff;text-align:center;padding:24px;}}
  .stub{{max-width:520px;}}
  .stub p{{margin-top:14px;font-size:14.5px;line-height:1.7;color:#C3CEDF;}}
  .stub a{{color:#D9BE93;}}
  .stub .btn{{margin-top:22px;}}
</style>
<script>location.replace("../{slug}/" + (location.hash || ""));</script>
</head>
<body>
  <div class="stub">
    <p class="eyebrow">{esc(g["eyebrow"][1])}</p>
    <h1 style="font-size:26px">이용안내</h1>
    <p>이용안내 페이지로 이동합니다. 잠시 후 자동으로 열리지 않으면 아래 링크를 눌러 주십시오.</p>
    <a class="btn btn-light" href="../{slug}/">열기 ↗</a>
  </div>
</body>
</html>
"""


if __name__ == "__main__":
    build_guide()
    s = ROOT / GUIDE["ko_slug"]
    s.mkdir(exist_ok=True)
    (s / "index.html").write_text(build_stub(), encoding="utf-8")
    print("built stub", GUIDE["ko_slug"], "->", GUIDE["slug"])
