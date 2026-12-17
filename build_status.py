# -*- coding: utf-8 -*-
"""Builds the AIDODO Global Trade case desk: /status/ — 접수 진행 조회 + 문서함(업로드·내려받기).

Run from work/b2b-aidodo:
    python3 build_status.py

Outputs:
    status/index.html       (EN source text + window.B2B_KO 한국어 사전)
    진행조회/index.html      (redirect stub)

The page talks to the API server directly:
    GET  {API}/v1/b2b/inquiries/:requestId?email=…&lang=…      진행 상태 + 문서 목록
    POST {API}/v1/b2b/inquiries/:requestId/documents            업로드(multipart)
    GET  {API}/v1/b2b/inquiries/:requestId/documents/:id/download
"""
import json
from pathlib import Path

from build_pages import CARD, MAIL, ROOT, SITE, esc, ecosystem, footer, header, pair
from build_pages import COMMON
import nav_shared as NAV

CSS_VER = "20261217drawer"
JS_VER = "20261217lang"
API_BASE = "https://api.aidodo.kr"
SLUG = "status"
KO_SLUG = "진행조회"

KO = {}

TITLE = ("Case status & document box — AIDODO Global Trade",
         "진행 조회 & 문서함 — AIDODO 글로벌 트레이드")
DESC = ("Look up one B2B inquiry by its request id and the email used, see its real state, and exchange "
        "documents — NCNDA, specification, CoA, quotation, PI, commercial invoice, packing list — with the AIDODO desk.",
        "접수번호와 접수에 쓴 이메일로 진행 상태를 조회하고, NCNDA·사양서·CoA·견적서·PI·상업송장·포장명세서를 "
        "AIDODO 데스크와 직접 주고받는 문서함입니다.")


def head():
    url = f"{SITE}/{SLUG}/"
    KO["metaTitle"] = TITLE[1]
    KO["metaDesc"] = DESC[1]
    ld = json.dumps({
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": TITLE[0],
        "url": url,
        "description": DESC[0],
        "inLanguage": ["en", "ko"],
        "isPartOf": {"@type": "WebSite", "name": "AIDODO Global Trade", "url": "https://b2b.aidodo.kr/"},
        "publisher": {
            "@type": "Organization",
            "name": "AIDODO Global Trade",
            "parentOrganization": {"@type": "Organization", "name": "KRSYS Inc.", "url": "https://krsys.net"},
            "founder": {"@type": "Person", "name": "Youngdo Lee",
                        "jobTitle": "Founder and Chairman, KRSYS Inc."},
            "email": MAIL,
        },
    }, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(TITLE[0])}</title>
