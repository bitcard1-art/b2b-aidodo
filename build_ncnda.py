# -*- coding: utf-8 -*-
"""Builds the AIDODO one-page NCNDA (24 months) in English and Korean.

    python3 work/b2b-aidodo/build_ncnda.py

Outputs
    downloads/AIDODO_NCNDA_24M_EN.pdf
    downloads/AIDODO_NCNDA_24M_KO.pdf
    work/b2b-aidodo/screenshots/2026-12-11-ncnda/ncnda-{EN,KO}.png  (proof renders)

Typeset directly with PyMuPDF primitives rather than the Story/HTML engine, so the
column widths and the one-page fit are exact: every block is measured before it is
drawn, the body size is the largest at which the whole agreement still ends above the
footer on one A4 page, and any remaining slack is shared out between the blocks so the
page is filled rather than bottom-heavy.

Palette and voice follow downloads/AIDODO_B2B_운영가이드.pdf (navy #1E2C47,
gold #B08344, white). Latin uses Liberation Sans / Mono; Hangul uses NanumGothic.
"""
from pathlib import Path

import pymupdf

HERE = Path(__file__).resolve().parent
LIB = "/usr/share/fonts/truetype/liberation"
KR_DIR = str(HERE / "fonts")
SHOT_DIR = HERE / "screenshots" / "2026-12-11-ncnda"

PAGE = pymupdf.paper_rect("a4")
W, H = PAGE.width, PAGE.height
M = 34.0
X0, X1 = M, W - M
CW = X1 - X0
BOTTOM = H - M - 26            # content must end above this line
SLACK = 6.0

# ------------------------------------------------------------------ palette
NAVY = (30 / 255, 44 / 255, 71 / 255)
GOLD = (176 / 255, 131 / 255, 68 / 255)
GOLDTX = (0.796, 0.643, 0.416)     # gold on navy
BRONZE = (138 / 255, 90 / 255, 18 / 255)
INK = (38 / 255, 49 / 255, 63 / 255)
MUT = (92 / 255, 106 / 255, 126 / 255)
PALE = (124 / 255, 138 / 255, 156 / 255)
RULE = (0.878, 0.906, 0.937)
RULE2 = (0.68, 0.72, 0.78)
BANDTXT = (0.745, 0.788, 0.855)
PANEL = (0.984, 0.988, 0.996)
META_BG = (0.957, 0.969, 0.980)

# ------------------------------------------------------------------ fonts
FILES = {
    "FR": f"{LIB}/LiberationSans-Regular.ttf",
    "FB": f"{LIB}/LiberationSans-Bold.ttf",
    "FM": f"{LIB}/LiberationMono-Regular.ttf",
    "FK": f"{KR_DIR}/NanumGothic-Regular.ttf",
    "FKB": f"{KR_DIR}/NanumGothic-Bold.ttf",
}
MEASURE = {k: pymupdf.Font(fontfile=v) for k, v in FILES.items()}
MAP = {
    "EN": {"r": "FR", "b": "FB", "k": "FK", "kb": "FKB", "m": "FM"},
    "KO": {"r": "FK", "b": "FKB", "k": "FK", "kb": "FKB", "m": "FM"},
}


def tw(s, style, size, lang):
    return MEASURE[MAP[lang][style]].text_length(s, size)


def asc(style, lang):
    f = MEASURE[MAP[lang][style]]
    return f.ascender, f.descender


