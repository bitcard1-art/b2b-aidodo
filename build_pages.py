# -*- coding: utf-8 -*-
"""Builds the AIDODO Global Trade vertical pages, the Korean path stubs and sitemap.xml.

Run from work/b2b-aidodo:
    python3 build_pages.py

Outputs:
    cosmetics/index.html  semiconductor/index.html  ingredients/index.html  healthcare/index.html
    logistics/index.html  manufacturing/index.html  compliance/index.html
    화장품/ · 반도체/ · 원료/ · 헬스케어/ · 물류/ · 제조/ · 인증/  (redirect stubs)
    sitemap.xml
"""
import re
from pathlib import Path

from vertical_content import VERTICALS, DOC_COLS

ROOT = Path(__file__).resolve().parent
SITE = "https://b2b.aidodo.kr"
MAIL = "godori@aidodo.kr"
PANC = "https://panc.krsys.net/c/"

# 2026-12-17: 문의 창구를 본부장 1인에서 업종별 실무 담당자 판크 명함으로 전면 교체.
# 9대 본부 42명 실무 담당자 + 규제·인증 데스크 4인 중 이 데스크(7개 업종 전용관)에 해당하는 카드.
STAFF = {
    "yujinseo": dict(name="유진서", en="Jinseo Yoo", id="cmxof3c51009uds6z7w5ejdz4", photo="yujinseo.jpg",
                     role=("Head of B2B Global Sourcing &amp; Trade", "B2B 글로벌 소싱·무역 본부장"),
                     sub=("AIDODO · 27 yrs · general &amp; executive inquiries", "AIDODO · 27년 차 · 총괄·대표 문의")),
    "jominseo": dict(name="조민서", en="Minseo Jo", id="cmxogffcv00hhds6z89eg4gtr", photo="jominseo.jpg",
                     role=("K-Beauty &amp; Healthcare Sourcing Lead", "K-뷰티·헬스케어 소싱 팀장"),
                     sub=("AIDODO Global Sourcing &amp; Trade · 22 yrs", "AIDODO 글로벌 소싱·무역 본부 · 22년 차")),
    "hanjiho": dict(name="한지호", en="Jiho Han", id="cmxogizzz00ibds6zgaogg6ue", photo="hanjiho.jpg",
                    role=("Semiconductor &amp; Precision Machining Sourcing Lead", "반도체·정밀가공 소싱 팀장"),
                    sub=("AIDODO Global Sourcing &amp; Trade · 26 yrs", "AIDODO 글로벌 소싱·무역 본부 · 26년 차")),
    "seoyujin": dict(name="서유진", en="Yujin Seo", id="cmxogmmue00j0ds6z5qgwprh0", photo="seoyujin.jpg",
                     role=("Functional Ingredients &amp; Materials Sourcing Lead", "기능성 원료·소재 소싱 팀장"),
                     sub=("AIDODO Global Sourcing &amp; Trade · 24 yrs", "AIDODO 글로벌 소싱·무역 본부 · 24년 차")),
    "gangtaemin": dict(name="강태민", en="Taemin Kang", id="cmxogrkdl00kuds6zkow6iywu", photo="gangtaemin.jpg",
                       role=("Global Logistics, Forwarding &amp; Customs Lead", "글로벌 물류·포워딩·통관 팀장"),
                       sub=("AIDODO Global Sourcing &amp; Trade · 23 yrs", "AIDODO 글로벌 소싱·무역 본부 · 23년 차")),
    "yunharin": dict(name="윤하린", en="Harin Yoon", id="cmxogucfr00lids6zvlkhyqww", photo="yunharin.jpg",
                     role=("Global Buyer Matching &amp; English Offers", "해외 바이어 매칭·영문 오퍼 총괄"),
                     sub=("AIDODO Global Sourcing &amp; Trade · 25 yrs", "AIDODO 글로벌 소싱·무역 본부 · 25년 차")),
    "kimseohyun": dict(name="Trần Minh Thư", en="Trần Minh Thư", ko="Trần Minh Thư<span>쩐 민 트</span>", id="cmxqrqzu700t4jgl1hxg6jsfx", photo="kimseohyun.jpg",
                       role=("Vietnam Cosmetics DAV Notification &amp; Certification", "베트남 화장품 DAV 공시·인증 본부장"),
                       sub=("AIDODO Global Regulatory &amp; Certification Desk", "AIDODO 글로벌 규제·인증 데스크")),
    "leenagyeong": dict(name="Putri Wulandari", en="Putri Wulandari", ko="Putri Wulandari<span>푸트리 울란다리</span>", id="cmxqs29wo00ucjgl1oix1bgir", photo="leenagyeong.jpg",
                        role=("Indonesia Cosmetics BPOM Notification &amp; Certification", "인도네시아 화장품 BPOM 통지·인증 본부장"),
                        sub=("AIDODO Global Regulatory &amp; Certification Desk", "AIDODO 글로벌 규제·인증 데스크")),
    "choedohyeon": dict(name="최도현", en="Dohyun Choi", id="cmxqs5wta000o9w8xu1c707iz", photo="choedohyeon.jpg",
                        role=("Regulatory Document Review", "규제 문서 검토 담당"),
                        sub=("AIDODO Global Regulatory &amp; Certification Desk", "AIDODO 글로벌 규제·인증 데스크")),
    "jangminseok": dict(name="장민석", en="Minseok Jang", id="cmxqs9rgs001a9w8xwszmdnrk", photo="jangminseok.jpg",
                        role=("Customs &amp; FTA", "관세·FTA 담당"),
                        sub=("AIDODO Global Regulatory &amp; Certification Desk", "AIDODO 글로벌 규제·인증 데스크")),
}

# 업종 전용관별 대표 실무 담당자 1인
VERTICAL_LEAD = {
    "cosmetics": "jominseo",
    "semiconductor": "hanjiho",
    "ingredients": "seoyujin",
    "healthcare": "jominseo",
    "logistics": "gangtaemin",
    "manufacturing": "hanjiho",
    "compliance": "choedohyeon",
}
# 전용관 카드 아래 함께 붙이는 전문 담당자(규제·인증 데스크 등)
VERTICAL_EXPERTS = {
    "cosmetics": ["kimseohyun", "leenagyeong"],
    "logistics": ["jangminseok"],
    "compliance": ["kimseohyun", "leenagyeong", "jangminseok"],
}

CARD = PANC + STAFF["yujinseo"]["id"]  # 허브 안내용 총괄 카드


def staff_of(v):
    return STAFF[VERTICAL_LEAD[v["slug"]]]


def card_of(v):
    """업종 전용관이 문의 창구로 쓰는 판크 명함 URL = 그 업종 실무 담당자."""
    return PANC + staff_of(v)["id"]


def special_card_of(v):
    """푸터 하단 링크 — 업종 담당자 명함과 같은 카드."""
    return card_of(v)


def esc(s: str) -> str:
    return re.sub(r"&(?!(?:amp|lt|gt|quot|#\d+|#x[0-9A-Fa-f]+);)", "&amp;", s)