<meta name="description" content="{esc(DESC[0])}">
<meta name="author" content="Youngdo Lee · KRSYS Inc.">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{url}">
<link rel="alternate" hreflang="ko" href="{url}#ko">
<meta name="theme-color" content="#0F172A">
<meta property="og:type" content="website">
<meta property="og:site_name" content="AIDODO Global Trade">
<meta property="og:locale" content="en_US">
<meta property="og:locale:alternate" content="ko_KR">
<meta property="og:title" content="{esc(TITLE[0])}">
<meta property="og:description" content="{esc(DESC[0])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og-b2b.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='12' fill='%230F172A'/%3E%3Cpath d='M20 44 32 20l12 24' stroke='%23fff' stroke-width='4' fill='none' stroke-linecap='square'/%3E%3Crect x='41' y='43' width='7' height='7' fill='%23B08344'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="../assets/b2b.css?v={CSS_VER}">
<script type="application/ld+json">
{ld}
</script>
<style>
  /* ---------- 진행 조회 & 문서함 (이 페이지 전용) ---------- */
  .doc-look{{
    margin-top:30px;background:#fff;border:1px solid rgba(255,255,255,.16);border-radius:16px;
    padding:20px;box-shadow:0 24px 60px -36px rgba(0,0,0,.7);display:grid;gap:14px;
    grid-template-columns:minmax(0,1.15fr) minmax(0,1fr) auto;align-items:end;color:var(--navy);
  }}
  .doc-look .field label{{color:#5C6A7E;}}
  .doc-look .btn{{height:44px;white-space:nowrap;}}
  .doc-look-help{{margin-top:12px;font-size:12.5px;line-height:1.7;color:#93A1B8;max-width:58em;}}
  .doc-msg{{margin-top:14px;font-size:13.5px;line-height:1.6;color:#C9D3E2;min-height:1.2em;}}
  .doc-msg[data-kind="err"]{{color:#F3B7A6;}}
  .doc-msg[data-kind="ok"]{{color:#BFE6CF;}}
  .doc-intro{{display:grid;gap:14px;grid-template-columns:repeat(3,minmax(0,1fr));margin-top:8px;}}
  .doc-step{{background:#fff;border:1px solid var(--line);border-radius:14px;padding:20px 20px 22px;box-shadow:var(--shadow-sm);}}
  .doc-step .n{{font-size:11px;font-weight:800;letter-spacing:.16em;color:var(--gold);}}
  .doc-step h3{{margin:8px 0 6px;font-size:16px;color:var(--navy);letter-spacing:-.01em;}}
  .doc-step p{{margin:0;font-size:13.2px;line-height:1.7;color:var(--muted);}}
  .doc-case{{margin-top:6px;}}
  .doc-sum{{display:grid;gap:0;grid-template-columns:repeat(4,minmax(0,1fr));border:1px solid var(--line);
    border-radius:14px;overflow:hidden;background:#fff;box-shadow:var(--shadow-sm);}}
  .doc-sum > div{{padding:16px 18px;border-right:1px solid var(--line-2);min-width:0;}}
  .doc-sum > div:last-child{{border-right:0;}}
  .doc-sum dt{{font-size:10.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#8A97AB;margin:0 0 6px;}}
  .doc-sum dd{{margin:0;font-size:14.5px;font-weight:640;color:var(--navy);overflow-wrap:anywhere;}}
  .doc-sum dd small{{display:block;font-size:11.5px;font-weight:500;color:var(--muted);margin-top:3px;}}
  .doc-badge{{display:inline-flex;align-items:center;gap:6px;padding:4px 10px;border-radius:999px;
    background:rgba(176,131,68,.14);color:#7A5622;font-size:12px;font-weight:700;}}
  .doc-badge::before{{content:"";width:6px;height:6px;border-radius:50%;background:var(--gold);}}
  .doc-grid{{display:grid;gap:18px;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);margin-top:18px;align-items:start;}}
  .doc-panel{{background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:var(--shadow-sm);min-width:0;}}
  .doc-panel-head{{padding:16px 18px;border-bottom:1px solid var(--line-2);display:flex;align-items:center;gap:10px;flex-wrap:wrap;}}
  .doc-panel-head h3{{margin:0;font-size:15px;color:var(--navy);letter-spacing:-.01em;}}
  .doc-panel-head .sp{{margin-left:auto;font-size:12px;color:var(--muted);}}
  .doc-panel-body{{padding:16px 18px;}}
  .doc-panel-body.tight{{padding:0;}}
  .doc-empty{{padding:26px 18px;font-size:13.2px;color:var(--muted);line-height:1.7;}}
  .doc-form{{display:grid;gap:12px;}}
  .doc-form .btn{{width:100%;}}
  .doc-upload-msg{{font-size:12.5px;line-height:1.6;min-height:1.1em;color:var(--muted);}}
  .doc-upload-msg[data-kind="err"]{{color:#B4472F;}}
  .doc-upload-msg[data-kind="ok"]{{color:#0B4F45;}}
  .doc-file-pick{{display:flex;flex-wrap:wrap;align-items:center;gap:8px 10px;}}
  /* 파일 입력은 화면에서만 감춘다 — 포커스·스크린리더·label for 는 그대로 살아 있고,
     바깥 버튼(#docFileBtn)이 같은 입력을 .click() 으로 연다(브라우저 기본 문구가 언어를 따라오지 않기 때문). */
  .doc-form .field input.doc-file-input{{
    position:absolute;width:1px;height:1px;padding:0;margin:-1px;border:0;overflow:hidden;
    clip:rect(0 0 0 0);clip-path:inset(50%);white-space:nowrap;
  }}
  .doc-form .field input.doc-file-input:focus + .doc-file-btn{{outline:none;border-color:var(--navy);box-shadow:0 0 0 3px rgba(15,23,42,.16);}}
  .doc-file-btn{{
    display:inline-flex;align-items:center;justify-content:center;flex:0 0 auto;height:40px;padding:0 15px;
    border:1px solid #CBD5E1;border-radius:9px;background:#fff;color:var(--navy);
    font-family:inherit;font-size:13px;font-weight:700;letter-spacing:-.01em;cursor:pointer;
    transition:border-color .15s,background .15s,box-shadow .15s;
  }}
  .doc-file-btn:hover{{border-color:#9FB0C6;background:#F7F9FC;}}
  .doc-file-btn:focus-visible{{outline:none;border-color:var(--navy);box-shadow:0 0 0 3px rgba(15,23,42,.16);}}
  .doc-file{{flex:1 1 auto;min-width:0;font-size:12px;line-height:1.5;color:var(--muted);overflow-wrap:anywhere;}}
  .doc-file[data-kind="set"]{{color:var(--ink);font-weight:600;}}
  .doc-rules{{margin:14px 0 0;padding:14px 16px;border-radius:12px;background:var(--soft-2,#F4F7FB);font-size:12px;line-height:1.75;color:var(--muted);}}
  .doc-rules b{{color:var(--navy);}}
  .doc-col-time{{white-space:nowrap;}}
  .doc-sender{{white-space:nowrap;}}
  .doc-dl{{font-size:12.8px;font-weight:700;color:var(--navy);text-decoration:none;border-bottom:1px solid rgba(15,23,42,.24);}}
  .doc-dl:hover{{border-bottom-color:var(--navy);}}
  .doc-type{{display:inline-block;padding:2px 8px;border-radius:6px;background:#EEF2F7;color:#3A4A63;font-size:11.5px;font-weight:700;}}
  .doc-sender{{font-size:12px;color:var(--muted);}}
  .doc-small{{font-size:12px;color:var(--muted);}}
  @media (max-width:1040px){{
    .doc-grid{{grid-template-columns:minmax(0,1fr);}}
    .doc-sum{{grid-template-columns:repeat(2,minmax(0,1fr));}}
    .doc-sum > div:nth-child(2n){{border-right:0;}}
  }}
  @media (max-width:560px){{
    /* 좁은 화면에서는 문서 한 건을 카드처럼 쌓는다 — 가로 스크롤 없이 '내려받기'까지 보인다. */
    .doc-list-table{{min-width:0 !important;font-size:12.9px;}}
    .doc-list-table thead{{display:none;}}
    .doc-list-table tbody tr{{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:6px 10px;padding:13px 14px;border-bottom:1px solid var(--line-2);}}
    .doc-list-table tbody tr:hover td{{background:transparent;}}
    .doc-list-table tbody td{{display:block;border:0;padding:0;}}
    .doc-list-table tbody td:nth-child(1){{grid-column:1;grid-row:1;}}
    .doc-list-table tbody td:nth-child(2){{grid-column:2;grid-row:1;text-align:right;}}
    .doc-list-table tbody td:nth-child(3){{grid-column:1 / -1;grid-row:2;}}
    .doc-list-table tbody td:nth-child(4){{display:none;}}
    .doc-list-table tbody td:nth-child(5){{grid-column:1 / -1;grid-row:3;margin-top:2px;}}
    .doc-dl{{display:inline-block;padding:6px 0;}}
  }}
  @media (max-width:760px){{
    .doc-look{{grid-template-columns:minmax(0,1fr);}}
    .doc-look .btn{{width:100%;}}
    .doc-intro{{grid-template-columns:minmax(0,1fr);}}
    .doc-sum{{grid-template-columns:minmax(0,1fr);}}
    .doc-sum > div{{border-right:0;border-bottom:1px solid var(--line-2);}}
    .doc-sum > div:last-child{{border-bottom:0;}}
  }}
</style>
</head>
<body>
"""


# 문서 유형 옵션 — api b2bDocuments.js 의 DOC_TYPES 와 같은 순서·같은 라벨.
# (영문이 화면 소스, 한국어는 window.B2B_KO 사전으로 들어간다.)
DOC_TYPE_OPTIONS = [
    ("NCNDA", "NCNDA", "비밀유지계약(NCNDA)"),
    ("SPEC", "Specification / drawing", "사양서·도면"),
    ("COA", "Certificate of analysis", "시험성적서(CoA)"),
    ("QUOTE", "Quotation", "견적서"),
    ("PI", "Proforma invoice", "Proforma Invoice"),
    ("COMMERCIAL_INVOICE", "Commercial invoice", "상업송장 (Commercial Invoice)"),
    ("PACKING_LIST", "Packing list", "포장명세서 (Packing List)"),
    ("BL", "Bill of lading", "선하증권 (B/L)"),
    ("OTHER", "Other document", "기타 문서"),
]


def doc_type_options():
    rows = []
    for value, en, ko in DOC_TYPE_OPTIONS:
        key = "dt" + value
        KO[key] = ko
        rows.append(f'                    <option value="{value}" data-i18n="{key}">{en}</option>')
    return "\n".join(rows)


def hero():
    type_options = doc_type_options()
    return f"""
<main id="top">
  <section class="hero hero--ind">
    <div class="container hero-in">
      <p class="crumb"><a href="../" data-i18n="crumbHome">{pair(KO, "crumbHome", COMMON["crumbHome"])}</a><span class="sep">/</span><b data-i18n="crumbDocs">{pair(KO, "crumbDocs", ("Case status &amp; document box", "진행 조회 &amp; 문서함"))}</b></p>
      <p class="eyebrow" data-i18n="docEyebrow">{pair(KO, "docEyebrow", ("Case status · Document box", "진행 조회 · 문서함"))}</p>
      <h1 data-i18n="docH1">{pair(KO, "docH1", ("One case, one place for the papers.", "한 건의 진행과 서류를, 한 화면에서."))}</h1>
      <p class="hero-sub" data-i18n="docSub">{pair(KO, "docSub", (
          "Enter the request id from your acknowledgement mail and the email you used. You will see the real state of the inquiry and every document exchanged with the AIDODO desk — and you can upload the papers the desk still needs.",
          "접수 확인 메일에 있는 접수번호와, 접수할 때 쓴 이메일을 넣으십시오. 이 건의 실제 진행 상태와 AIDODO 데스크가 주고받은 문서가 그대로 보이고, 데스크가 기다리는 서류를 직접 올릴 수 있습니다."))}</p>

      <form class="doc-look" id="docLookup" novalidate autocomplete="off">
        <div class="field">
          <label for="docRequestId" data-i18n="docLblId">{pair(KO, "docLblId", ("Request id <span class=\"req\">*</span>", "접수번호 <span class=\"req\">*</span>"))}</label>
          <input id="docRequestId" name="request_id" type="text" inputmode="text" spellcheck="false" autocapitalize="off" placeholder="488a49ed-19da-4aca-a61a-797c2f8d090f" data-i18n-ph="docPhId">
        </div>
        <div class="field">
          <label for="docEmail" data-i18n="docLblEmail">{pair(KO, "docLblEmail", ("Email used for the inquiry <span class=\"req\">*</span>", "접수에 쓴 이메일 <span class=\"req\">*</span>"))}</label>
          <input id="docEmail" name="email" type="email" spellcheck="false" autocapitalize="off" placeholder="you@company.com" data-i18n-ph="docPhEmail">
        </div>
        <button class="btn btn-primary" type="submit" id="docLookupBtn" data-i18n="docLookupBtn">{pair(KO, "docLookupBtn", ("Open the case", "조회"))}</button>
      </form>
      <p class="doc-look-help" data-i18n="docLookHelp">{pair(KO, "docLookHelp", (
          "The request id is the uuid in your acknowledgement mail or in the b2b_request_quote response (the first 8 characters also work). An external AI assistant reaches the same box with the MCP tools <code>b2b_list_documents</code> · <code>b2b_upload_document</code>.",
          "접수번호는 접수 확인 메일이나 b2b_request_quote 응답에 있는 uuid 입니다(앞 8자리도 됩니다). 외부 AI 비서는 MCP 도구 <code>b2b_list_documents</code> · <code>b2b_upload_document</code> 로 같은 문서함을 씁니다."))}</p>
      <p class="doc-msg" id="docMsg" role="status" aria-live="polite"></p>
    </div>
  </section>

  <section class="section" id="docDesk">
    <div class="container">
      <div id="docIntro">
        <div class="sec-head">
          <p class="eyebrow" data-i18n="docIntroEyebrow">{pair(KO, "docIntroEyebrow", ("How this page works", "이 화면이 하는 일"))}</p>
          <h2 data-i18n="docIntroH2">{pair(KO, "docIntroH2", ("Status first, then the papers.", "진행을 먼저, 서류는 그다음."))}</h2>
        </div>
        <div class="doc-intro">
          <div class="doc-step">
            <span class="n">01</span>
            <h3 data-i18n="docS1H">{pair(KO, "docS1H", ("Look up the case", "건을 조회합니다"))}</h3>
            <p data-i18n="docS1P">{pair(KO, "docS1P", (
                "Request id plus the email used for the inquiry. The two must match — that pair is what opens one case and nothing else.",
                "접수번호와 접수에 쓴 이메일. 두 값이 맞아야 그 한 건만 열립니다 — 다른 문의는 열리지 않습니다."))}</p>
          </div>
          <div class="doc-step">
            <span class="n">02</span>
            <h3 data-i18n="docS2H">{pair(KO, "docS2H", ("Read the real state", "실제 상태를 봅니다"))}</h3>
            <p data-i18n="docS2P">{pair(KO, "docS2P", (
                "Received · under review · quoted · won · closed — the state recorded in the desk ledger, not a guess. Documents already exchanged are listed with type, sender and time.",
                "접수 · 검토중 · 견적 · 수주 · 종료 — 데스크 원장에 기록된 상태 그대로입니다. 이미 오간 문서는 유형·발신자·시각과 함께 나옵니다."))}</p>
          </div>
          <div class="doc-step">
            <span class="n">03</span>
            <h3 data-i18n="docS3H">{pair(KO, "docS3H", ("Exchange the papers", "서류를 주고받습니다"))}</h3>
            <p data-i18n="docS3P">{pair(KO, "docS3P", (
                "Upload NCNDA, specification or drawing, CoA, quotation, proforma invoice, commercial invoice and packing list up to 5MB. Files are stored on our side and the other party sees them on the same page.",
                "NCNDA·사양서·도면·CoA·시험성적서·견적서·PI·상업송장(Commercial Invoice)·포장명세서(Packing List)를 5MB 까지 올립니다. 파일은 저희 쪽에 보관되고, 상대방도 같은 화면에서 봅니다."))}</p>
          </div>
        </div>
        <p class="doc-rules" data-i18n="docRulesIntro">{pair(KO, "docRulesIntro", (
            "<b>What this page does not do:</b> it does not confirm a price, a lead time or a contract. Those are settled by a person at the desk in writing. Uploading a document records it; it does not accept or approve it.",
            "<b>이 화면이 하지 않는 일:</b> 가격·납기·계약을 확정하지 않습니다. 그 확정은 데스크의 사람이 서면으로 합니다. 문서를 올리는 것은 보관일 뿐, 수락·승인이 아닙니다."))}</p>
      </div>

      <div class="doc-case" id="docCase" hidden>
        <div class="doc-sum" id="docSummary"></div>
        <div class="doc-grid">
          <div class="doc-panel">
            <div class="doc-panel-head">
              <h3 data-i18n="docListH">{pair(KO, "docListH", ("Documents on this case", "이 건의 문서"))}</h3>
              <span class="sp" id="docCount">—</span>
            </div>
            <div class="doc-panel-body tight" id="docList"></div>
          </div>
          <div class="doc-panel">
            <div class="doc-panel-head">
              <h3 data-i18n="docUploadH">{pair(KO, "docUploadH", ("Upload a document", "문서 올리기"))}</h3>
            </div>
            <div class="doc-panel-body">
              <form class="doc-form" id="docUploadForm" enctype="multipart/form-data">
                <div class="field">
                  <label for="docType" data-i18n="docLblType">{pair(KO, "docLblType", ("Document type", "문서 유형"))}</label>
                  <select id="docType" name="doc_type">
{type_options}
                  </select>
                </div>
                <div class="field">
                  <label for="docFile" data-i18n="docLblFile">{pair(KO, "docLblFile", ("File <span class=\"req\">*</span>", "파일 <span class=\"req\">*</span>"))}</label>
                  <div class="doc-file-pick">
                    <input class="doc-file-input" id="docFile" name="file" type="file" accept=".pdf,.hwpx,.docx,.xlsx,.csv,.png,.jpg,.jpeg,.txt,.md">
                    <button class="doc-file-btn" type="button" id="docFileBtn" aria-controls="docFile" aria-describedby="docFileHint" data-i18n="docFileBtn">{pair(KO, "docFileBtn", ("Choose file", "파일 선택"))}</button>
                    <span class="doc-file" id="docFileHint" aria-live="polite">No file chosen</span>
                  </div>
                </div>
                <div class="field">
                  <label for="docNote" data-i18n="docLblNote">{pair(KO, "docLblNote", ("Note (optional)", "메모(선택)"))}</label>
                  <input id="docNote" name="note" type="text" maxlength="500" placeholder="Signed copy / revision 2" data-i18n-ph="docPhNote">
                </div>
                <button class="btn btn-primary" type="submit" id="docUploadBtn" data-i18n="docUploadBtn">{pair(KO, "docUploadBtn", ("Upload to this case", "이 건에 올리기"))}</button>
                <p class="doc-upload-msg" id="docUploadMsg" role="status" aria-live="polite"></p>
              </form>
              <p class="doc-rules" data-i18n="docRules">{pair(KO, "docRules", (
                  "<b>Up to 5MB.</b> PDF · HWPX · DOCX · XLSX · CSV · PNG · JPG · TXT · MD. Executables, HTML and scripts are refused. Files stay in a private store and are opened only by this case's request id and email.",
                  "<b>최대 5MB.</b> PDF · HWPX · DOCX · XLSX · CSV · PNG · JPG · TXT · MD. 실행파일·HTML·스크립트는 받지 않습니다. 파일은 비공개 저장소에 남고, 이 건의 접수번호와 이메일로만 열립니다."))}</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
</main>
"""


def js_block():
    ko_json = json.dumps(KO, ensure_ascii=False, indent=2)
    meta = json.dumps({"industry": {"en": "Case status & document box", "ko": "진행 조회 & 문서함"}, "mail": MAIL},
                      ensure_ascii=False)
    return f"""
<script>
window.B2B_KO = {ko_json};
window.B2B_META = {meta};
window.B2B_API = "{API_BASE}";
</script>
<script src="../assets/b2b.js?v={JS_VER}"></script>
{NAV.JS}
<script>
/* ---------- 진행 조회 & 문서함 ---------- */
(function () {{
  "use strict";
  var API = (window.B2B_API || "{API_BASE}").replace(/\\/+$/, "");
  var $ = function (id) {{ return document.getElementById(id); }};
  var state = {{ requestId: "", email: "", data: null, busy: false }};

  var T = {{
    ko: {{
      need: "접수번호와 이메일을 넣어 주십시오.",
      badEmail: "이메일 형식을 확인해 주십시오.",
      busy: "조회 중…",
      notFound: "그 접수번호의 건을 찾지 못했습니다. 접수 확인 메일의 번호를 다시 확인해 주십시오.",
      mismatch: "접수번호와 접수에 쓴 이메일이 맞지 않습니다. 둘 다 접수할 때 쓴 값이어야 합니다.",
      invalid: "접수번호 형식이 아닙니다 — 접수번호(uuid 전체 또는 앞 8자리)를 넣어 주십시오.",
      rate: "조회가 너무 잦습니다. 잠시 뒤 다시 시도해 주십시오.",
      offline: "API에 연결하지 못했습니다. 네트워크를 확인한 뒤 다시 시도해 주십시오.",
      found: "조회했습니다. 아래에서 진행 상태와 문서를 확인하십시오.",
      none: "아직 오고 간 문서가 없습니다. 아래에서 NCNDA·사양서를 올리면 여기에 나타납니다.",
      noFile: "올릴 파일을 선택해 주십시오.",
      noFileChosen: "선택된 파일 없음",
      uploading: "올리는 중…",
      uploaded: "보관했습니다. 아래 목록에 방금 올린 문서가 보입니다.",
      upErr: "올리지 못했습니다: ",
      received: "접수",
      company: "회사", stateLabel: "진행 상태", receivedAt: "접수 시각", case: "접수번호",
      docType: "유형", sender: "발신", file: "파일", time: "시각", action: "내려받기",
      count: function (n) {{ return "문서 " + n + "건"; }},
      buyer: "바이어", desk: "AIDODO 데스크",
      test: "테스트 건"
    }},
    en: {{
      need: "Enter the request id and the email used for the inquiry.",
      badEmail: "Please check the email address.",
      busy: "Looking up…",
      notFound: "No inquiry matches that request id. Please re-check the number in your acknowledgement mail.",
      mismatch: "The request id and the email do not match. Both must be the ones used for the inquiry.",
      invalid: "That is not a request id — enter the uuid (or its first 8 characters).",
      rate: "Too many lookups. Please try again shortly.",
      offline: "Could not reach the API. Check the network and try again.",
      found: "Found it. The state and the documents are below.",
      none: "No documents yet. Upload an NCNDA or a specification below and it will appear here.",
      noFile: "Choose a file to upload.",
      noFileChosen: "No file chosen",
      uploading: "Uploading…",
      uploaded: "Stored. The document you just sent is at the top of the list.",
      upErr: "Upload failed: ",
      received: "Received",
      company: "Company", stateLabel: "State", receivedAt: "Received", case: "Request id",
      docType: "Type", sender: "From", file: "File", time: "Time", action: "Download",
      count: function (n) {{ return n + (n === 1 ? " document" : " documents"); }},
      buyer: "Buyer", desk: "AIDODO desk",
      test: "Test case"
    }}
  }};

  function lang() {{ return document.documentElement.getAttribute("lang") === "ko" ? "ko" : "en"; }}
  function t(key) {{ var d = T[lang()]; return d[key]; }}

  function setMsg(text, kind) {{
    var el = $("docMsg");
    el.textContent = text || "";
    if (kind) el.setAttribute("data-kind", kind); else el.removeAttribute("data-kind");
  }}

  function esc(s) {{
    return String(s === undefined || s === null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
  }}

  function bytes(n) {{
    if (n === null || n === undefined) return "—";
    if (n < 1024) return n + " B";
    if (n < 1024 * 1024) return (n / 1024).toFixed(1) + " KB";
    return (n / (1024 * 1024)).toFixed(2) + " MB";
  }}

  function pickedFile() {{
    var el = $("docFile");
    return el && el.files && el.files.length ? el.files[0] : null;
  }}

  /* 파일 선택 상태를 지금 언어로 그린다 — 미선택이면 「선택된 파일 없음 / No file chosen」,
     선택됐으면 「파일명 · 크기」. 언어 전환이든 업로드 후 초기화든 이 함수 하나를 거친다. */
  function syncFileUi() {{
    var hint = $("docFileHint");
    if (!hint) return;
    var f = pickedFile();
    if (f) {{
      hint.textContent = f.name + " · " + bytes(f.size);
      hint.setAttribute("data-kind", "set");
    }} else {{
      hint.textContent = t("noFileChosen");
      hint.removeAttribute("data-kind");
    }}
  }}

  function when(iso) {{
    if (!iso) return "—";
    var d = new Date(iso);
    if (isNaN(d.getTime())) return String(iso).slice(0, 16).replace("T", " ");
    var p = function (n) {{ return n < 10 ? "0" + n : "" + n; }};
    return d.getFullYear() + "-" + p(d.getMonth() + 1) + "-" + p(d.getDate()) + " " + p(d.getHours()) + ":" + p(d.getMinutes());
  }}

  function render(data) {{
    state.data = data;
    $("docIntro").hidden = true;
    $("docCase").hidden = false;

    var docs = data.documents || [];
    var summary = $("docSummary");
    summary.innerHTML =
      '<div><dt>' + esc(t("case")) + '</dt><dd class="mono" style="font-size:12.5px;font-weight:600;overflow-wrap:anywhere">' + esc(data.request_id) + (data.is_test ? ' <span class="doc-badge">' + esc(t("test")) + '</span>' : '') + '</dd></div>' +
      '<div><dt>' + esc(t("company")) + '</dt><dd>' + esc(data.company || "—") + (data.vertical ? '<small>' + esc(data.vertical) + (data.quantity ? ' · ' + esc(data.quantity) : '') + (data.market ? ' → ' + esc(data.market) : '') + '</small>' : '') + '</dd></div>' +
      '<div><dt>' + esc(t("stateLabel")) + '</dt><dd><span class="doc-badge">' + esc(data.state_label || data.status || "—") + '</span></dd></div>' +
      '<div><dt>' + esc(t("receivedAt")) + '</dt><dd style="font-size:13px;font-weight:600">' + esc(when(data.received_at)) + '</dd></div>';

    $("docCount").textContent = t("count")(docs.length);
    var list = $("docList");
    if (!docs.length) {{
      list.innerHTML = '<div class="doc-empty">' + esc(t("none")) + '</div>';
      return;
    }}
    var rows = docs.map(function (d) {{
      var sender = d.sender_role === "desk" ? t("desk") : t("buyer");
      var dl = d.download_url
        ? '<a class="doc-dl" href="' + esc(d.download_url) + '" rel="noopener">' + esc(t("action")) + ' ↓</a>'
        : '<span class="doc-small">—</span>';
      return '<tr>' +
        '<td><span class="doc-type">' + esc(d.doc_type_label || d.doc_type) + '</span>' + (d.note ? '<div class="doc-small">' + esc(d.note) + '</div>' : '') + '</td>' +
        '<td><span class="doc-sender">' + esc(sender) + '</span></td>' +
        '<td><b style="overflow-wrap:anywhere">' + esc(d.filename) + '</b><div class="doc-small">' + esc(bytes(d.bytes)) + '</div></td>' +
        '<td class="doc-small doc-col-time">' + esc(when(d.created_at)) + '</td>' +
        '<td>' + dl + '</td>' +
        '</tr>';
    }}).join("");
    list.innerHTML = '<div class="tbl-wrap" style="border:0;border-radius:0;box-shadow:none">' +
      '<table class="tbl doc-list-table" style="min-width:640px"><thead><tr>' +
      '<th scope="col">' + esc(t("docType")) + '</th>' +
      '<th scope="col">' + esc(t("sender")) + '</th>' +
      '<th scope="col">' + esc(t("file")) + '</th>' +
      '<th scope="col" class="doc-col-time">' + esc(t("time")) + '</th>' +
      '<th scope="col">' + esc(t("action")) + '</th>' +
      '</tr></thead><tbody>' + rows + '</tbody></table></div>';
  }}

  function showMsg(kind, text) {{
    setMsg(text, kind);
  }}

  function lookup() {{
    var id = ($("docRequestId").value || "").trim();
    var email = ($("docEmail").value || "").trim();
    if (!id || !email) {{ showMsg("err", t("need")); return; }}
    if (!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{{2,}}$/.test(email)) {{ showMsg("err", t("badEmail")); return; }}
    state.requestId = id;
    state.email = email;
    $("docLookupBtn").disabled = true;
    showMsg("", t("busy"));
    var url = API + "/v1/b2b/inquiries/" + encodeURIComponent(id) + "?email=" + encodeURIComponent(email) + "&lang=" + lang();
    fetch(url, {{ headers: {{ accept: "application/json" }}, cache: "no-store" }})
      .then(function (res) {{
        return res.json().catch(function () {{ return {{}}; }}).then(function (body) {{ return {{ status: res.status, body: body }}; }});
      }})
      .then(function (r) {{
        if (r.status === 200 && r.body && r.body.ok) {{
          render(r.body);
          showMsg("ok", t("found"));
          var u = new URL(location.href);
          u.searchParams.set("request_id", id);
          u.searchParams.set("email", email);
          history.replaceState(null, "", u.toString());
          return;
        }}
        if (r.status === 404) showMsg("err", t("notFound"));
        else if (r.status === 403) showMsg("err", t("mismatch"));
        else if (r.status === 400 || r.status === 409) showMsg("err", t("invalid"));
        else if (r.status === 429) showMsg("err", t("rate"));
        else showMsg("err", (r.body && (r.body.note_en || r.body.error)) || t("offline"));
      }})
      .catch(function () {{ showMsg("err", t("offline")); }})
      .then(function () {{ $("docLookupBtn").disabled = false; }});
  }}

  function upload(ev) {{
    ev.preventDefault();
    var fileEl = $("docFile");
    var msg = $("docUploadMsg");
    msg.removeAttribute("data-kind");
    if (!state.requestId) {{ setMsg("err", t("need")); return; }}
    if (!fileEl.files || !fileEl.files.length) {{ msg.textContent = t("noFile"); msg.setAttribute("data-kind", "err"); return; }}
    var fd = new FormData();
    fd.set("file", fileEl.files[0]);
    fd.set("doc_type", $("docType").value);
    fd.set("email", state.email);
    var note = ($("docNote").value || "").trim();
    if (note) fd.set("note", note);
    fd.set("lang", lang());
    $("docUploadBtn").disabled = true;
    msg.textContent = t("uploading");
    fetch(API + "/v1/b2b/inquiries/" + encodeURIComponent(state.requestId) + "/documents", {{
      method: "POST", body: fd, headers: {{ accept: "application/json" }}
    }})
      .then(function (res) {{
        return res.json().catch(function () {{ return {{}}; }}).then(function (body) {{ return {{ status: res.status, body: body }}; }});
      }})
      .then(function (r) {{
        if (r.status === 201 && r.body && r.body.ok) {{
          msg.textContent = t("uploaded");
          msg.setAttribute("data-kind", "ok");
          fileEl.value = "";
          syncFileUi();
          $("docNote").value = "";
          lookup();
          return;
        }}
        var why = (r.body && (r.body.message_en || r.body.message_ko || r.body.error)) || ("HTTP " + r.status);
        msg.textContent = t("upErr") + why;
        msg.setAttribute("data-kind", "err");
      }})
      .catch(function () {{ msg.textContent = t("offline"); msg.setAttribute("data-kind", "err"); }})
      .then(function () {{ $("docUploadBtn").disabled = false; }});
  }}

  $("docLookup").addEventListener("submit", function (e) {{ e.preventDefault(); lookup(); }});
  $("docUploadForm").addEventListener("submit", upload);
  $("docFileBtn").addEventListener("click", function () {{ $("docFile").click(); }});
  $("docFile").addEventListener("change", syncFileUi);
  /* 언어가 바뀌면(버튼·드롭다운·해시 어느 경로든) 미선택 문구를 새 언어로 바꾼다. */
  if (window.MutationObserver) {{
    new MutationObserver(function () {{ syncFileUi(); }})
      .observe(document.documentElement, {{ attributes: true, attributeFilter: ["lang"] }});
  }}

  /* 언어가 바뀌면 결과 화면을 다시 그린다(문구·유형 라벨·진행 상태). */
  document.querySelectorAll(".lang-btn[data-lang]").forEach(function (b) {{
    b.addEventListener("click", function () {{ if (state.data) {{ lookup(); }} }});
  }});
  var sel = document.querySelector("[data-lang-select]");
  if (sel) sel.addEventListener("change", function () {{ if (state.data) {{ lookup(); }} }});
  window.addEventListener("hashchange", function () {{ if (state.data) {{ lookup(); }} }});

  /* 주소에 값이 실려 오면 바로 조회한다(?request_id=…&email=… · 접수 확인 메일의 링크). */
  var q = new URLSearchParams(location.search);
  var qid = q.get("request_id") || q.get("id");
  if (qid) $("docRequestId").value = qid;
  if (q.get("email")) $("docEmail").value = q.get("email");
  syncFileUi();
  if (qid && q.get("email")) lookup();
}})();
</script>
</body>
</html>
"""


def build_status():
    KO.clear()
    parts = [head(), header(KO, status_page=True), hero()]
    html = "".join(parts)
    html += footer(KO, guide_page=True, card="../#desk-contacts", eco=ecosystem(KO, "b2b")) + js_block()
    d = ROOT / SLUG
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(html, encoding="utf-8")
    print("built", SLUG, len(html), "bytes")


def build_stub():
    title = esc(TITLE[1])
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="robots" content="noindex,follow">
<link rel="canonical" href="{SITE}/{SLUG}/">
<meta http-equiv="refresh" content="0; url=../{SLUG}/">
<link rel="alternate" hreflang="en" href="{SITE}/{SLUG}/">
<link rel="stylesheet" href="../assets/b2b.css?v={CSS_VER}">
<style>
  body{{display:flex;align-items:center;justify-content:center;min-height:100vh;background:#0F172A;color:#fff;text-align:center;padding:24px;}}
  .stub{{max-width:520px;}}
  .stub p{{margin-top:14px;font-size:14.5px;line-height:1.7;color:#C3CEDF;}}
  .stub a{{color:#D9BE93;}}
  .stub .btn{{margin-top:22px;}}
</style>
<script>location.replace("../{SLUG}/" + (location.hash || ""));</script>
</head>
<body>
  <div class="stub">
    <p class="eyebrow">진행 조회 · 문서함</p>
    <h1 style="font-size:26px">진행 조회 &amp; 문서함</h1>
    <p>진행 조회 &amp; 문서함 페이지로 이동합니다. 잠시 후 자동으로 열리지 않으면 아래 링크를 눌러 주십시오.</p>
    <a class="btn btn-light" href="../{SLUG}/">열기 ↗</a>
  </div>
</body>
</html>
"""


if __name__ == "__main__":
    build_status()
    s = ROOT / KO_SLUG
    s.mkdir(exist_ok=True)
    (s / "index.html").write_text(build_stub(), encoding="utf-8")
    print("built stub", KO_SLUG, "->", SLUG)