class Sheet:
    """A vertical cursor that either draws (page given) or only measures."""

    def __init__(self, lang, size, page=None, pad=0.0):
        self.lang = lang
        self.s = size
        self.p = page
        self.pad = pad
        self.y = M

    # --- primitives
    def text(self, x, ybase, s, style, size, color):
        if self.p is not None and s:
            self.p.insert_text((x, ybase), s, fontname=MAP[self.lang][style],
                               fontsize=size, color=color)

    def runs(self, x, ybase, segs, size, color):
        for s, st in segs:
            self.text(x, ybase, s, st, size, color)
            x += tw(s, st, size, self.lang)
        return x

    def text_r(self, xright, ybase, s, style, size, color):
        self.text(xright - tw(s, style, size, self.lang), ybase, s, style, size, color)

    def rect(self, r, fill=None, stroke=None, width=0.0):
        if self.p is not None:
            self.p.draw_rect(pymupdf.Rect(r), color=stroke, fill=fill, width=width)

    def line(self, x1, y1, x2, y2, color, width=0.6):
        if self.p is not None:
            self.p.draw_line(pymupdf.Point(x1, y1), pymupdf.Point(x2, y2),
                             color=color, width=width)

    def base(self, top, size, style, lead):
        a, d = asc(style, self.lang)
        return top + (lead - size * (a - d)) / 2 + size * a

    # --- text flow
    def tokens(self, segs, size=None):
        size = self.s if size is None else size
        toks, cur = [], []
        for text, style in segs:
            parts = text.split(" ")
            for j, piece in enumerate(parts):
                if j > 0 and cur:
                    toks.append(cur)
                    cur = []
                if piece:
                    cur.append((piece, style))
        if cur:
            toks.append(cur)
        return [(t, sum(tw(s, st, size, self.lang) for s, st in t)) for t in toks]

    def space_w(self, style="r", size=None):
        return tw(" ", style, self.s if size is None else size, self.lang)

    def wrap(self, segs, w, size=None):
        size = self.s if size is None else size
        sp = self.space_w("r", size)
        lines, line, lw = [], [], 0.0
        for tok, wid in self.tokens(segs, size):
            add = wid if not line else sp + wid
            if line and lw + add > w:
                lines.append((line, lw))
                line, lw = [tok], wid
            else:
                line.append(tok)
                lw += add
        if line:
            lines.append((line, lw))
        return lines

    def para(self, x, y, w, segs, size=None, lead=None, color=INK,
             justify=False, indent=0.0):
        size = self.s if size is None else size
        lead = round(size * 1.45, 2) if lead is None else lead
        sp = self.space_w("r", size)
        yy = y
        lines = self.wrap(segs, w - indent, size)
        for i, (ln, lw) in enumerate(lines):
            last = i == len(lines) - 1
            ind = indent if i == 0 else 0.0
            avail = w - ind
            gaps = len(ln) - 1
            extra = (avail - lw) if (justify and not last and gaps > 0) else 0.0
            add = extra / gaps if gaps else 0.0
            lx = x + ind
            yb = self.base(yy, size, "r", lead)
            for j, tok in enumerate(ln):
                for s, st in tok:
                    self.text(lx, yb, s, st, size, color)
                    lx += tw(s, st, size, self.lang)
                if j < len(ln) - 1:
                    st = tok[-1][1]
                    self.text(lx, yb, " ", st, size, color)
                    lx += tw(" ", st, size, self.lang) + add
            yy += lead
        return yy

    def nlines(self, segs, w, size):
        return max(1, len(self.wrap(segs, w, size)))


# ------------------------------------------------------------------ content
EN_CLAUSES = [
    ("Purpose and Introduction.",
     "The Desk introduces the Counterparty to an identified manufacturer or buyer (the “Introduced Party”) for "
     "a specific sourcing inquiry (the “Purpose”). Each Introduction is made in writing, names the Introduced "
     "Party and the products concerned, and is recorded at the Desk."),
    ("Confidential Information.",
     "“Confidential Information” means anything the Desk or the Introduced Party discloses in connection with "
     "the Purpose, marked confidential or not: the name, address and contact details of the Introduced Party; "
     "factory prices, including the FOB unit price, MOQ and lead times; formulations, INCI lists, drawings, "
     "specifications, test reports, certificates and other dossiers; and the terms of any quotation, order or "
     "commission. The Counterparty uses it only for the Purpose, keeps it secret with at least the care it "
     "applies to its own confidential information, and discloses it to no third party without the Desk’s prior "
     "written consent — except to its own employees and professional advisers who need it for the Purpose and "
     "are bound by equivalent obligations."),
    ("Non-Circumvention.",
     "For the Term, the Counterparty shall not, directly or indirectly — including through an affiliate, agent "
     "or any other intermediary — contact, solicit, negotiate with, contract with, buy from or sell to the "
     "Introduced Party for the Purpose, or place the same business with another intermediary in order to bypass "
     "the Desk, without the Desk’s prior written consent. A transaction with the Introduced Party in the "
     "products concerned is presumed to result from the Introduction."),
    ("Term of Twenty-Four Months.",
     "This Agreement runs for twenty-four (24) months from the date of the Introduction (the “Term”). The "
     "obligations in clauses 2 and 3 continue throughout the Term and, where a transaction is concluded within "
     "it, until that transaction is complete. Trade secrets stay protected after the Term for as long as they "
     "remain secret."),
    ("Nature of the Desk.",
     "The Desk is an independent sourcing desk. It does not manufacture, hold stock, resell, act as importer of "
     "record or issue certificates, and it is not a party to the sale between the Counterparty and the "
     "Introduced Party. The goods are paid for directly between them; the Desk is paid as agreed in writing on "
     "the FOB value."),
    ("Remedies.",
     "A breach of clause 2 or 3 causes harm that money cannot fully repair, so the Desk may seek an injunction "
     "in addition to damages and recover its reasonable costs of enforcement."),
    ("Governing Law and Disputes.",
     "This Agreement is governed by the laws of the Republic of Korea. The parties submit to the exclusive "
     "jurisdiction of the Seoul Central District Court (SEOUL_CENTRAL) as the court of first instance."),
    ("General.",
     "This is the entire agreement between the parties on its subject, and an amendment is valid only in "
     "writing signed by both. It may be signed in counterparts, and a signed copy sent by e-mail or as a PDF is "
     "valid and binding."),
]

