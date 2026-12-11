# -*- coding: utf-8 -*-
"""Builds downloads/AIDODO_B2B_운영가이드.pdf — the operator's two-page manual.

Run from the workspace root:
    python3 work/b2b-aidodo/build_manual.py

HTML is laid out by PyMuPDF's Story engine. Latin text uses the Liberation fonts
(regular / bold / mono), and Korean falls back to MuPDF's built-in CJK face
(Droid Sans Fallback); doc.subset_fonts() then keeps the file at a few tens of KB.
WeasyPrint is unusable here (no Pango) and there is no Chromium in the shell.
Note: the Noto CJK OTFs in this image are CID-keyed CFF, which MuPDF mis-maps —
both directly and after pyftsubset — so they are not used.
"""
import pymupdf

LIB = "/usr/share/fonts/truetype/liberation"
OUT_PDF = "downloads/AIDODO_B2B_운영가이드.pdf"
OUT_PNG = "work/b2b-aidodo/screenshots/2026-12-11-guide/manual-page"

CSS = """
@font-face{font-family:lat;src:url(LiberationSans-Regular.ttf);}
@font-face{font-family:latb;src:url(LiberationSans-Bold.ttf);}
@font-face{font-family:mono;src:url(LiberationMono-Regular.ttf);}
body{font-family:lat;font-size:7.7pt;line-height:1.38;color:#1F2937;}
h1{font-family:latb;font-size:14pt;color:#FFFFFF;margin:2pt 0 0 0;line-height:1.3;}
h2{font-family:latb;font-size:9.5pt;color:#0F172A;margin:7.5pt 0 2.5pt 0;}
p{margin:0 0 3pt 0;}
.small{font-size:7.3pt;color:#5C6A7E;line-height:1.45;}
.tiny{font-size:7.1pt;color:#7C8A9C;line-height:1.45;}
.mono{font-family:mono;font-size:7pt;color:#0F172A;}
.navy{color:#0F172A;}
.who{font-family:latb;color:#8A5A12;font-size:7pt;}
.who2{font-family:latb;color:#0F172A;font-size:7pt;}
table{width:100%;border-collapse:collapse;}
td,th{vertical-align:top;}
.hdr{background:#0F172A;padding:9pt 12pt 8pt 12pt;}
.hdr td{border:0;color:#FFFFFF;}
.hdr .kicker{font-family:mono;font-size:6.6pt;letter-spacing:1.6pt;color:#D9BE93;}
.hdr .sub{font-size:7.4pt;color:#C3CEDF;margin-top:2pt;line-height:1.45;}
.hdr .meta{font-size:6.8pt;color:#A9B6C9;margin-top:5pt;letter-spacing:.3pt;}
.step{border:1px solid #DCE3EC;background:#FBFCFE;padding:5pt 6pt;}
.step .n{font-family:mono;font-size:6.5pt;letter-spacing:1pt;color:#B08344;}
.step .t{font-family:latb;font-size:8.5pt;color:#0F172A;margin-top:1pt;}
.step .d{font-size:7pt;color:#5C6A7E;line-height:1.42;margin-top:3pt;}
.step .a{font-family:mono;font-size:6.3pt;color:#0F172A;margin-top:2pt;line-height:1.3;}
.arrow{width:11pt;text-align:center;color:#B08344;font-size:9pt;padding-top:16pt;}
.tbl{table-layout:fixed;}
.tbl th{background:#F1F5F9;color:#334155;font-size:6.7pt;letter-spacing:.6pt;
        text-align:left;padding:4pt 6pt;border:1px solid #E3E8EF;}
.tbl td{font-size:7.5pt;color:#334155;padding:4pt 6pt;border:1px solid #E3E8EF;line-height:1.4;}
.tbl td.b{font-family:latb;color:#0F172A;font-size:7.6pt;}
.warn{background:#FBF4E6;border-left:2.5pt solid #B08344;padding:4pt 7pt;margin-top:3.5pt;}
.warn p{font-size:7.1pt;color:#5B4A2C;line-height:1.38;}
.warn b{color:#3F3218;}
.rule{border-top:1px solid #E3E8EF;margin-top:6pt;padding-top:4pt;}
.kv td{padding:2pt 0;border-bottom:1px solid #EEF2F7;font-size:7.2pt;color:#334155;}
.kv td.k{width:88pt;color:#5C6A7E;font-size:7.1pt;}
"""