COMMON = {
    "brandSub": ("Global Trade · B2B Desk", "글로벌 트레이드 · B2B 데스크"),
    "navVert": ("All verticals", "업종별 전용관"),
    "navGov": ("Governance", "거래 통제"),
    "navGuide": ("Guide", "이용안내"),
    "footGuide": ("Visitor guide", "이용안내"),
    # 사업자 정보 · 약관 링크 (kpn.mysoma.space 기준, AIDODO 8대 플랫폼 공통)
    "bizName": ("KRSYS Inc. · CEO Youngdo Lee",
                "주식회사 케이알시스 (KRSYS Inc.) · 대표이사 이영도"),
    # 통신판매업 신고번호는 영문에서도 한글이 남지 않게 로마자 표기로 적는다(2026-12-17).
    "bizReg": ("Business registration no. 214-87-82859 · E-commerce registration 2014-Gyeonggi-Gwangmyeong-0064",
               "사업자등록번호 214-87-82859 · 통신판매업신고 제2014-경기광명-0064호"),
    "bizAddr": ("B-1008, 60 Haan-ro, Gwangmyeong-si, Gyeonggi-do, Korea (Soha-dong, Gwangmyeong Technopark)",
                "경기도 광명시 하안로 60, B동 1008호 (소하동, 광명테크노파크)"),
    "bizContact": ("Tel +82-2-1544-7668 · ydlee@krsys.net",
                   "대표전화 02-1544-7668 · 이메일 ydlee@krsys.net"),
    "bizTerms": ("Terms of Service", "이용약관"),
    "bizPrivacy": ("Privacy Policy", "개인정보처리방침"),
    "bizInfo": ("Business information", "사업자 정보"),
    "navPrin": ("Trade principles", "거래 원칙"),
    # 2026-12-17: 접수 진행 조회 + 문서함(/status/) — 바이어·데스크가 같은 화면에서 서류를 주고받는다.
    "navStatus": ("Documents", "문서함"),
    "footDocs": ("Case status &amp; document box", "진행 조회 &amp; 문서함"),
    "navCta": ("Send an inquiry", "문의하기"),
    "navAccount": ("Account", "내 계정"),
    "crumbHome": ("B2B sourcing desk", "B2B 소싱 데스크"),
    "trustOp": ("Operated by <b>Jinseo Yoo</b>, Head of B2B Global Sourcing &amp; Trade — each vertical has a named working lead",
                "<b>유진서</b> 본부장 총괄 — 7개 전용관마다 실무 담당자가 직접 응대 · AIDODO B2B 글로벌 소싱·무역 본부"),
    "trustArch": ("27 years in B2B sourcing and cross-border trade · vertical leads 22–26 yrs",
                  "B2B 글로벌 소싱·무역 27년 차 · 업종 담당 22~26년 차"),
    "trustPat": ("Korean patent applications 10-2026-0142305 · 10-2026-0142332",
                 "국내 특허출원 10-2026-0142305 · 10-2026-0142332"),
    "trustKrsys": ("krsys.net ↗", "krsys.net ↗"),
    # inquiry block (side)
    "cL2": ("Email", "이메일"),
    "cL3": ("Reply", "회신"), "cL3v": ("Within 30 minutes, Korean business hours (KST)", "한국 영업시간(KST) 기준 30분 이내"),
    # PANC business-card preview (photo + name + industry title + live CTA)
    "pcSub": ("Head of B2B Sourcing &amp; Trade, AIDODO", "AIDODO B2B 글로벌 소싱·무역 본부장 (27년 차)"),
    "pcCta": ("Live inquiry, 24 hours a day", "24시간 실시간 문의"),
    # 해외 바이어용 한 줄 — 판크 명함 바로 아래 (2026-12-17)
    "pcEnNote": ("English inquiry welcome — write in English on this AI card and the answer comes back in English, 24 hours a day.",
                 "영문 문의 가능 — 이 AI 명함에 영어로 남기면 영어로 답합니다. 24시간 열려 있습니다."),
    # hero third button — straight to that vertical's working lead PANC card (24/7)
    "heroCta3": ("Working lead's PANC · 24/7 inquiry ↗", "담당자 PANC 24시간 문의 ↗"),
    # form
    "lblRole": ("I am writing as <span class=\"req\">*</span>", "문의 주체 <span class=\"req\">*</span>"),
    "roleBuyer": ("Global buyer / importer", "해외 바이어 / 수입사"),
    "roleMaker": ("Manufacturer / supplier", "제조사 / 공급사"),
    "lblCompany": ("Company <span class=\"req\">*</span>", "회사명 <span class=\"req\">*</span>"),
    "phCompany": ("Company name", "회사명"),
    "lblName": ("Contact name", "담당자명"),
    "phName": ("Full name", "이름"),
    "lblEmail": ("Email <span class=\"req\">*</span>", "이메일 <span class=\"req\">*</span>"),
    "phEmail": ("you@company.com", "you@company.com"),
    "lblMarket": ("Target market", "목표 시장"),
    "phMarket": ("Country or region", "국가 또는 지역"),
    "lblVertical": ("Vertical", "업종"),
    "vertLock": ("Fixed by the page you opened", "지금 열린 페이지 기준으로 고정"),
    "lblCategory": ("Category", "카테고리"),
    "lblQty": ("Estimated quantity", "예상 수량"),
    "phQty": ("e.g. 3,000 pcs / SKU", "예: SKU당 3,000개"),
    "lblMsg": ("What do you need?", "무엇이 필요하십니까"),
    "phMsg": ("Product, destination port, document or certification you must have, and the date you need it.",
              "제품, 도착항, 반드시 갖춰야 하는 서류·인증, 필요한 시점을 적어 주십시오."),
    "submit": ("Prepare inquiry", "문의 내용 정리"),
    "privacyInline": ("Nothing is stored in your browser.", "브라우저에 아무것도 저장하지 않습니다."),
    "privacy": ("Your details are used only to answer this inquiry — no mailing list, no third party. Submitting records the "
                "inquiry at our desk and shows you a summary you can keep.",
                "입력하신 정보는 이 문의에 답하기 위해서만 사용합니다. 메일링 리스트나 제3자에게 넘기지 않습니다. 제출하면 문의가 "
                "데스크에 접수되고, 보관할 수 있는 요약문이 함께 표시됩니다."),
    "resH": ("Inquiry summary ready", "문의 내용이 정리되었습니다"),
    "resP": ("Copy it, or open it in your mail app addressed to our desk. The first reply includes which documents we can "
             "already confirm and what we still need from the manufacturer.",
             "복사하거나, 메일 앱에서 데스크 앞으로 바로 보내실 수 있습니다. 첫 회신에는 지금 확인 가능한 서류와 제조사에 더 받아야 할 "
             "항목을 함께 적어 보냅니다."),
    "resCopy": ("Copy summary", "문의문 복사"),
    "resMail": ("Open in email", "메일로 보내기"),
    "resCard": ("Ask the lead on PANC ↗", "담당자 판크 명함으로 문의 ↗"),
    "errRequired": ("Company and email are required.", "회사명과 이메일을 입력해 주십시오."),
    "errEmail": ("Please check the email address.", "이메일 주소 형식을 확인해 주십시오."),
    "copied": ("Copied", "복사되었습니다"),
    # related
    "relEyebrow": ("Other verticals", "다른 업종"),
    "relH2": ("One governance, several product tracks.", "통제는 하나, 제품 트랙은 여럿."),
    "relLead": ("The three-gate check, the NCNDA, the standard PI and the TRACE log do not change with the product. What changes "
                "is the regulation, so each vertical is opened with its own document set.",
                "3단계 점검, NCNDA, 표준 PI, TRACE 기록은 제품이 바뀌어도 그대로입니다. 바뀌는 것은 규제이므로, 업종마다 전용 서류 "
                "세트로 엽니다."),
    "relAll": ("See all verticals on the desk page ↗", "데스크 메인에서 업종 전체 보기 ↗"),
    # footer
    "footIntro": ("Cross-border B2B sourcing desk for small and mid-sized companies, on both sides of the border. Korea first, "
                  "open worldwide. Independent, document-first, operated under KRSYS Inc. governance.",
                  "국경 양쪽 중소기업을 위한 크로스보더 B2B 소싱 데스크. 한국 우선·전 세계 오픈. 독립적이고 서류를 먼저 보며, "
                  "케이알시스 거버넌스 아래 운영합니다."),
    "footNav": ("Desk", "데스크"),
    "footVert": ("Verticals", "업종별 전용관"),
    "footContact": ("Contact", "연락"),
    "footCard": ("Working lead PANC card ↗", "담당자 판크 명함 ↗"),
    "footLegal": ("<b>AIDODO Global Trade</b> is an independent sourcing desk run by the B2B Global Sourcing &amp; Trade "
                  "division of KRSYS Inc. (AIDODO), headed by Jinseo Yoo. It is not a manufacturer, brand owner, importer of record or registration agent, and it issues "
                  "no certificate of any kind. Product safety, formula and GMP compliance remain with the manufacturer; "
                  "registration, import licensing, local labelling and customs clearance remain with the importer of record. "
                  "Korean patent applications 10-2026-0142305 and 10-2026-0142332 are filed and not yet granted. The desk operates "
                  "its first partner network in Korea and accepts inquiries for other markets; no partner, supplier or "
                  "certificate is claimed for a market where none is confirmed. Nothing on this "
                  "page is an offer, a certificate, or a guarantee of registration, approval or customs clearance in any market. "
                  "Prices, quantities and lead times are provisional until a manufacturer confirms them in writing and they are "
                  "issued on a proforma invoice.",
                  "<b>AIDODO Global Trade</b>는 주식회사 케이알시스(KRSYS Inc.)의 B2B 글로벌 소싱·무역 본부가 운영하는 독립 소싱 데스크입니다. 제조사, 브랜드 "
                  "오너, 수입자(Importer of Record), 등록 대행사가 아니며 어떤 인증서도 발급하지 않습니다. 제품 안전성·배합·GMP "
                  "준수는 제조사 책임이고, 등록·수입 허가·현지 라벨·통관은 수입자 책임입니다. 국내 특허출원 "
                  "10-2026-0142305, 10-2026-0142332는 출원 상태로 아직 등록되지 않았습니다. 데스크는 한국 파트너망을 1차로 "
                  "운영하며 다른 시장의 문의도 받습니다. 확인되지 않은 시장의 파트너·공급사·인증서를 주장하지 않습니다. "
                  "이 페이지의 어떤 문장도 청약, 인증서, "
                  "또는 통관·등록·승인 보장이 아닙니다. 가격·수량·납기는 제조사가 서면으로 확정하고 프로포마 인보이스로 "
                  "발급하기 전까지 가견적입니다."),
    "footLoc": ("Seoul, Korea", "서울, 대한민국"),
    # footer cross-link to the cloud AX SaaS product (cloud.aidodo.kr)
    "footCloudLead": ("<b>Running this desk is one thing; installing the same engine in your own company is another.</b> "
                      "A company adopting cloud AX SaaS — the same three layers, its own tenant and permissions — gets it as "
                      "<b>AX Cloud</b>, on the same KRSYS infrastructure.",
                      "<b>이 데스크를 쓰는 일과, 같은 엔진을 자기 회사에 설치하는 일은 다릅니다.</b> 같은 3계층을 자기 테넌트와 "
                      "권한으로 들이는 클라우드 AX SaaS가 <b>AX Cloud</b>이며, 케이알시스의 같은 인프라 위에서 제공됩니다."),
    "footCloudCta": ("AX Cloud · cloud.aidodo.kr ↗", "AX Cloud · cloud.aidodo.kr ↗"),
    # coverage line under every hero — Korea first, every market open for inquiry
    "covLine": ("Korea is the first partner network in operation — inquiries from any country are received, screened and "
                "matched in English and Korean, 24 hours a day.",
                "한국 파트너망을 1차로 가동 중입니다. 어느 나라에서 오는 문의든 24시간 영문·국문으로 접수·검증·매칭합니다."),
}