KO_CLAUSES = [
    ("목적 및 소개.",
     "갑은 특정 소싱 문의(이하 “목적”)를 위하여 확인된 제조사 또는 바이어(이하 “소개 상대방”)를 을에게 "
     "소개합니다. 소개는 서면으로 하고 소개 상대방과 대상 제품을 명시하며, 갑의 기록에 남깁니다."),
    ("비밀정보와 비밀유지.",
     "“비밀정보”란 목적과 관련하여 갑 또는 소개 상대방이 공개한 일체의 정보로서, 비밀로 표시되었는지와 "
     "무관하게 다음을 포함합니다. 소개 상대방의 상호·주소·연락처, 공장 단가(FOB 단가·MOQ·납기 포함), "
     "처방·INCI·도면·규격·성적서·인증서 등 자료, 견적·주문·수수료의 거래 조건. 을은 비밀정보를 목적 외로 "
     "사용하지 않고, 자사의 비밀정보에 준하는 주의로 관리하며, 갑의 사전 서면 동의 없이 제3자에게 "
     "공개하지 않습니다. 다만 목적 수행에 필요하고 동등한 의무를 부담하는 자사 임직원과 전문 자문인에게는 "
     "공개할 수 있습니다."),
    ("우회금지.",
     "을은 존속기간 동안 갑의 사전 서면 동의 없이, 직접 또는 간접으로(계열사·대리인·그 밖의 중개인을 "
     "통하는 경우를 포함) 소개 상대방과 접촉·권유·협상하거나 계약하는 행위를 하지 않으며, 동일한 거래를 "
     "다른 중개인에게 넘겨 갑을 우회하지 않습니다. 대상 제품에 관하여 소개 상대방과 체결한 거래는 그 "
     "소개로 인한 것으로 추정합니다."),
    ("존속기간 24개월.",
     "이 계약은 소개일로부터 24개월(이하 “존속기간”) 동안 유효합니다. 제2조와 제3조의 의무는 존속기간 동안 "
     "계속되고, 그 기간에 거래가 성립한 경우 해당 거래가 종료될 때까지 유지됩니다. 영업비밀은 존속기간이 "
     "지난 뒤에도 비밀이 유지되는 동안 보호됩니다."),
    ("데스크의 지위와 대금.",
     "갑은 독립된 소싱 데스크로서 제조·재고 보유·재판매를 하지 않고, 수입자나 인증 발급기관이 아니며, 을과 "
     "소개 상대방 사이 매매계약의 당사자가 아닙니다. 물품대금은 을과 소개 상대방이 직접 주고받고, 갑의 "
     "보수는 서면으로 합의한 바에 따라 FOB 가액을 기준으로 정산합니다."),
    ("손해배상과 금지청구.",
     "제2조 또는 제3조의 위반은 금전으로 전부 회복하기 어려운 손해를 발생시키므로, 갑은 손해배상과 별도로 "
     "그 행위의 금지를 청구할 수 있고, 이를 위하여 지출한 합리적인 비용을 상환받을 수 있습니다."),
    ("준거법 및 관할.",
     "이 계약은 대한민국 법을 준거법으로 하며, 분쟁은 서울중앙지방법원을 제1심 전속관할 법원으로 합니다."),
    ("일반조항.",
     "이 계약은 그 사항에 관한 양 당사자 사이의 완전한 합의이며, 변경은 양 당사자가 서명한 서면으로만 "
     "효력이 있습니다. 각자 서명한 사본으로 체결할 수 있고, 전자우편이나 PDF로 주고받은 서명본은 유효한 "
     "원본으로 봅니다."),
]