def flow_box(n, title, detail, addr):
    return f"""<td class="step" style="width:118pt;">
      <div class="n">{n}</div>
      <div class="t">{title}</div>
      <div class="a">{addr}</div>
    </td>"""


def html():
    return f"""<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>

<table class="hdr"><tr><td>
  <div class="kicker">AIDODO GLOBAL TRADE · B2B DESK</div>
  <h1>B2B 사이트 운영 매뉴얼</h1>
  <div class="sub">문의 한 건이 들어와 거래로 끝날 때까지 — 대표님이 직접 멈춰 설 지점만 모았습니다.</div>
  <div class="meta">b2b.aidodo.kr  ·  2026-12-11 기준  ·  대표님용, 외부 공유 금지</div>
</td></tr></table>

<h2>1 · 문의는 이렇게 흐릅니다</h2>
<table><tr>
  {flow_box("01", "방문자 폼", "", "/cosmetics/ · /guide/")}
  <td class="arrow">→</td>
  {flow_box("02", "접수 API", "", "b2b-aidodo-api<br>.onrender.com")}
  <td class="arrow">→</td>
  {flow_box("03", "Supabase", "", "vera-market<br>b2b_rfq_inquiries")}
  <td class="arrow">→</td>
  {flow_box("04", "메일 2통", "", "b2b@aidodo.kr")}
</tr></table>
<p class="tiny" style="margin-top:3pt;">폼이 검증해 API로 보내면 Supabase 에 저장되고 Resend 가 메일 2통을 보냅니다. 화면에는 요약문이 먼저 뜨고 접수는 뒤에서 가므로, API가 잠들어 있으면 접수만 늦게 도착합니다.</p>

<h2>2 · 문의 확인 — 두 곳이면 충분합니다</h2>
<table class="kv">
  <tr><td class="k">① 메일</td><td><span class="mono">bitcard1@gmail.com</span> 수신함에서 제목 <span class="mono">[B2B RFQ]</span> 로 검색합니다. 회사·시장·업종·수량·문의문이 한 통에 들어오고, 회신은 그 메일에 그대로 Reply 하면 됩니다.</td></tr>
  <tr><td class="k">② Supabase</td><td>프로젝트 <span class="mono">vera-market</span> → Table Editor → <span class="mono">b2b_rfq_inquiries</span> (최근순은 뷰 <span class="mono">b2b_rfq_recent</span>). <span class="mono">status</span> 와 <span class="mono">mail_admin</span>·<span class="mono">mail_confirm</span> 으로 저장·발송 여부까지 확인합니다. <span class="tiny">ANON 키로는 열리지 않습니다(RLS).</span></td></tr>
</table>

<h2>3 · 접수 후 처리 루틴 — 판크 소싱파트너(AI) 주도 · 대표님은 예외·최종 서명만</h2>
<table class="kv">
  <tr><td class="k">0 · 접수·1차 응대<br><span class="tiny">new</span></td>
      <td><span class="who">판크 AI·피클</span> 업종별 판크 명함(30년 노하우 학습)이 24시간 즉시 응대하고, 웹 폼 문의는 30분 내(KST) 표준 회신·진성 바이어 필터링을 끝냅니다.<br>
          <span class="who2">대표님</span> 없음 (완전 자동)</td></tr>
  <tr><td class="k">1 · 서류 검증<br><span class="tiny">screening</span></td>
      <td><span class="who">판크 AI·피클</span> 제조사 서류(INCI·CoA·CFS·CoC·EAR·TDS 등)를 수입국 요건과 대조해 누락 항목을 자동 안내합니다.<br>
          <span class="who2">대표님</span> 없음 (완전 자동)</td></tr>
  <tr><td class="k">2 · 가견적 PI<br><span class="tiny">quoted</span></td>
      <td><span class="who">판크 AI·피클</span> 확정 단가표 기준으로 14일 유효 가견적 PI(FOB)를 산출·회신합니다.<br>
          <span class="who2">대표님</span> <span class="navy">예외 요청 시만 확인</span> (3% 초과 할인·60일 외상·독점 요구 등)</td></tr>
  <tr><td class="k">3 · NCNDA<br><span class="tiny">quoted</span></td>
      <td><span class="who">판크 AI·피클</span> 1장 표준 NCNDA(24개월) 발송 및 상대 법인·담당자 확인.<br>
          <span class="who2">대표님</span> <span class="navy">최종 서명.</span> 제조사 실명·도면·배합비 공개 직전 관문입니다.</td></tr>
  <tr><td class="k">4 · 샘플·주문<br><span class="tiny">won</span></td>
      <td><span class="who">판크 AI·피클</span> 샘플 라운드 조율, 정식 PI 발급 준비, 대금 직결제 안내.<br>
          <span class="who2">대표님</span> <span class="navy">최종 주문 확정 서명.</span></td></tr>
  <tr><td class="k">5 · 종결<br><span class="tiny">closed / spam</span></td>
      <td><span class="who">판크 AI·피클</span> 종결·스팸 자동 정리 및 이력 기록(TRACE).<br>
          <span class="who2">대표님</span> 없음</td></tr>
</table>
<p class="tiny" style="margin-top:3pt;">상태값은 <span class="mono">new → screening → quoted → won</span>, 종결은 <span class="mono">closed</span>, 광고는 <span class="mono">spam</span> 입니다.</p>

<h2>4 · 주요 주소</h2>
<table class="kv">
  <tr><td class="k">사이트</td><td><span class="mono">https://b2b.aidodo.kr/</span> · <span class="mono">/guide/</span> 이용안내 · <span class="mono">/cosmetics/</span> <span class="mono">/semiconductor/</span> <span class="mono">/ingredients/</span> <span class="mono">/healthcare/</span></td></tr>
  <tr><td class="k">API 정상 확인</td><td><span class="mono">https://b2b-aidodo-api.onrender.com/health</span> — supabase·resend 가 모두 true 면 정상</td></tr>
  <tr><td class="k">API 접수</td><td><span class="mono">POST https://b2b-aidodo-api.onrender.com/api/rfq</span></td></tr>
  <tr><td class="k">데이터베이스</td><td>Supabase <span class="mono">vera-market</span> (ap-northeast-2) · <span class="mono">public.b2b_rfq_inquiries</span></td></tr>
  <tr><td class="k">메일</td><td>Resend 도메인 <span class="mono">aidodo.kr</span> · 관리자 수신 <span class="mono">bitcard1@gmail.com</span></td></tr>
  <tr><td class="k">코드</td><td>GitHub <span class="mono">bitcard1-art/b2b-aidodo</span> (사이트) · <span class="mono">bitcard1-art/b2b-aidodo-api</span> (서버)</td></tr>
  <tr><td class="k">서버</td><td>Render <span class="mono">b2b-aidodo-api</span> · Singapore · Starter(0.5 CPU·512MB, 월 $7) · 상시 가동 · main 자동 배포</td></tr>
</table>

<h2>5 · 주의사항 — 여기서 대부분의 사고가 납니다</h2>
<div class="warn"><p><b>Render 서버는 Starter 플랜(월 $7)으로 24시간 상시 가동합니다.</b> 2026-12-11 전환 완료 — 무료 플랜의 15분 유휴 잠들기와 첫 요청 30~50초 지연은 없어졌습니다. 그래도 확인은 화면이 아니라 메일과 Supabase 로 합니다.</p></div>
<div class="warn"><p><b>Resend 무료 한도는 하루 100통·월 3,000통</b> — 문의 1건에 2통이니 하루 50건까지 여유. 넘으면 메일만 실패하고 접수는 저장됩니다(<span class="mono">warnings</span>).</p></div>
<div class="warn"><p><b>aidodo.kr 도메인 인증과 <span class="mono">b2b@aidodo.kr</span> 발신 전환이 완료되었습니다</b>(DKIM·SPF 통과). 접수 시 관리자 알림과 문의자 확인 메일 2통이 모두 발송됩니다. <span class="mono">_dmarc</span>는 현재 모니터링(<span class="mono">p=none</span>) 상태입니다.</p></div>
<div class="warn"><p><b>비밀키는 문서·채팅·깃허브에 절대 적지 않습니다.</b> <span class="mono">SUPABASE_SERVICE_ROLE_KEY</span>·<span class="mono">RESEND_API_KEY</span> 는 Render 환경변수에만.</p></div>
<div class="warn"><p><b>방문자에게 한 약속 세 가지</b> — 30분 내 1차 확인(KST 업무시간), 가견적 PI 14일, NCNDA 24개월. /guide/ 에 그대로 적혀 있으니 회신이 늦으면 문구가 아니라 신뢰가 깎입니다.</p></div>
<p class="tiny rule">Render Starter(월 $7) 전환은 2026-12-11 대표님 지시로 완료했습니다(결제 카드 Visa 8849, 월말 청구). 그 밖의 유료 전환(Supabase 플랜 변경 등)은 돈이 나가는 결정이므로 대표님 승인 후에만 진행합니다. 이 문서에는 어떤 키도 들어 있지 않습니다.</p>

</body></html>
"""