# 거래 비용 구조 4줄 박스 (2026-12-17) — 요율 · 부담 주체 · 정산 시점 · 비수탁.
# 요율 숫자는 llms.txt 표기 원칙(공급사·시험소·포워더 실명과 공장 단가·운임·수수료 **수치**는 사이트에 싣지 않는다)과
# CS 사실 문장 `b2b_fee`(「사이트에 요율은 표기하지 않습니다」)에 따라 화면에 쓰지 않고,
# 약관 제7조와 같은 문장으로 「FOB 금액 기준 · 품목·규모별 협의」라고 적는다.
FEE_HEAD = ("What the desk costs — four lines", "데스크 비용 — 네 줄")
FEE_SUB = ("Rate · who pays · when it is settled · custody", "요율 · 부담 주체 · 정산 시점 · 비수탁")
FEE_LABELS = [("Rate", "요율"), ("Who pays", "부담 주체"), ("Settled", "정산 시점"), ("Custody", "비수탁")]
FEE_NOTE = (
    "The rate and the payment timing are agreed in writing for each transaction and written on the PI. Nothing here is a "
    "quote or an offer — the binding terms are the ones both sides signed. See the <a href=\"/terms.html\">Terms of "
    "Service, Article 7</a> and the <a href=\"/safety/\">safe-trade standard</a>.",
    "요율과 지급 시점은 거래별로 서면 합의해 PI에 적습니다. 이 화면의 어떤 내용도 견적·청약이 아니며, 구속력은 양측이 서명한 "
    "계약서에 있습니다. <a href=\"/terms.html\">이용약관 제7조</a> · <a href=\"/safety/\">안전거래 4단계 표준</a>을 함께 보십시오.")

# 상품 중개 트랙(화장품·반도체·원료·헬스케어·제조) — 약관 제7조와 같은 사실
FEE_ROWS_GOODS = [
    ("On the <strong>FOB value</strong> of a transaction that actually closes. The rate depends on the item, the volume and "
     "the terms, and is agreed in writing for each deal.",
     "<strong>성사된 거래의 FOB 금액</strong> 기준입니다. 요율은 품목·수량·조건에 따라 달라지며 거래마다 서면으로 합의합니다."),
    ("The <strong>supplier</strong> — the manufacturer or exporter, i.e. the seller. No separate brokerage fee is charged to "
     "the buyer.",
     "<strong>공급사</strong>(제조사·수출사, 매도인)가 부담합니다. 바이어에게는 별도 중개수수료를 청구하지 않습니다."),
    ("<strong>When payment is received and the deal closes.</strong> No start-up fee and no listing fee — if no order "
     "closes, nothing is owed.",
     "<strong>대금이 입금되고 거래가 성사될 때</strong> 정산합니다. 착수비·입점비는 없고, 주문이 성사되지 않으면 청구도 없습니다."),
    ("AIDODO is <strong>not a party to the sale, not a payment guarantee, and not a custodian of funds</strong>. The trade "
     "payment runs between buyer and supplier.",
     "AIDODO는 <strong>수출입 당사자·지급보증기관·대금 수탁기관이 아닙니다</strong>. 매매 대금은 바이어와 공급사 사이에서 직접 오갑니다."),
]

# 서비스 트랙 — 물류는 포워더, 인증은 인정 시험소·대행사가 소개 수수료를 부담한다(각 전용관 기존 문구와 동일).
FEE_ROWS_LOGISTICS = [
    ("A <strong>referral fee from the forwarder</strong>, disclosed before the RFQ goes out. No margin is added to the "
     "freight rate.",
     "<strong>포워더로부터 받는 소개 수수료</strong>입니다. RFQ를 보내기 전에 그 사실을 밝히며, 운임에는 마진을 얹지 않습니다."),
    ("The <strong>forwarder</strong> — the ocean or air freight itself stays on the shipper's own account.",
     "<strong>포워더</strong>가 부담합니다. 실제 운임은 화주 계정으로 그대로 청구됩니다."),
    ("After the <strong>booking and shipment actually close</strong>. Nothing is charged at intake, and nothing is charged if "
     "the booking does not go ahead.",
     "<strong>부킹과 선적이 성사된 뒤</strong> 정산합니다. 접수 단계에서는 청구하지 않고, 부킹이 진행되지 않으면 청구도 없습니다."),
    ("AIDODO is <strong>not the carrier, not the customs broker and not a custodian of funds</strong>. Booking, B/L and "
     "payment run between shipper and forwarder.",
     "AIDODO는 <strong>운송인·관세사·대금 수탁기관이 아닙니다</strong>. 부킹·선하증권·대금은 화주와 포워더 사이에서 직접 처리됩니다."),
]

FEE_ROWS_COMPLIANCE = [
    ("A <strong>referral fee from the testing body</strong> on closed jobs only, at the rate agreed in writing. No margin is "
     "added to test or agency fees.",
     "<strong>인정 시험소·대행사로부터 받는 소개 수수료</strong>로, 성사된 건에 대해서만 서면 합의한 요율로 받습니다. 시험비·대행비에는 "
     "마진을 얹지 않습니다."),
    ("The <strong>testing body or agency</strong> — test fees stay on the client's own account.",
     "<strong>시험소·대행사</strong>가 부담합니다. 시험비는 의뢰 고객 계정으로 그대로 청구됩니다."),
    ("After the <strong>test or certification is awarded</strong>. There is no initial cost, and no charge if the request is "
     "not taken up.",
     "<strong>시험·인증이 성사된 뒤</strong> 정산합니다. 초기 비용은 없고, 요청이 진행되지 않으면 청구도 없습니다."),
    ("AIDODO <strong>issues no certificate and holds no funds</strong>. The certificate comes from the recognised body; the "
     "contract and payment run between client and body.",
     "AIDODO는 <strong>어떤 인증서도 발급하지 않으며 대금을 보관하지 않습니다</strong>. 인증서는 인정 기관이 발급하고, 계약과 대금은 "
     "고객과 기관이 직접 합니다."),
]

FEE_ROWS_BY_SLUG = {"logistics": FEE_ROWS_LOGISTICS, "compliance": FEE_ROWS_COMPLIANCE}

# Korean-manufacturer band (hub + all four verticals). Same promise, same words.
PARTNER = {
    "mkEyebrow": ("For manufacturers &amp; suppliers · our side of the promise",
                  "제조사·공급사를 위한 약속"),
    "mkH2": ("A partner that stays after the first shipment.",
             "첫 선적 뒤에도 남는 파트너."),
    "mkLead": ("We are not a middleman who moves one consignment and disappears. With no upfront cost and no listing fee, "
               "this desk works as your overseas sales office: inquiries that arrive in any time zone are answered in "
               "English, sample hunters and price collectors are filtered out before they reach your team, and each "
               "destination's regulations and export documents are checked before a buyer files them. The manufacturers "
               "introduced today are Korean; a supplier in another country submits the same file and is introduced the "
               "same way, inside a live inquiry.",
               "단발성 물건만 중개하고 빠지는 중개인이 아닙니다. 초기 비용도, 입점비도 0원입니다. 이 데스크가 귀사의 해외 영업 "
               "창구가 되어, 시차와 상관없이 들어오는 해외 문의를 영문으로 응대하고, 샘플·단가만 모으는 문의는 귀사 영업팀에 "
               "닿기 전에 걸러 내며, 수출국별 규제와 서류는 바이어가 제출하기 전에 미리 검증합니다. 지금 소개하는 제조사는 한국 "
               "기업이며, 다른 나라 공급사도 같은 서류로 등록해 진행 중인 문의 안에서 같은 방식으로 소개됩니다."),
    "mk1k": ("Cost", "비용"),
    "mk1h": ("Zero upfront, zero listing fee", "초기 비용 0원, 입점비 0원"),
    "mk1p": ("Nothing is charged to start, and there is no listing fee. The desk is paid only on the FOB value of a "
             "shipment that actually closed — if no order closes, nothing is owed.",
             "시작하는 데 드는 비용도, 입점비도 없습니다. 데스크는 실제로 성사된 거래의 FOB 금액으로만 보수받고, 주문이 "
             "성사되지 않으면 청구도 없습니다."),
    "mk2k": ("Response", "응대"),
    "mk2h": ("An English desk, open around the clock", "24시간 열린 영문 창구"),
    "mk2p": ("Inquiries land from every time zone and are answered in English by the desk itself. In Korean business "
             "hours the first reply goes out within 30 minutes, and that timestamp is kept in the TRACE log.",
             "시차와 상관없이 들어온 문의를 데스크가 직접 영문으로 응대합니다. 한국 영업시간에는 30분 안에 첫 회신을 드리고, "
             "그 시각은 TRACE 기록에 남습니다."),
    "mk3k": ("Filter", "차단"),
    "mk3h": ("Unqualified leads stopped at the door", "가짜 바이어는 문 앞에서"),
    "mk3p": ("Sample hunters and price collectors, and any inquiry outside your real MOQ, are screened out before they "
             "take your sales team's morning. We never invent a smaller MOQ to keep a lead alive.",
             "샘플과 단가만 모으는 문의(체리피커)와 귀사의 실제 MOQ를 벗어난 문의는 영업팀의 아침을 잡아먹기 전에 걸러 "
             "냅니다. 문의를 잡으려고 더 작은 MOQ를 만들어 말하지 않습니다."),
    "mk4k": ("Documents", "서류"),
    "mk4h": ("Export rules and dossiers pre-verified", "수출국 규제·서류 사전 검증"),
    "mk4p": ("The destination's registration route, the document set and whatever is still missing are checked before "
             "your file is sent — so the importer's first filing is the one that passes.",
             "수입국의 등록 경로, 필요한 서류, 아직 빠진 항목을 파일을 넘기기 전에 대조합니다. 수입사의 첫 등록이 한 번에 "
             "통과하도록 미리 맞추는 일입니다."),
    "mkClose": ("Every introduction runs under a one-page NCNDA for 24 months, and payment stays between you and the "
                "buyer, direct. That is the part that matters: <b>a global sales partner that opens the channel with you "
                "and stays to the end.</b>",
                "모든 소개는 1장짜리 NCNDA로 시작해 24개월간 유지되고, 대금은 바이어와 귀사가 직접 주고받습니다. "
                "귀사의 글로벌 판로를 끝까지 함께 여는 <b>가장 든든하고 투명한 해외 영업 파트너</b>가 되겠습니다."),
    "mkCta": ("Write to the desk as a manufacturer", "제조사로 문의하기"),
    # cross-link: the same engine installed inside the customer's own company
    "mkCloud": ("And if you would rather run the same engine inside your own company — inquiries, quotes and settlements "
                "working on your own rules, in your own tenant — that product is "
                "<a href=\"https://cloud.aidodo.kr/\" target=\"_blank\" rel=\"noopener\">AX Cloud · cloud.aidodo.kr ↗</a>. "
                "This desk handles the overseas side; the cloud SaaS installs the same three layers behind your own walls.",
                "같은 엔진을 자기 회사 안에서 돌리고 싶다면 — 문의·견적·정산이 자기 규정대로, 자기 테넌트에서 — 그 상품이 "
                "<a href=\"https://cloud.aidodo.kr/\" target=\"_blank\" rel=\"noopener\">AX Cloud · cloud.aidodo.kr ↗</a>입니다. "
                "해외 영업은 이 데스크가, 같은 3계층의 사내 설치는 클라우드 SaaS가 맞습니다."),
}