def T(lang):
    if lang == "EN":
        return dict(
            kick=[("AIDODO GLOBAL TRADE  ·  B2B SOURCING DESK", "m")],
            title="Non-Circumvention and Non-Disclosure Agreement",
            sub="One page  ·  24 months  ·  Signed before a manufacturer or a buyer is named",
            mark1="NCNDA", mark2="24 MONTHS", mark3="English  ·  Rev. 1.0  ·  2026-12",
            meta=[("AGREEMENT NO.", ""), ("EFFECTIVE DATE", ""),
                  ("TERM", "24 months from the Introduction"),
                  ("GOVERNING LAW", "Republic of Korea")],
            a_lab="PARTY A  ·  THE DESK",
            a_cap=[("operated by KRSYS Inc. (", "r"), ("주식회사 케이알시스", "k"), (")  ·  “the Desk”", "r")],
            b_lab="PARTY B  ·  THE COUNTERPARTY",
            b_cap=[("“the Counterparty”  ·  Buyer or Manufacturer (state which)", "r")],
            a_rows=[("Company", [("AIDODO Global Trade", "r")]),
                    ("Representative", [("Youngdo Lee (", "r"), ("이영도", "k"), ("), Founder & Chairman", "r")]),
                    ("Address", [("Seoul, Republic of Korea", "r")]),
                    ("Email", [("bitcard1@gmail.com", "r")]),
                    ("Web", [("https://b2b.aidodo.kr", "r")])],
            b_rows=[("Company", []), ("Representative", []), ("Address", []),
                    ("Email", []), ("Role", [])],
            pre=("This Agreement is entered into by the parties below on the date of the last signature below "
                 "(the “Effective Date”). It governs every Introduction the Desk makes to the Counterparty from "
                 "that date, and every exchange of information that follows it."),
            clauses=EN_CLAUSES,
            ex_lab="EXECUTION",
            ex_note=("Two signed copies, or one signed copy exchanged by e-mail, are sufficient. A company seal "
                     "or stamp may be used in place of a handwritten signature."),
            ex_a=("For AIDODO Global Trade", "KRSYS Inc.  ·  the Desk"),
            ex_b=("For the Counterparty", "Company  ·  the Counterparty"),
            ex_fields=["Date", "Company Name", "Name & Title", "Signature"],
            foot_l="AIDODO Global Trade   ·   operated by KRSYS Inc.   ·   b2b.aidodo.kr   ·   bitcard1@gmail.com",
            foot_r="NCNDA · EN · 1/1",
            justify=True,
        )
    return dict(
        kick=[("AIDODO GLOBAL TRADE  ·  B2B  ", "m"), ("소싱 데스크", "kb")],
        title="비밀유지 및 우회금지 계약서",
        sub="1장  ·  24개월  ·  제조사 또는 바이어의 실명을 알리기 전에 체결",
        mark1="NCNDA", mark2="24개월", mark3="국문  ·  Rev. 1.0  ·  2026-12",
        meta=[("계약번호", ""), ("발효일", ""), ("존속기간", "소개일로부터 24개월"),
              ("준거법", "대한민국 법")],
        a_lab="제1당사자  ·  중개 데스크",
        a_cap=[("주식회사 케이알시스가 운영  ·  이하 “갑”", "r")],
        b_lab="제2당사자  ·  상대방",
        b_cap=[("이하 “을”  ·  바이어 또는 제조사(표시)", "r")],
        a_rows=[("회사명", [("AIDODO Global Trade", "r")]),
                ("대표자", [("이영도 (Youngdo Lee)  ·  창업자·의장", "r")]),
                ("소재지", [("대한민국 서울", "r")]),
                ("이메일", [("bitcard1@gmail.com", "r")]),
                ("사이트", [("https://b2b.aidodo.kr", "r")])],
        b_rows=[("회사명", []), ("대표자", []), ("주소", []), ("이메일", []), ("구분", [])],
        pre=("이 계약은 아래 당사자가 마지막으로 서명한 날(이하 “발효일”)에 체결되며, 그날 이후 갑이 을에게 "
             "하는 모든 소개와 그에 따르는 정보의 교환에 적용됩니다."),
        clauses=KO_CLAUSES,
        ex_lab="서명",
        ex_note=("서명본은 각 1부씩, 또는 전자우편으로 주고받은 1부로 충분합니다. 자필 서명 대신 법인 인감 "
                 "또는 사용인감을 날인할 수 있습니다."),
        ex_a=("갑  ·  AIDODO Global Trade", "주식회사 케이알시스  ·  중개 데스크"),
        ex_b=("을  ·  상대방", "회사명  ·  대표자"),
        ex_fields=["일자", "회사명", "성명 · 직위", "서명 (인)"],
        foot_l="AIDODO Global Trade   ·   operated by KRSYS Inc.   ·   b2b.aidodo.kr   ·   bitcard1@gmail.com",
        foot_r="NCNDA · KO · 1/1",
        justify=False,
    )