def build():
    story = pymupdf.Story(html=html(), archive=pymupdf.Archive(LIB))
    writer = pymupdf.DocumentWriter(OUT_PDF)
    mb = pymupdf.paper_rect("a4")
    margin = 28
    where = mb + (margin, margin + 10, -margin, -margin - 9)
    more, n = 1, 0
    while more and n < 6:
        dev = writer.begin_page(mb)
        more, _ = story.place(where)
        story.draw(dev)
        writer.end_page()
        n += 1
    writer.close()

    doc = pymupdf.open(OUT_PDF)
    total = doc.page_count
    for i, page in enumerate(doc, start=1):
        page.insert_font(fontname="plat", fontfile=f"{LIB}/LiberationSans-Regular.ttf")
        y = mb.height - margin + 2
        page.draw_line(pymupdf.Point(margin, y), pymupdf.Point(mb.width - margin, y),
                       color=(0.89, 0.91, 0.94), width=0.6)
        page.insert_text(pymupdf.Point(margin, y + 11),
                         "AIDODO Global Trade · B2B desk manual · b2b.aidodo.kr · 2026-12-11",
                         fontname="plat", fontsize=6.5, color=(0.49, 0.55, 0.62))
        page.insert_text(pymupdf.Point(mb.width - margin - 24, y + 11), f"{i} / {total}",
                         fontname="plat", fontsize=6.5, color=(0.49, 0.55, 0.62))
    doc.set_metadata({
        "title": "AIDODO B2B 사이트 운영 매뉴얼 (b2b.aidodo.kr)",
        "author": "AIDODO Global Trade · KRSYS Inc.",
        "subject": "문의 접수 흐름, 확인 방법, 처리 루틴, 주요 주소, 주의사항 — 2026-12-11",
        "keywords": "AIDODO, B2B, 운영 매뉴얼, RFQ, Supabase, Resend, Render",
        "creator": "AIDODO Global Trade",
    })
    doc.subset_fonts()
    doc.save(OUT_PDF + ".tmp", garbage=4, deflate=True)
    doc.close()

    tmp = pymupdf.open(OUT_PDF + ".tmp")
    tmp.save(OUT_PDF)
    tmp.close()
    Path.unlink(Path(OUT_PDF + ".tmp"))

    doc = pymupdf.open(OUT_PDF)
    print("pages:", doc.page_count, "| size:", round(Path(OUT_PDF).stat().st_size / 1024), "KB",
          "| fonts:", [f[3] for f in doc.get_page_fonts(0)])
    for i, page in enumerate(doc, start=1):
        page.get_pixmap(dpi=140).save(f"{OUT_PNG}-{i}.png")
    doc.close()


if __name__ == "__main__":
    from pathlib import Path
    build()