SHORT = {
    "cosmetics": ("Cosmetics that pass the first filing: one product track, one document set, no claim that has to be defended.",
                  "첫 신고에 통과하는 화장품. 제품 트랙 하나, 서류 한 세트, 방어할 표방 없음."),
    "semiconductor": ("Packaging and test consumables, spare parts and precision machining, plus rigid, flex and metal-core PCB — quoted from a drawing revision or a Gerber set.",
                      "패키징·테스트 소모품, 예비품, 정밀 가공, 그리고 경성·연성·메탈 PCB. 도면 리비전이나 거버 세트에서 시작하는 견적."),
    "ingredients": ("Cosmetic, food, health-functional and industrial raw materials — the grade decides the document set.",
                    "화장품·식품·건기식·산업용 원료. 등급이 서류 세트를 결정합니다."),
    "healthcare": ("The food track, prepared: GMP, registration and claims rules of their own. Opening after the first cosmetics shipment.",
                   "별도의 식품 트랙. GMP·등록·표방 규정이 따로 있습니다. 화장품 첫 선적 이후 개시."),
    "logistics": ("Export cargo cleared of document errors before the forwarder quotes — then one comparable rate table.",
                  "포워더가 견적하기 전에 서류 오류를 걷어낸 수출 화물. 그다음 하나의 비교 가능한 운임표."),
    "manufacturing": ("Drawings made quotable before a machine shop sees it — then several verified shops, the Korean roster first, RFQ'd at once, one table back.",
                      "가공공장이 보기 전에 견적 가능한 도면으로 정리하고, 검증된 공장 여러 곳(한국 로스터 우선)에 동시 RFQ, 돌아오는 것은 표 하나."),
    "compliance": ("The certificate a product actually needs, fixed before a laboratory is asked — then several bodies, the Korean roster first, quoted on one table.",
                    "시험소에 묻기 전에 정한, 그 제품에 실제로 필요한 인증. 그다음 기관 여러 곳(한국 로스터 우선)의 견적을 표 하나로."),
}


def pair(KO, key, value):
    en, ko = value
    KO[key] = ko
    return esc(en)


def head(v, KO):
    slug = v["slug"]
    name_en, name_ko = v["name_en"], v["name_ko"]
    title_en = esc(v["title"][0])
    title_ko = esc(v["title"][1])
    KO["metaTitle"] = title_ko
    KO["metaDesc"] = v["desc"][1]
    desc_en = esc(v["desc"][0])
    url = f"{SITE}/{slug}/"
    ld = (f'{{"@context":"https://schema.org","@type":"WebPage","name":"{v["title"][0]}","url":"{url}",'
          f'"description":"{v["desc"][0]}",'
          f'"isPartOf":{{"@type":"WebSite","name":"AIDODO Global Trade","url":"https://b2b.aidodo.kr/"}},'
          f'"about":{{"@type":"Service","name":"{name_en} B2B sourcing","serviceType":"B2B sourcing and document desk",'
          f'"provider":{{"@type":"Organization","name":"AIDODO Global Trade",'
          f'"parentOrganization":{{"@type":"Organization","name":"KRSYS Inc.","url":"https://krsys.net"}},'
          f'"founder":{{"@type":"Person","name":"Youngdo Lee","jobTitle":"Founder and Chairman, KRSYS Inc."}},'
          f'"email":"{MAIL}"}}}}}}')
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
<meta name="theme-color" content="#0F172A">
<meta property="og:type" content="website">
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
<link rel="stylesheet" href="../assets/b2b.css?v=20261217fee">
<link rel="stylesheet" href="/assets/legal.css?v=20261212a">
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
"""


def header(KO, guide_page=False, status_page=False):
    cta_href = "../#inquiry" if guide_page else "#inquiry"
    guide_href = "./" if guide_page else "../guide/"
    guide_ac = ' aria-current="page"' if guide_page else ""
    status_href = "./" if status_page else "../status/"
    status_ac = ' aria-current="page"' if status_page else ""
    return f"""
<header class="site-header">
  <div class="nav-inner">
    <a class="brand" href="../" aria-label="AIDODO Global Trade — home">
      <svg class="brand-mark" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="13" fill="#0F172A"/><path d="M18 45 32 18l14 27" stroke="#fff" stroke-width="4.2" fill="none"/><rect x="42" y="43" width="8" height="8" fill="#B08344"/></svg>
      <span class="brand-txt">
        <span class="brand-name">AIDODO</span>
        <span class="brand-sub" data-i18n="brandSub">{pair(KO, "brandSub", COMMON["brandSub"])}</span>
      </span>
    </a>
    <nav class="nav-links" aria-label="Main">
      <a href="../#verticals" data-i18n="navVert">{pair(KO, "navVert", COMMON["navVert"])}</a>
      <a href="../#governance" data-i18n="navGov">{pair(KO, "navGov", COMMON["navGov"])}</a>
      <a href="{guide_href}" data-i18n="navGuide"{guide_ac}>{pair(KO, "navGuide", COMMON["navGuide"])}</a>
      <a href="{status_href}" data-i18n="navStatus"{status_ac}>{pair(KO, "navStatus", COMMON["navStatus"])}</a>
      <a href="../#principles" data-i18n="navPrin">{pair(KO, "navPrin", COMMON["navPrin"])}</a>
    </nav>
    <div class="lang-switch" role="group" aria-label="Language">
      <button class="lang-btn" type="button" data-lang="en" aria-pressed="true">EN</button>
      <button class="lang-btn" type="button" data-lang="ko" aria-pressed="false">KO</button>
    </div>
    <a class="nav-account" href="https://cloud.aidodo.kr/account/" aria-label="Account · 내 계정">
      <svg class="nav-acc-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="8.2" r="3.6"/><path d="M4.9 20a7.1 7.1 0 0 1 14.2 0"/></svg>
      <span class="lbl" data-i18n="navAccount">{pair(KO, "navAccount", COMMON["navAccount"])}</span>
    </a>
    <div class="nav-cta">
      <a class="btn btn-primary btn-sm" href="{cta_href}" data-i18n="navCta">{pair(KO, "navCta", COMMON["navCta"])}</a>
    </div>
  </div>
</header>
"""


def hero(v, KO):
    name = esc(v["name_en"])
    out = [f"""