# ------------------------------------------------------------------ blocks
def draw_banner(sh, d):
    h = 88.0
    sh.rect((X0, M, X1, M + h), fill=NAVY)
    pad = 13.0

    tsize, tlead = 15.4, 18.6
    kick_h, sub_h = 6.4, 9.8
    tlines = sh.nlines([(d["title"], "b")], CW - pad * 2 - 100, tsize)
    th = tlead * tlines
    block = kick_h + 5.5 + th + 4.6 + sub_h
    y = M + (h - block) / 2
    sh.runs(X0 + pad, y + kick_h - 0.6, d["kick"], 5.8, GOLDTX)
    y += kick_h + 5.5
    y = sh.para(X0 + pad, y, CW - pad * 2 - 100, [(d["title"], "b")], size=tsize, lead=tlead,
                color=(1, 1, 1), justify=False)
    y += 4.6
    sh.text(X0 + pad, sh.base(y, 7.0, "r", sub_h), d["sub"], "r", 7.0, BANDTXT)

    rx = X1 - pad
    sh.text_r(rx, M + 30, d["mark1"], "m", 5.7, GOLDTX)
    sh.text_r(rx, M + 46, d["mark2"], "b", 9.6, (1, 1, 1))
    sh.text_r(rx, M + 58, d["mark3"], "r", 6.2, (0.62, 0.68, 0.76))

    sh.rect((X0, M + h, X1, M + h + 2.8), fill=GOLD)
    sh.y = M + h + 2.8


def draw_meta(sh, d):
    top = sh.y
    h = 27.0
    sh.rect((X0, top, X1, top + h), fill=META_BG, stroke=RULE, width=0.5)
    widths = [100, 100, 168, 159]
    x = X0
    for i, (k, v) in enumerate(d["meta"]):
        if i:
            sh.line(x, top + 5, x, top + h - 5, RULE, 0.5)
        st = "m" if sh.lang == "EN" else "r"
        sh.text(x + 8, top + 9.4, k, st, 5.4 if sh.lang == "EN" else 6.0, PALE)
        if v:
            sh.text(x + 8, top + 20.4, v, "b", 7.2, NAVY)
        x += widths[i]
    sh.y = top + h