<main id="top">
  <section class="hero hero--ind">
    <div class="container hero-in">
      <p class="crumb"><a href="../" data-i18n="crumbHome">{pair(KO, "crumbHome", COMMON["crumbHome"])}</a><span class="sep">/</span><b data-i18n="vertName">{name}</b></p>
      <p class="eyebrow" data-i18n="eyebrow">{pair(KO, "eyebrow", v["eyebrow"])}</p>
      <h1 data-i18n="h1">{pair(KO, "h1", v["h1"])}</h1>
      <p class="hero-sub" data-i18n="sub">{pair(KO, "sub", v["sub"])}</p>
      <div class="hero-cta">
        <a class="btn btn-light" href="#inquiry" data-i18n="cta1">{pair(KO, "cta1", v["cta1"])}</a>
        <a class="btn btn-ghost-light" href="{v["cta2_href"]}" data-i18n="cta2">{pair(KO, "cta2", v["cta2"])}</a>
        <a class="btn btn-card-light" href="{card_of(v)}" target="_blank" rel="noopener" data-i18n="cta3">{pair(KO, "cta3", COMMON["heroCta3"])}</a>
      </div>
      <p class="hero-note" data-i18n="note">{pair(KO, "note", v["note"])}</p>
      <p class="hero-note hero-note--cov" data-i18n="covLine">{pair(KO, "covLine", COMMON["covLine"])}</p>
      <div class="board">"""]
    for i, b in enumerate(v["board"], start=1):
        t_en, t_ko, v_en, v_ko, s_en, s_ko = b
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
    return "".join(out)


def verify(v, KO):
    s = v["verify"]
    out = [f"""
  <section class="section" id="verify">
    <div class="container">
      <div class="sec-head">
        <p class="eyebrow" data-i18n="vEyebrow">{pair(KO, "vEyebrow", s["eyebrow"])}</p>
        <h2 data-i18n="vH2">{pair(KO, "vH2", s["h2"])}</h2>
        <p class="lead" data-i18n="vLead">{pair(KO, "vLead", s["lead"])}</p>
      </div>
      <div class="specs">"""]
    for i, sp in enumerate(s["specs"], start=1):
        k_en, k_ko, h_en, h_ko, p_en, p_ko, tags = sp
        KO[f"s{i}k"] = k_ko
        KO[f"s{i}h"] = h_ko
        KO[f"s{i}p"] = p_ko
        KO[f"s{i}t"] = "".join(f"<span>{esc(t)}</span>" for t in tags)
        out.append(f"""
        <article class="spec">
          <span class="k" data-i18n="s{i}k">{esc(k_en)}</span>
          <h3 data-i18n="s{i}h">{esc(h_en)}</h3>
          <p data-i18n="s{i}p">{esc(p_en)}</p>
          <div class="taglist" data-i18n="s{i}t">{KO[f"s{i}t"]}</div>
        </article>""")
    out.append("""
      </div>
    </div>
  </section>
""")
    return "".join(out)


def docs(v, KO):
    d = v["docs"]
    cols = DOC_COLS
    out = [f"""
  <section class="section section--soft" id="documents">
    <div class="container">
      <div class="sec-head">
        <p class="eyebrow" data-i18n="dEyebrow">{pair(KO, "dEyebrow", d["eyebrow"])}</p>
        <h2 data-i18n="dH2">{pair(KO, "dH2", d["h2"])}</h2>
        <p class="lead" data-i18n="dLead">{pair(KO, "dLead", d["lead"])}</p>
      </div>
      <div class="tbl-wrap">
        <table class="tbl">
          <thead>
            <tr>"""]
    for i, (c_en, c_ko) in enumerate(zip(cols[0], cols[1]), start=1):
        KO[f"col{i}"] = c_ko
        out.append(f'<th scope="col" data-i18n="col{i}">{esc(c_en)}</th>')
    out.append("""
            </tr>
          </thead>
          <tbody>""")
    for i, row in enumerate(d["rows"], start=1):
        name_en, name_ko, iss_en, iss_ko, pr_en, pr_ko, ch_en, ch_ko = row
        for k, (en, ko) in zip(("a", "b", "c", "d"), ((name_en, name_ko), (iss_en, iss_ko), (pr_en, pr_ko), (ch_en, ch_ko))):
            KO[f"r{i}{k}"] = ko
        out.append(f"""
            <tr>
              <td><b data-i18n="r{i}a">{esc(name_en)}</b></td>
              <td data-i18n="r{i}b">{esc(iss_en)}</td>
              <td data-i18n="r{i}c">{esc(pr_en)}</td>
              <td data-i18n="r{i}d">{esc(ch_en)}</td>
            </tr>""")
    ck_en, ck_ko, cp_en, cp_ko = d["callout"]
    out.append(f"""
          </tbody>
        </table>
      </div>
      <div class="callout">
        <span class="mark" data-i18n="callMark">{esc(ck_en)}</span>
        <p data-i18n="callP">{esc(cp_en)}</p>
      </div>
    </div>
  </section>
""")
    KO["callMark"] = ck_ko
    KO["callP"] = cp_ko
    return "".join(out)


def rates(v, KO):
    """선택 섹션: 제휴 포워더 운임·리드타임 비교 기준표 (rates 키가 있는 업종만)."""
    r = v.get("rates")
    if not r:
        return ""
    out = [f"""
  <section class="section" id="rates">
    <div class="container">
      <div class="sec-head">
        <p class="eyebrow" data-i18n="rtEyebrow">{pair(KO, "rtEyebrow", r["eyebrow"])}</p>
        <h2 data-i18n="rtH2">{pair(KO, "rtH2", r["h2"])}</h2>
        <p class="lead" data-i18n="rtLead">{pair(KO, "rtLead", r["lead"])}</p>
      </div>
      <div class="tbl-wrap">
        <table class="tbl">
          <thead>
            <tr>"""]
    for j, (c_en, c_ko) in enumerate(r["cols"], start=1):
        KO[f"rtc{j}"] = c_ko
        out.append(f'<th scope="col" data-i18n="rtc{j}">{esc(c_en)}</th>')
    out.append("""
            </tr>
          </thead>
          <tbody>""")
    for i, row in enumerate(r["rows"], start=1):
        out.append("\n            <tr>")
        for j, (en, ko) in enumerate(row, start=1):
            KO[f"rt{i}c{j}"] = ko
            if j == 1:
                out.append(f'\n              <td><b data-i18n="rt{i}c{j}">{esc(en)}</b></td>')
            else:
                out.append(f'\n              <td data-i18n="rt{i}c{j}">{esc(en)}</td>')
        out.append("\n            </tr>")
    nk_en, nk_ko, np_en, np_ko = r["note"]
    KO["rtNoteMark"] = nk_ko
    KO["rtNote"] = np_ko
    out.append(f"""
          </tbody>
        </table>
      </div>
      <div class="callout">
        <span class="mark" data-i18n="rtNoteMark">{esc(nk_en)}</span>
        <p data-i18n="rtNote">{esc(np_en)}</p>
      </div>
    </div>
  </section>
""")
    return "".join(out)


def flow(v, KO):
    f = v["flow"]
    out = [f"""
  <section class="section" id="flow">
    <div class="container">
      <div class="sec-head">
        <p class="eyebrow" data-i18n="fEyebrow">{pair(KO, "fEyebrow", f["eyebrow"])}</p>
        <h2 data-i18n="fH2">{pair(KO, "fH2", f["h2"])}</h2>"""]
    if f["lead"][0]:
        out.append(f"""
        <p class="lead" data-i18n="fLead">{pair(KO, "fLead", f["lead"])}</p>""")
    out.append("""
      </div>
      <div class="flow">""")
    for i, (h_en, h_ko, p_en, p_ko) in enumerate(f["steps"], start=1):
        KO[f"f{i}h"] = h_ko
        KO[f"f{i}p"] = p_ko
        out.append(f"""
        <div>
          <span class="n">{"0" + str(i)}</span>
          <h3 data-i18n="f{i}h">{esc(h_en)}</h3>
          <p data-i18n="f{i}p">{esc(p_en)}</p>
        </div>""")
    out.append("""
      </div>
    </div>
  </section>
""")
    return "".join(out)


def fee(v, KO):
    """거래 비용 구조 4줄 박스 — 요율 · 부담 주체 · 정산 시점 · 비수탁 (모든 업종 전용관)."""
    rows = FEE_ROWS_BY_SLUG.get(v["slug"], FEE_ROWS_GOODS)
    out = [f"""
  <section class="section" id="fee">
    <div class="container">
      <div class="sec-head">
        <p class="eyebrow" data-i18n="feeEyebrow">{pair(KO, "feeEyebrow", ("Trading cost · one box", "거래 비용 · 한눈에"))}</p>
        <h2 data-i18n="feeH2">{pair(KO, "feeH2", ("Who pays the desk, when, and what it never becomes.",
                                                   "데스크 비용은 누가, 언제, 무엇이 아닌지를 네 줄로 적었습니다."))}</h2>
        <p class="lead" data-i18n="feeLead">{pair(KO, "feeLead", (
            "A cross-border deal usually hides the brokerage fee in the price, or finds it at the end. Here it is written before "
            "the first quote: the basis, the party that bears it, the moment it is settled, and the money the desk never holds.",
            "국경을 넘는 거래에서는 중개 수수료가 단가에 숨거나, 끝에 가서야 드러나기 쉬운 부분입니다. 이 데스크는 첫 견적 전에 기준·부담 "
            "주체·정산 시점·보관하지 않는 대금을 먼저 적어 보냅니다."))}</p>
      </div>
      <div class="feebox">
        <div class="feebox-h"><b data-i18n="feeHead">{pair(KO, "feeHead", FEE_HEAD)}</b><span data-i18n="feeSub">{pair(KO, "feeSub", FEE_SUB)}</span></div>
        <div class="feebox-grid">"""]
    for i, ((lab_en, lab_ko), (en, ko)) in enumerate(zip(FEE_LABELS, rows), start=1):
        out.append(f"""
          <div class="frow">
            <b data-i18n="fee{i}k">{pair(KO, f"fee{i}k", (lab_en, lab_ko))}</b>
            <p data-i18n="fee{i}p">{pair(KO, f"fee{i}p", (en, ko))}</p>
          </div>""")
    out.append(f"""
        </div>
      </div>
      <p class="fee-note" data-i18n="feeNote">{pair(KO, "feeNote", FEE_NOTE)}</p>
    </div>
  </section>