def draw_parties(sh, d):
    top = sh.y + 11 + sh.pad
    gap = 10.0
    pw = (CW - gap) / 2
    pad = 8.0
    lab_h = 7.0
    head, row_h = [], []
    for side in ("a", "b"):
        ncap = sh.nlines(d[f"{side}_cap"], pw - pad * 2, 6.4)
        head.append(lab_h + 3.0 + 8.9 * ncap + 5.0)
        row_h.append([11.7 * sh.nlines(v, pw - pad * 2 - 58, 6.9) + 1.4 if v else 12.4
                      for _, v in d[f"{side}_rows"]])
    head_h = max(head)
    rows_h = [max(row_h[0][i], row_h[1][i]) for i in range(5)]
    h = head_h + sum(rows_h) + 7.0

    for side, x in (("a", X0), ("b", X0 + pw + gap)):
        sh.rect((x, top, x + pw, top + h), fill=PANEL)
        sh.line(x, top, x + pw, top, GOLD, 1.9)
        sh.line(x, top, x, top + h, (0.906, 0.925, 0.953), 0.5)
        sh.line(x + pw, top, x + pw, top + h, (0.906, 0.925, 0.953), 0.5)
        sh.line(x, top + h, x + pw, top + h, (0.906, 0.925, 0.953), 0.5)
        yy = top + 9.0
        if sh.lang == "EN":
            sh.text(x + pad, yy, d[f"{side}_lab"], "m", 5.5, BRONZE)
        else:
            sh.text(x + pad, yy, d[f"{side}_lab"], "b", 6.4, (0.541, 0.353, 0.071))
        yy += 3.0 + 4.4
        yy = sh.para(x + pad, yy - 4.4, pw - pad * 2, d[f"{side}_cap"], size=6.4,
                     lead=8.9, color=MUT)
        yy += 5.0
        for i, (label, val) in enumerate(d[f"{side}_rows"]):
            if val:
                sh.text(x + pad, yy + 8.2, label, "r", 6.4, PALE)
                sh.para(x + pad + 58, yy + 1.6, pw - pad * 2 - 58, val, size=6.9,
                        lead=11.7, color=INK)
            else:
                sh.text(x + pad, yy + 7.6, label, "r", 6.4, PALE)
                sh.line(x + pad + 58, yy + 11.0, x + pw - pad, yy + 11.0, RULE2, 0.6)
            yy += rows_h[i]
    sh.y = top + h


def draw_clauses(sh, d):
    y = sh.y + 11 + sh.pad
    num_w = 16.0
    size = sh.s
    lead = round(size * 1.44, 2)
    for i, (title, body) in enumerate(d["clauses"], start=1):
        segs = [(title + " ", "b"), (body, "r")]
        segs2 = []
        for s, st in segs:
            if "SEOUL_CENTRAL" in s:
                a, b = s.split("SEOUL_CENTRAL")
                segs2 += [(a, st), ("서울중앙지방법원", "k"), (b, st)]
            else:
                segs2.append((s, st))
        sh.text(X0, sh.base(y, size, "r", lead), str(i), "m", size * 0.86, GOLD)
        y = sh.para(X0 + num_w, y, CW - num_w, segs2, size=size, lead=lead,
                    justify=d["justify"])
        y += 4.2 + sh.pad * 0.8
    sh.y = y - 4.2 - sh.pad * 0.8


def draw_execution(sh, d):
    top = sh.y + 12 + sh.pad
    lab_w = 58.0
    sh.text(X0, top + 6.2, d["ex_lab"], "m" if sh.lang == "EN" else "b",
            5.8 if sh.lang == "EN" else 6.8, BRONZE)
    sh.line(X0 + lab_w, top + 2.2, X1, top + 2.2, (0.847, 0.875, 0.910), 0.8)

    y = top + 17
    colw = (CW - 16) / 2
    for side, x in (("a", X0), ("b", X0 + colw + 16)):
        h_, s_ = d[f"ex_{side}"]
        sh.text(x, y + 7.6, h_, "b", 7.9, NAVY)
        sh.text(x, y + 17.8, s_, "r", 6.4, PALE)
        yy = y + 26
        for i, f in enumerate(d["ex_fields"]):
            last = i == len(d["ex_fields"]) - 1
            ly = yy + (24.6 if last else 13.6)
            sh.text(x, ly - 3.0, f, "r", 6.4, MUT)
            sh.line(x + 58, ly, x + colw, ly, RULE2, 0.6)
            yy += 26.0 if last else 15.4
        y_end = yy
    sh.y = y_end + 6


def draw_note(sh, d):
    size = sh.s - 1.4
    sh.para(X0, sh.y + 2 + sh.pad * 0.5, CW, [(d["ex_note"], "r")], size=size,
            lead=size * 1.5, color=PALE)
    sh.y = sh.y + 2 + size * 1.5 + 1