""")
    return "".join(out)


def scope(v, KO):
    s = v["scope"]
    out = [f"""
  <section class="section section--soft" id="scope">
    <div class="container">
      <div class="sec-head">
        <p class="eyebrow" data-i18n="scEyebrow">{pair(KO, "scEyebrow", s["eyebrow"])}</p>
        <h2 data-i18n="scH2">{pair(KO, "scH2", s["h2"])}</h2>
        <p class="lead" data-i18n="scLead">{pair(KO, "scLead", s["lead"])}</p>
      </div>
      <dl class="rows">"""]
    for i, (k_en, k_ko, sm_en, sm_ko, p_en, p_ko) in enumerate(s["rows"], start=1):
        KO[f"sc{i}k"] = k_ko + f"<small>{sm_ko}</small>"
        KO[f"sc{i}p"] = p_ko
        out.append(f"""
        <div class="row">
          <dt class="row-k" data-i18n="sc{i}k">{esc(k_en)}<small>{esc(sm_en)}</small></dt>
          <dd><p data-i18n="sc{i}p">{esc(p_en)}</p></dd>
        </div>""")
    out.append("""
      </dl>
    </div>
  </section>
""")
    return "".join(out)


def partner(v, KO):
    """Korean-manufacturer band — same copy on all four verticals."""
    return f"""
  <section class="section section--navy" id="manufacturers">
    <div class="container">
      <div class="sec-head">
        <p class="eyebrow" data-i18n="mkEyebrow">{pair(KO, "mkEyebrow", PARTNER["mkEyebrow"])}</p>
        <h2 data-i18n="mkH2">{pair(KO, "mkH2", PARTNER["mkH2"])}</h2>
        <p class="lead" data-i18n="mkLead">{pair(KO, "mkLead", PARTNER["mkLead"])}</p>
      </div>
      <div class="partner-grid">
        <article class="partner-item">
          <span class="k" data-i18n="mk1k">{pair(KO, "mk1k", PARTNER["mk1k"])}</span>
          <h3 data-i18n="mk1h">{pair(KO, "mk1h", PARTNER["mk1h"])}</h3>
          <p data-i18n="mk1p">{pair(KO, "mk1p", PARTNER["mk1p"])}</p>
        </article>
        <article class="partner-item">
          <span class="k" data-i18n="mk2k">{pair(KO, "mk2k", PARTNER["mk2k"])}</span>
          <h3 data-i18n="mk2h">{pair(KO, "mk2h", PARTNER["mk2h"])}</h3>
          <p data-i18n="mk2p">{pair(KO, "mk2p", PARTNER["mk2p"])}</p>
        </article>
        <article class="partner-item">
          <span class="k" data-i18n="mk3k">{pair(KO, "mk3k", PARTNER["mk3k"])}</span>
          <h3 data-i18n="mk3h">{pair(KO, "mk3h", PARTNER["mk3h"])}</h3>
          <p data-i18n="mk3p">{pair(KO, "mk3p", PARTNER["mk3p"])}</p>
        </article>
        <article class="partner-item">
          <span class="k" data-i18n="mk4k">{pair(KO, "mk4k", PARTNER["mk4k"])}</span>
          <h3 data-i18n="mk4h">{pair(KO, "mk4h", PARTNER["mk4h"])}</h3>
          <p data-i18n="mk4p">{pair(KO, "mk4p", PARTNER["mk4p"])}</p>
        </article>
      </div>
      <div class="partner-close">
        <p data-i18n="mkClose">{pair(KO, "mkClose", PARTNER["mkClose"])}</p>
        <a class="btn btn-light" href="#inquiry" data-i18n="mkCta">{pair(KO, "mkCta", PARTNER["mkCta"])}</a>
      </div>
      <p class="partner-cloud" data-i18n="mkCloud">{pair(KO, "mkCloud", PARTNER["mkCloud"])}</p>
    </div>
  </section>
"""


def panc_card(v, KO):
    """업종 전용관 문의 왼쪽에 놓는 판크 명함 카드 — 그 업종 실무 담당자(사진 + 직함 + 실시간 문의).

    이름은 영어 원문을 HTML 원본으로 두고, 한국어는 KO 사전에서 한글 이름 + 작은 영문명으로 바꾼다.
    (2026-12-17: 한글 이름이 HTML 에 박혀 있어 EN 모드에서 「한지호」가 그대로 남던 문제)
    """
    s = staff_of(v)
    role_en, role_ko = s["role"]
    sub_en, sub_ko = s["sub"]
    name_ko = f'{s["name"]}<span>{s["en"]}</span>'
    label = f'{s["name"]} {s["en"]} — PANC {v["slug"]} working lead card'
    return f"""
          <a class="panc-card panc-card--lead" href="{card_of(v)}" target="_blank" rel="noopener" aria-label="{label}">
            <div class="panc-card-body">
              <img class="panc-card-photo" src="../assets/staff/{s['photo']}" width="92" height="123" loading="lazy" decoding="async" alt="{s['name']} {s['en']} — PANC profile photo">
              <div class="panc-card-id">
                <span class="panc-card-name" data-i18n="pcName">{pair(KO, "pcName", (s['en'], name_ko))}</span>
                <span class="panc-card-rule" aria-hidden="true"></span>
                <span class="panc-card-role" data-i18n="pcRole">{pair(KO, "pcRole", (role_en, role_ko))}</span>
                <span class="panc-card-sub" data-i18n="pcSub">{pair(KO, "pcSub", (sub_en, sub_ko))}</span>
              </div>
            </div>
            <span class="panc-card-badge" aria-hidden="true">PANC AI</span>
            <div class="panc-card-foot">
              <span class="panc-card-live"><i aria-hidden="true"></i><span data-i18n="pcCta">{pair(KO, "pcCta", COMMON["pcCta"])}</span></span>
              <span class="panc-card-arrow" aria-hidden="true">↗</span>
            </div>
          </a>
          <p class="panc-card-note" data-i18n="pcEnNote">{pair(KO, "pcEnNote", COMMON["pcEnNote"])}</p>{staff_extras(v, KO)}"""


def staff_extras(v, KO):
    """전용관 대표 담당자 카드 아래에 붙이는 전문 담당자(규제·인증 데스크 등)."""
    keys = VERTICAL_EXPERTS.get(v["slug"], [])
    if not keys:
        return ""
    items = []
    for k in keys:
        s = STAFF[k]
        r_en, r_ko = s["role"]
        items.append(f"""
            <a class="staff-mini" href="{PANC + s['id']}" target="_blank" rel="noopener" aria-label="{s['name']}{' ' + s['en'] if s['en'] != s['name'] else ''} — PANC card">
              <img class="staff-mini-photo" src="../assets/staff/{s['photo']}" width="40" height="52" loading="eager" decoding="async" alt="{s['name']}{' ' + s['en'] if s['en'] != s['name'] else ''}">
              <span class="staff-mini-body">
                <b data-i18n="smn_{k}">{pair(KO, "smn_" + k, (s['en'], s.get('ko') or f'{s["name"]}<span>{s["en"]}</span>'))}</b>
                <small data-i18n="sm_{k}">{pair(KO, "sm_" + k, (r_en, r_ko))}</small>
              </span>
              <span class="staff-mini-go" aria-hidden="true">↗</span>
            </a>""")
    return f"""
          <div class="staff-extras">
            <p class="staff-extras-h" data-i18n="seH">{pair(KO, "seH", ("Specialist desk for this vertical", "이 업종 전문 담당자"))}</p>
            <div class="staff-mini-grid">{''.join(items)}
            </div>
          </div>"""


def inquiry(v, KO):
    q = v["inquiry"]
    name_en, name_ko = esc(v["name_en"]), v["name_ko"]
    card = card_of(v)
    out = [f"""
  <section class="section" id="inquiry">
    <div class="container">
      <div class="rfq">
        <div class="rfq-side">
          <p class="eyebrow" data-i18n="qEyebrow">{pair(KO, "qEyebrow", q["eyebrow"])}</p>
          <h2 data-i18n="qH2">{pair(KO, "qH2", q["h2"])}</h2>
          <p class="lead" data-i18n="qLead">{pair(KO, "qLead", q["lead"])}</p>{panc_card(v, KO)}
          <div class="contact-list">
            <a href="mailto:{MAIL}"><b data-i18n="cL2">{pair(KO, "cL2", COMMON["cL2"])}</b><span>{MAIL}</span></a>
            <span><b data-i18n="cL3">{pair(KO, "cL3", COMMON["cL3"])}</b><span data-i18n="cL3v">{pair(KO, "cL3v", COMMON["cL3v"])}</span></span>
          </div>
        </div>

        <div class="form-card">
          <form id="rfqForm" novalidate>
            <div class="form-row">
              <div class="field field--full">
                <div class="locked"><span data-i18n="vertName">{name_en}</span><small data-i18n="vertLock">{pair(KO, "vertLock", COMMON["vertLock"])}</small></div>
              </div>
            </div>

            <div class="form-row">
              <div class="field field--full">
                <label data-i18n="lblRole">{pair(KO, "lblRole", COMMON["lblRole"])}</label>
                <div class="role" role="radiogroup" aria-label="Role">
                  <label><input type="radio" name="role" value="Global buyer" checked><span data-i18n="roleBuyer">{pair(KO, "roleBuyer", COMMON["roleBuyer"])}</span></label>
                  <label><input type="radio" name="role" value="Manufacturer / supplier"><span data-i18n="roleMaker">{pair(KO, "roleMaker", COMMON["roleMaker"])}</span></label>
                </div>
              </div>
            </div>

            <div class="form-row">
              <div class="field">
                <label for="f_company" data-i18n="lblCompany">{pair(KO, "lblCompany", COMMON["lblCompany"])}</label>
                <input data-aidodo-prefill="company" id="f_company" name="company" type="text" autocomplete="organization" data-i18n-ph="phCompany" placeholder="{esc(COMMON["phCompany"][0])}">
              </div>
              <div class="field">
                <label for="f_name" data-i18n="lblName">{pair(KO, "lblName", COMMON["lblName"])}</label>
                <input data-aidodo-prefill="name" id="f_name" name="name" type="text" autocomplete="name" data-i18n-ph="phName" placeholder="{esc(COMMON["phName"][0])}">
              </div>
            </div>

            <div class="form-row">
              <div class="field">
                <label for="f_email" data-i18n="lblEmail">{pair(KO, "lblEmail", COMMON["lblEmail"])}</label>
                <input data-aidodo-prefill="email" id="f_email" name="email" type="email" autocomplete="email" inputmode="email" data-i18n-ph="phEmail" placeholder="{esc(COMMON["phEmail"][0])}">
              </div>
              <div class="field">
                <label for="f_market" data-i18n="lblMarket">{pair(KO, "lblMarket", COMMON["lblMarket"])}</label>
                <input id="f_market" name="market" type="text" autocomplete="country-name" data-i18n-ph="phMarket" placeholder="{esc(COMMON["phMarket"][0])}">
              </div>
            </div>

            <div class="form-row">
              <div class="field">
                <label for="f_category" data-i18n="lblCategory">{pair(KO, "lblCategory", COMMON["lblCategory"])}</label>
                <select id="f_category" name="category">"""]
    for i, (val, en, ko) in enumerate(q["cats"]):
        KO[f"opt{i}"] = ko
        sel = " selected" if i == 0 else ""
        out.append(f'\n                  <option value="{esc(val)}" data-i18n="opt{i}"{sel}>{esc(en)}</option>')
    out.append(f"""
                </select>
              </div>
              <div class="field">
                <label for="f_qty" data-i18n="lblQty">{pair(KO, "lblQty", COMMON["lblQty"])}</label>
                <input id="f_qty" name="quantity" type="text" inputmode="numeric" data-i18n-ph="phQty" placeholder="{esc(q.get("phQty", COMMON["phQty"])[0])}">
              </div>
            </div>

            <div class="form-row">
              <div class="field field--full">
                <label for="f_message" data-i18n="lblMsg">{pair(KO, "lblMsg", COMMON["lblMsg"])}</label>
                <textarea id="f_message" name="message" data-i18n-ph="phMsg" placeholder="{esc(COMMON["phMsg"][0])}"></textarea>
              </div>
            </div>

            <div class="form-foot">
              <button class="btn btn-primary" type="submit" data-i18n="submit">{pair(KO, "submit", COMMON["submit"])}</button>
              <span class="privacy" style="margin:0" data-i18n="privacyInline">{pair(KO, "privacyInline", COMMON["privacyInline"])}</span>
            </div>
            <p class="err" id="formErr" role="alert"></p>
            <p class="privacy" data-i18n="privacy">{pair(KO, "privacy", COMMON["privacy"])}</p>

            <div class="result" id="result" hidden aria-live="polite">
              <h3 data-i18n="resH">{pair(KO, "resH", COMMON["resH"])}</h3>
              <p data-i18n="resP">{pair(KO, "resP", COMMON["resP"])}</p>
              <pre id="summary"></pre>
              <div class="result-actions">
                <button class="btn btn-outline btn-sm" type="button" id="copyBtn" data-i18n="resCopy">{pair(KO, "resCopy", COMMON["resCopy"])}</button>
                <a class="btn btn-primary btn-sm" id="mailBtn" href="mailto:{MAIL}" data-i18n="resMail">{pair(KO, "resMail", COMMON["resMail"])}</a>
                <a class="btn btn-outline btn-sm" href="{card}" target="_blank" rel="noopener" data-i18n="resCard">{pair(KO, "resCard", COMMON["resCard"])}</a>
              </div>
            </div>
          </form>
        </div>
      </div>
    </div>
  </section>
""")
    KO["vertName"] = name_ko
    KO["phCompany"] = COMMON["phCompany"][1]
    KO["phName"] = COMMON["phName"][1]
    KO["phEmail"] = COMMON["phEmail"][1]
    KO["phMarket"] = COMMON["phMarket"][1]
    KO["phQty"] = q.get("phQty", COMMON["phQty"])[1]
    KO["phMsg"] = COMMON["phMsg"][1]
    return "".join(out)


def related(v, KO):
    others = [o for o in VERTICALS if o["slug"] != v["slug"]][:3]
    out = [f"""
  <section class="section section--soft" id="related">
    <div class="container">
      <div class="ind-head">
        <div>
          <p class="eyebrow" data-i18n="relEyebrow">{pair(KO, "relEyebrow", COMMON["relEyebrow"])}</p>
          <h2 data-i18n="relH2">{pair(KO, "relH2", COMMON["relH2"])}</h2>
          <p data-i18n="relLead">{pair(KO, "relLead", COMMON["relLead"])}</p>
        </div>
        <a class="ind-head-link" href="../#verticals" data-i18n="relAll">{pair(KO, "relAll", COMMON["relAll"])}</a>
      </div>
      <div class="related">"""]
    for i, o in enumerate(others, start=1):
        sh_en, sh_ko = SHORT[o["slug"]]
        KO[f"rel{i}n"] = esc(o["name_ko"])
        KO[f"rel{i}num"] = "업종 " + o["num"]
        KO["relGo"] = "열기 ↗"
        KO[f"rel{i}s"] = o["status"][1]
        KO[f"rel{i}p"] = esc(sh_ko)
        out.append(f"""
        <a class="ind-card" href="../{o["slug"]}/">
          <span class="ind-num" data-i18n="rel{i}num">Vertical {o["num"]}</span>
          <h3 data-i18n="rel{i}n">{esc(o["name_en"])}</h3>
          <p data-i18n="rel{i}p">{esc(sh_en)}</p>
          <div class="ind-foot"><span class="ind-go" data-i18n="relGo">Open ↗</span><span class="status {o["status_cls"]}" data-i18n="rel{i}s">{esc(o["status"][0])}</span></div>
        </a>""")
    out.append("""
      </div>
    </div>
  </section>
</main>
""")
    return "".join(out)



ECO_HEAD = ("Related Sites · AIDODO Ecosystem", "관련 사이트 · AIDODO 생태계")
ECO_LEAD = ("Five sites run by the same team and the same engine.",
            "같은 사람과 같은 엔진이 운영하는 다섯 개의 사이트입니다.")
ECO_BADGE = ("Current site", "현재 사이트")
ECO_SITES = [
    ("aidodo", "ecoLino", "https://aidodo.kr/", "aidodo.kr",
     ("AIDODO · Lino", "AIDODO · 작가 리노"),
     ("Unmanned AX diagnosis — one workstream, a 4-page report by email within 24 hours",
      "무인 AX 경영진단 — 업무 하나를 네 쪽 진단서로, 24시간 내 이메일")),
    ("b2b", "ecoB2b", "https://b2b.aidodo.kr/", "b2b.aidodo.kr",
     ("AIDODO B2B · Global Trade", "AIDODO B2B · 글로벌 트레이드"),
     ("Cross-border B2B sourcing desk across seven verticals",
      "7대 업종 크로스보더 B2B 소싱·무역 중개 데스크")),
    ("cloud", "ecoCloud", "https://cloud.aidodo.kr/", "cloud.aidodo.kr",
     ("AX Cloud", "AX Cloud"),
     ("The same engine inside your company — enterprise AI SaaS work infrastructure",
      "같은 엔진을 우리 회사에 — 기업용 AI SaaS 업무 인프라")),
    ("bpo", "ecoBpo", "https://bpo.aidodo.kr/", "bpo.aidodo.kr",
     ("AIDODO AI Outsourcing", "AIDODO AI 아웃소싱"),
     ("Call centre, CS, trade documents and settlement — AI BPO",
      "콜센터·CS·수출입 서류·정산을 통째로 — AI BPO 위탁")),
    ("pay", "ecoPay", "https://pay.aidodo.kr/", "pay.aidodo.kr",
     ("AIDODO Pay · Non-Custodial Global Settlement", "AIDODO Pay · 비수탁 글로벌 결제·정산"),
     ("Non-custodial payment orchestration — Korea and Hong Kong settlement entities",
      "비수탁 결제 오케스트레이션 — 한국·홍콩 두 정산 엔티티")),
]


def ecosystem(KO, current="b2b"):
    """네 AIDODO 사이트를 서로 잇는 「관련 사이트」 밴드 (푸터 상단 공통 영역)."""
    out = ['\n<nav class="eco" aria-labelledby="ecoSitesTitle">\n',
           '  <div class="eco-head">\n',
           '    <p class="eco-kicker" id="ecoSitesTitle" data-i18n="ecoHead">'
           + pair(KO, "ecoHead", ECO_HEAD) + '</p>\n',
           '    <p class="eco-lead" data-i18n="ecoLead">' + pair(KO, "ecoLead", ECO_LEAD) + '</p>\n',
           '  </div>\n  <ul class="eco-grid">\n']
    for slug, key, href, domain, name, role in ECO_SITES:
        n = pair(KO, key + "Name", name)
        r = pair(KO, key + "Role", role)
        if slug == current:
            out.append(f'    <li><a class="eco-card is-current" href="{href}" aria-current="page">'
                       f'<span class="eco-name"><span data-i18n="{key}Name">{n}</span>'
                       f'<span class="eco-tag" data-i18n="ecoBadge">{pair(KO, "ecoBadge", ECO_BADGE)}</span></span>'
                       f'<span class="eco-role" data-i18n="{key}Role">{r}</span>'
                       f'<span class="eco-dom">{domain}</span></a></li>\n')
        else:
            out.append(f'    <li><a class="eco-card" href="{href}">'
                       f'<span class="eco-name" data-i18n="{key}Name">{n}</span>'
                       f'<span class="eco-role" data-i18n="{key}Role">{r}</span>'
                       f'<span class="eco-dom">{domain}</span></a></li>\n')
    out.append('  </ul>\n</nav>\n')
    return "".join(out)


FOOT_V = [("fv1", "화장품 · K-뷰티"), ("fv2", "반도체 · 부품"),
          ("fv3", "원료 · 소재"), ("fv4", "건강기능식품 · 헬스케어"),
          ("fv5", "수출입 물류 · 통관"), ("fv6", "제조 · 임가공"),
          ("fv7", "수출 인증 · 시험 · 규제")]


def footer(KO, guide_page=False, card=None, eco="", special=None, special_label=("panc.krsys.net ↗", "panc.krsys.net ↗")):
    card = card or CARD
    special = special or card
    guide_href = "./" if guide_page else "../guide/"
    for k, v in FOOT_V:
        KO[k] = v
    return f"""