def draw_footer(page, d):
    y = H - M + 2
    page.draw_line(pymupdf.Point(X0, y), pymupdf.Point(X1, y), color=RULE, width=0.6)
    page.insert_text((X0, y + 11), d["foot_l"], fontname="FR", fontsize=6.4,
                     color=(0.49, 0.55, 0.62))
    w = MEASURE["FM"].text_length(d["foot_r"], 6.0)
    page.insert_text((X1 - w, y + 11), d["foot_r"], fontname="FM", fontsize=6.0,
                     color=(0.49, 0.55, 0.62))


def layout(lang, size, page=None, pad=0.0, exec_extra=0.0):
    d = T(lang)
    sh = Sheet(lang, size, page, pad)
    draw_banner(sh, d)
    draw_meta(sh, d)
    sh.y = sh.para(X0, sh.y + 8 + pad, CW, [(d["pre"], "r")], size=size,
                   lead=size * 1.44, justify=d["justify"])
    draw_parties(sh, d)
    draw_clauses(sh, d)
    sh.y += exec_extra
    draw_execution(sh, d)
    draw_note(sh, d)
    return sh.y, d


def fit_size(lang):
    s = 9.4
    while s >= 6.6:
        end, _ = layout(lang, round(s, 1))
        if end <= BOTTOM - SLACK:
            return round(s, 1), end
        s -= 0.1
    raise SystemExit(f"{lang} does not fit at 6.6pt")


def fit_pad(lang, size):
    best = 0.0
    p = 0.0
    while p <= 7.0:
        end, _ = layout(lang, size, pad=p)
        if end > BOTTOM - SLACK:
            break
        best, p = p, p + 0.25
    return best


def build(lang, size, pad, exec_extra, out_pdf):
    doc = pymupdf.open()
    page = doc.new_page(width=W, height=H)
    need = {"EN": ["FR", "FB", "FM", "FK"], "KO": ["FR", "FK", "FKB", "FM"]}[lang]
    for name in need:
        page.insert_font(fontname=name, fontfile=FILES[name])
    end, d = layout(lang, size, page, pad, exec_extra)
    draw_footer(page, d)

    t = ("AIDODO Global Trade — Non-Circumvention and Non-Disclosure Agreement (24 months)"
         if lang == "EN" else "AIDODO Global Trade — 비밀유지 및 우회금지 계약서 (24개월)")
    sub = ("One-page NCNDA, 24 months, laws of the Republic of Korea, Seoul Central District Court"
           if lang == "EN" else "1장 NCNDA, 24개월, 대한민국 법, 서울중앙지방법원 전속관할")
    doc.set_metadata({
        "title": t,
        "author": "AIDODO Global Trade · KRSYS Inc. (주식회사 케이알시스)",
        "subject": sub,
        "keywords": "NCNDA, non-circumvention, non-disclosure, 24 months, AIDODO Global Trade, KRSYS",
        "creator": "AIDODO Global Trade",
    })
    doc.subset_fonts()
    doc.save(out_pdf, garbage=4, deflate=True, deflate_fonts=True)
    doc.close()

    chk = pymupdf.open(out_pdf)
    assert chk.page_count == 1, f"{out_pdf}: {chk.page_count} pages"
    p = chk[0]
    SHOT_DIR.mkdir(parents=True, exist_ok=True)
    png = SHOT_DIR / f"ncnda-{lang}.png"
    p.get_pixmap(dpi=170).save(png)
    print(f"{lang}: body {size}pt, pad {pad} | content ends y={end:.0f} of {BOTTOM - SLACK:.0f} "
          f"| {Path(out_pdf).stat().st_size / 1024:.0f} KB | pages {chk.page_count} "
          f"| fonts {sorted({f[3].split('+')[-1] for f in p.get_fonts()})} | png {png}")
    chk.close()


if __name__ == "__main__":
    e_en, _ = fit_size("EN")
    e_ko, _ = fit_size("KO")
    size = min(e_en, e_ko)
    print(f"fit size: EN {e_en} / KO {e_ko} -> common {size}")
    for lang, out in (("EN", "downloads/AIDODO_NCNDA_24M_EN.pdf"),
                      ("KO", "downloads/AIDODO_NCNDA_24M_KO.pdf")):
        pad = fit_pad(lang, size)
        end, _ = layout(lang, size, pad=pad)
        build(lang, size, pad, max(0.0, (BOTTOM - SLACK) - end), out)