<footer class="site-footer">
  <div class="container">
{eco}    <div class="foot-top">
      <div class="foot-brand">
        <a class="brand" href="../" style="text-decoration:none">
          <svg class="brand-mark" viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="13" fill="#1E2C47"/><path d="M18 45 32 18l14 27" stroke="#fff" stroke-width="4.2" fill="none"/><rect x="42" y="43" width="8" height="8" fill="#B08344"/></svg>
          <span class="brand-txt">
            <span class="brand-name">AIDODO</span>
            <span class="brand-sub" data-i18n="brandSub">{pair(KO, "brandSub", COMMON["brandSub"])}</span>
          </span>
        </a>
        <p data-i18n="footIntro">{pair(KO, "footIntro", COMMON["footIntro"])}</p>
      </div>
      <div class="foot-col">
        <h4 data-i18n="footVert">{pair(KO, "footVert", COMMON["footVert"])}</h4>
        <ul>
          <li><a href="../cosmetics/" data-i18n="fv1">K-Beauty &amp; Cosmetics</a></li>
          <li><a href="../semiconductor/" data-i18n="fv2">Semiconductor &amp; Parts</a></li>
          <li><a href="../ingredients/" data-i18n="fv3">Raw Materials &amp; Ingredients</a></li>
          <li><a href="../healthcare/" data-i18n="fv4">Health Supplements &amp; Healthcare</a></li>
          <li><a href="../logistics/" data-i18n="fv5">Export Logistics &amp; Customs</a></li>
          <li><a href="../manufacturing/" data-i18n="fv6">Custom Manufacturing &amp; Machining</a></li>
          <li><a href="../compliance/" data-i18n="fv7">Export Compliance &amp; Certification</a></li>
        </ul>
      </div>
      <div class="foot-col">
        <h4 data-i18n="footContact">{pair(KO, "footContact", COMMON["footContact"])}</h4>
        <ul>
          <li><a href="{guide_href}" data-i18n="footGuide">{pair(KO, "footGuide", COMMON["footGuide"])}</a></li>
          <li><a href="../status/" data-i18n="footDocs">{pair(KO, "footDocs", COMMON["footDocs"])}</a></li>
          <li><a href="mailto:{MAIL}">{MAIL}</a></li>
          <li><a href="{card}" target="_blank" rel="noopener" data-i18n="footCard">{pair(KO, "footCard", COMMON["footCard"])}</a></li>
          <li><a href="https://krsys.net" target="_blank" rel="noopener">krsys.net ↗</a></li>
        </ul>
      </div>
    </div>

    <div class="foot-cloud">
      <p data-i18n="footCloudLead">{pair(KO, "footCloudLead", COMMON["footCloudLead"])}</p>
      <a class="fc-cta" href="https://cloud.aidodo.kr/" target="_blank" rel="noopener" data-i18n="footCloudCta">{pair(KO, "footCloudCta", COMMON["footCloudCta"])}</a>
    </div>

    <p class="foot-legal" data-i18n="footLegal">{pair(KO, "footLegal", COMMON["footLegal"])}</p>

    <div class="foot-bottom">
      <span>© <span id="yr">2026</span> AIDODO Global Trade · KRSYS Inc.</span>
      <span data-i18n="footLoc">{pair(KO, "footLoc", COMMON["footLoc"])}</span>
      <a href="{special}" target="_blank" rel="noopener" data-i18n="footSpecial">{pair(KO, "footSpecial", special_label)}</a>
    </div>

    <!-- 사업자 정보 · 이용약관 · 개인정보처리방침 (AIDODO 공통) -->
    <div class="biz" id="biz-info" aria-label="Business information">
      <p class="biz-name" data-i18n="bizName">{pair(KO, "bizName", COMMON["bizName"])}</p>
      <p class="biz-line" data-i18n="bizReg">{pair(KO, "bizReg", COMMON["bizReg"])}</p>
      <p class="biz-line" data-i18n="bizAddr">{pair(KO, "bizAddr", COMMON["bizAddr"])}</p>
      <p class="biz-line"><span data-i18n="bizContact">{pair(KO, "bizContact", COMMON["bizContact"])}</span> · <a href="https://www.krsys.net" target="_blank" rel="noopener">www.krsys.net</a></p>
      <p class="biz-links"><a href="/terms.html" data-i18n="bizTerms">{pair(KO, "bizTerms", COMMON["bizTerms"])}</a><span class="sep" aria-hidden="true">·</span><a href="/privacy.html" data-i18n="bizPrivacy">{pair(KO, "bizPrivacy", COMMON["bizPrivacy"])}</a><span class="sep" aria-hidden="true">·</span><a href="#biz-info" data-i18n="bizInfo">{pair(KO, "bizInfo", COMMON["bizInfo"])}</a></p>
    </div>
  </div>
</footer>
"""


def js_block(v, KO):
    import json
    ko_json = json.dumps(KO, ensure_ascii=False, indent=2)
    meta = json.dumps({"industry": {"en": v["name_en"], "ko": v["name_ko"]}, "mail": MAIL},
                      ensure_ascii=False)
    return f"""
<script>
window.B2B_KO = {ko_json};
window.B2B_META = {meta};
</script>
<script src="../assets/b2b.js?v=20261217lang"></script>
</body>
</html>
"""


def build_page(v):
    KO = {}
    parts = [head(v, KO), header(KO), hero(v, KO), verify(v, KO), docs(v, KO), rates(v, KO), flow(v, KO),
             scope(v, KO), fee(v, KO), partner(v, KO), inquiry(v, KO), related(v, KO),
             footer(KO, card=card_of(v), eco=ecosystem(KO, "b2b"),
                    special=special_card_of(v),
                    special_label=("Working lead PANC card ↗", "담당자 판크 명함 ↗")),
             js_block(v, KO)]
    return "".join(parts)


def build_stub(v):
    slug, ko_slug = v["slug"], v["ko_slug"]
    title = esc(v["title"][1])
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
<link rel="stylesheet" href="../assets/b2b.css?v=20261217fee">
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
    <p class="eyebrow">{esc(v["eyebrow"][1])}</p>
    <h1 style="font-size:26px">{esc(v["name_ko"])}</h1>
    <p>한국어 페이지로 이동합니다. 잠시 후 자동으로 열리지 않으면 아래 링크를 눌러 주십시오.</p>
    <a class="btn btn-light" href="../{slug}/">열기 ↗</a>
  </div>
</body>
</html>
"""


def build_sitemap():
    urls = [f"{SITE}/"] + [f"{SITE}/{v['slug']}/" for v in VERTICALS] + [f"{SITE}/guide/", f"{SITE}/status/"]
    items = []
    for u in urls:
        pri = "1.0" if u == f"{SITE}/" else "0.9"
        if u.endswith("/status/"):
            pri = "0.7"
        items.append(f"""  <url>
    <loc>{u}</loc>
    <lastmod>2026-12-11</lastmod>
    <changefreq>weekly</changefreq>
    <priority>{pri}</priority>
  </url>""")
    for doc in ("terms.html", "privacy.html"):
        items.append(f"""  <url>
    <loc>{SITE}/{doc}</loc>
    <lastmod>2026-12-12</lastmod>
    <changefreq>yearly</changefreq>
    <priority>0.3</priority>
  </url>""")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "\n".join(items) + "\n</urlset>\n")


def main():
    for v in VERTICALS:
        d = ROOT / v["slug"]
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(build_page(v), encoding="utf-8")
        s = ROOT / v["ko_slug"]
        s.mkdir(exist_ok=True)
        (s / "index.html").write_text(build_stub(v), encoding="utf-8")
        print("built", v["slug"], "<-", v["ko_slug"])
    (ROOT / "sitemap.xml").write_text(build_sitemap(), encoding="utf-8")
    print("sitemap.xml written")


if __name__ == "__main__":
    main()
