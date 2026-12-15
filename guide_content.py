# -*- coding: utf-8 -*-
"""Content for the AIDODO Global Trade visitor guide (/guide/).
Same convention as vertical_content.py: every string is (english, korean)."""

GUIDE = {
    "slug": "guide",
    "ko_slug": "이용가이드",
    "title": ("Visitor Guide — how a sourcing inquiry moves · AIDODO Global Trade",
              "이용안내 — 소싱 문의가 움직이는 순서 · AIDODO Global Trade"),
    "desc": ("How an AIDODO Global Trade sourcing inquiry moves: the four steps for buyers and for suppliers — Korean "
             "manufacturers first, a supplier in another country on the same terms — the 30-minute first check, the "
             "document set checked before a price, the NCNDA, and what to prepare before you write.",
             "AIDODO Global Trade 소싱 문의가 움직이는 순서: 바이어와 공급사 각각 네 단계(한국 제조사 우선, 다른 나라 공급사도 "
             "같은 기준), 30분 내 1차 확인, 가격 이전에 확인하는 서류 세트, NCNDA, 문의 전에 준비할 것."),
    "eyebrow": ("Visitor guide · buyers and suppliers", "이용안내 · 바이어와 공급사"),
    "h1": ("Four steps from your first message to a signed NCNDA.",
           "첫 문의에서 NCNDA 체결까지, 네 단계."),
    "sub": ("This page explains what happens after you press send: who reads the inquiry, what is checked before a price "
            "is mentioned, which documents decide the shipment, and what this desk does not do. The process is the same "
            "for a buyer and for a supplier — Korean today, though a supplier in another country hands over the same file — only "
            "the things each side has to hand over are different.",
            "문의를 보내신 뒤에 무슨 일이 일어나는지 이 페이지에 적었습니다. 누가 읽는지, 가격을 말하기 전에 무엇을 확인하는지, "
            "어떤 서류가 선적을 가르는지, 그리고 이 데스크가 하지 않는 일이 무엇인지. 바이어와 공급사 모두 절차는 같고 — "
            "지금은 한국 기업이 먼저이며, 다른 나라 공급사도 같은 서류를 냅니다 — 각자 넘겨야 하는 자료만 다릅니다."),
    "cta1": ("Send an inquiry", "문의하기"),
    "cta2": ("Checklist before you write", "문의 전 준비물 보기"),
    "note": ("Last updated 11 Dec 2026 · Applies to all seven verticals and to both languages.",
             "2026년 12월 11일 기준 · 일곱 업종 전용관과 한·영 양쪽에 똑같이 적용됩니다."),
    "board": [
        ("First check", "1차 확인", "30 min", "30분",
         "Korean business hours (KST)", "한국 업무시간(KST) 기준"),
        ("Quote basis", "견적 근거", "Dated snapshot", "확정 단가표",
         "Provisional PI · 14 days", "가견적 PI · 14일 유효"),
        ("Confidentiality", "비밀유지", "NCNDA", "NCNDA",
         "1 page · 24 months", "1장 · 24개월"),
        ("Model", "운영 방식", "No inventory", "재고 없음",
         "Independent desk · FOB", "독립 데스크 · FOB"),
    ],
    "model": {
        "eyebrow": ("What this desk is", "이 데스크가 무엇인지"),
        "h2": ("Three things worth knowing before the first message.",
               "첫 문의 전에 알아 두면 좋은 세 가지."),
        "lead": ("None of this is small print. Each point decides what a quote means, who is responsible for what, and "
                 "how a claim can be checked afterwards.",
                 "어느 것 하나 각주가 아닙니다. 견적이 무엇을 뜻하는지, 책임이 누구에게 있는지, 나중에 무엇으로 확인할 수 "
                 "있는지를 가르는 조건입니다."),
        "cards": [
            ("01 · Operator", "01 · 운영 주체",
             "An independent sourcing desk, not a trading house.",
             "무역상사가 아닌 독립 소싱 데스크.",
             "The desk is run by the B2B Global Sourcing &amp; Trade division of KRSYS Inc. (AIDODO), headed by Jinseo Yoo. It is not a manufacturer, a brand "
             "owner, an importer of record or a registration agent, and it issues no certificate of any kind. Product "
             "safety, formula and GMP compliance stay with the manufacturer; registration, import licensing, local "
             "labelling and customs clearance stay with the importer of record.",
             "이 데스크는 케이알시스(KRSYS Inc.)의 B2B 글로벌 소싱·무역 본부가 운영하며, 유진서 본부장이 맡고 있습니다. 제조사, 브랜드 오너, 수입자(Importer of Record), "
             "등록 대행사가 아니며 어떤 인증서도 발급하지 않습니다. 제품 안전성·배합·GMP 준수는 제조사 책임이고, 등록·수입 "
             "허가·현지 라벨·통관은 수입자 책임입니다.",
             [("Not a manufacturer", "제조사 아님"), ("No certificate", "인증서 발급 안 함"),
              ("Not the importer of record", "수입자 아님")]),
            ("02 · Price", "02 · 가격",
             "A price appears only from a dated manufacturer snapshot.",
             "가격은 기준일이 있는 제조사 단가표에서만 나옵니다.",
             "Nothing is bought into stock ahead of an order, so there is no list price to publish. A quote is issued "
             "from a price snapshot the manufacturer has dated, as a provisional proforma invoice valid 14 days, with "
             "freight and insurance on the buyer's account under FOB. Quantities and lead times are a target until the "
             "manufacturer confirms them in writing.",
             "주문 전에 재고를 사두지 않으므로 실어 둘 가격표가 없습니다. 견적은 제조사가 기준일을 적은 단가표로, 유효기간 "
             "14일의 가견적 프로포마 인보이스로 발급하며, 운임·보험은 FOB 기준 바이어 부담입니다. 수량과 납기는 제조사가 "
             "서면으로 확인하기 전까지 목표치입니다.",
             [("Dated snapshot", "기준일 단가표"), ("Provisional PI · 14 days", "가견적 PI 14일"),
              ("FOB, freight on buyer", "FOB · 운임 바이어 부담")]),
            ("03 · Record", "03 · 기록",
             "Every inquiry, quote and reply is logged.",
             "문의·견적·회신은 모두 기록됩니다.",
             "Under the PPR + TRACE model — a person, a permission, a record — each inquiry is logged with counterparty, "
             "market, SKU, quantity and timestamp. The 30-minute first check is measured against that log rather than "
             "asserted in a brochure, and the log is what a dispute is read from later.",
             "PPR + TRACE 모델 — 사람, 권한, 기록 — 에 따라 문의마다 상대, 시장, SKU, 수량, 시각을 기록합니다. 30분 내 "
             "1차 확인은 소개 문구가 아니라 그 기록으로 확인되며, 나중에 문제가 생겼을 때 읽는 것도 그 기록입니다.",
             [("PPR", "PPR"), ("TRACE log", "TRACE 기록"), ("30-minute commitment", "30분 확인")]),
        ],
    },
    "buyer": {
        "eyebrow": ("Step by step · buyer or importer", "단계별 · 바이어·수입사"),
        "h2": ("What happens to your inquiry, in order.",
               "보내신 문의가 어떤 순서로 처리되는지."),
        "lead": ("The four steps are fixed. What changes with the product is the document set checked in step three.",
                 "네 단계는 고정입니다. 제품에 따라 달라지는 것은 3단계에서 확인하는 서류 세트뿐입니다."),
        "steps": [
            ("Inquiry received", "문의 접수",
             "Use the form at the bottom of any vertical page, or write to the desk. A reference product, a photo or a "
             "formula is enough to start; the vertical is attached to the inquiry automatically so it reaches the right "
             "document set.",
             "업종 페이지 하단의 폼을 쓰시거나 데스크로 메일을 보내 주십시오. 참고 제품, 사진, 처방 하나면 시작할 수 "
             "있습니다. 업종은 문의에 자동으로 붙어 알맞은 서류 세트로 들어갑니다."),
            ("First check · 30 minutes", "1차 확인 · 30분",
             "Within 30 minutes of a Korean business hour, the desk confirms receipt and says whether screening can start "
             "or what is still missing — SKU, quantity band, destination, a document you must have. An inquiry that "
             "arrives outside KST hours is confirmed the next business morning.",
             "한국 업무시간 기준 30분 안에 접수를 확인하고, 스크리닝을 시작할 수 있는지 또는 무엇이 빠졌는지(SKU, 수량 구간, "
             "목적지, 반드시 있어야 하는 서류)를 알려 드립니다. KST 업무시간 밖에 온 문의는 다음 영업일 아침에 확인합니다."),
            ("Manufacturer price and documents", "제조사 실단가·서류 검증",
             "The manufacturer's dated price snapshot and its document set are checked against the destination "
             "requirement before a number is quoted. The reply lists what is already confirmed in writing and what is "
             "still being collected, and a provisional PI follows from the dated snapshot, valid 14 days.",
             "숫자를 말하기 전에 제조사의 기준일 단가표와 서류 세트를 수입국 요건과 대조합니다. 회신에는 이미 서면으로 확인된 "
             "것과 아직 받고 있는 것을 나눠 적고, 기준일 단가표로 유효기간 14일의 가견적 PI를 발급합니다."),
            ("NCNDA, then the order", "NCNDA, 그다음 주문",
             "A one-page NCNDA is signed before a manufacturer is named, and runs 24 months after the introduction. Then "
             "a sample round, and the order is confirmed on a PI. Freight and insurance stay on the buyer's account "
             "under FOB.",
             "제조사 실명을 알려 드리기 전에 1장짜리 NCNDA를 체결하고, 소개 후 24개월간 적용합니다. 그다음 샘플 라운드를 "
             "거쳐 PI로 주문을 확정합니다. FOB 기준 운임·보험은 바이어 부담입니다."),
        ],
        "cap": ("No step is skipped for speed: the price in step three does not move until step two has an answer, and "
                "no manufacturer name is exchanged before the NCNDA in step four.",
                "빠르게 하려고 건너뛰는 단계는 없습니다. 2단계의 답이 나오기 전에는 3단계 가격이 움직이지 않고, 4단계 "
                "NCNDA 전에는 제조사 실명이 오가지 않습니다."),
    },
    "maker": {
        "eyebrow": ("Step by step · supplier or manufacturer", "단계별 · 공급사·제조사"),
        "h2": ("What the desk asks a supplier to hand over.",
               "공급사에 데스크가 요구하는 것."),
        "lead": ("A manufacturer is introduced only inside a live inquiry, under NCNDA. No supplier list, no name, and "
                 "no factory price is published on the site. The suppliers in the network today are Korean; a "
                 "manufacturer elsewhere submits the same six items and is checked the same way.",
                 "제조사는 진행 중인 문의 안에서만, NCNDA 아래에서 소개합니다. 사이트에는 공급사 목록도, 실명도, 공장 단가도 "
                 "싣지 않습니다. 지금 파트너망의 공급사는 한국 기업이며, 다른 나라 제조사도 같은 여섯 항목을 내고 같은 방식으로 "
                 "점검받습니다."),
        "steps": [
            ("Capability submitted", "제품·공정 등록",
             "Company and site, the actual process (filling, machining, assembly, cleaning), current certificates with "
             "scope and validity, monthly capacity, MOQ band and lead time, and the document set you already issue.",
             "회사와 사업장, 실제 공정(충전·가공·조립·세정), 인증서의 범위와 유효기간, 월 생산 능력, MOQ 구간과 납기, "
             "이미 발급하고 있는 서류 세트를 받습니다."),
            ("First check · 30 minutes", "1차 확인 · 30분",
             "Receipt is confirmed within 30 minutes of a Korean business hour, with a first read of which vertical the "
             "product belongs to and which document is missing before the file can be shown to a buyer.",
             "한국 업무시간 기준 30분 안에 접수를 확인하고, 제품이 어느 업종에 속하는지, 바이어에게 보여 드리기 전에 어떤 "
             "서류가 빠졌는지 1차로 짚어 드립니다."),
            ("Document and process check", "서류·공정 점검",
             "Batch CoA against the specification, certificate scope and validity, the process the site actually runs "
             "against the catalogue, capacity and MOQ band, and whether the destination requirement can be met at all.",
             "배치 CoA와 규격의 일치, 인증서 범위와 유효기간, 카탈로그와 실제 공정의 일치, 생산 능력과 MOQ 구간, 수입국 "
             "요건을 실제로 맞출 수 있는지 확인합니다."),
            ("NCNDA, introduction, quote", "NCNDA·소개·견적",
             "The NCNDA is signed before the buyer is named and runs 24 months. The introduction happens per live "
             "inquiry, and the quote is issued from your dated price snapshot; the desk is paid on FOB value under the "
             "written terms.",
             "바이어 실명을 알려 드리기 전에 NCNDA를 체결하고 24개월간 적용합니다. 소개는 진행 중인 문의별로 이루어지고, "
             "견적은 제조사가 기준일을 적은 단가표로 발급합니다. 데스크 수수료는 서면 조건에 따라 FOB 가액 기준으로 "
             "정산합니다."),
        ],
        "cap": ("The desk does not take margin on the goods and does not buy the goods. It is paid for the introduction, "
                "the verification and the record — which is why the documents have to be real before a buyer sees them.",
                "데스크는 제품에 마진을 붙이지 않고 제품을 사들이지도 않습니다. 소개와 검증, 기록에 대한 보수를 받는 구조이므로, "
                "바이어에게 보여 드리기 전에 서류가 실제와 맞아야 합니다."),
    },
    "checklist": {
        "eyebrow": ("Before you write", "문의 전에"),
        "h2": ("The inquiry that gets answered fastest is the one with the facts in it.",
               "가장 빨리 답이 오는 문의는 사실이 다 들어 있는 문의입니다."),
        "lead": ("Neither side has to prepare all of this. Anything missing is asked for in the first check — but the "
                 "more of it arrives in the first message, the sooner step three begins.",
                 "전부 준비하실 필요는 없습니다. 빠진 것은 1차 확인에서 요청드리지만, 첫 메시지에 많이 담겨 있을수록 3단계가 "
                 "빨리 시작됩니다."),
        "buyer": {
            "h": ("If you are a buyer / importer", "바이어·수입사라면"),
            "p": ("Seven items. A photo or a reference product covers the first one.", "일곱 가지입니다. 첫 항목은 사진이나 "
                  "참고 제품 하나로 충분합니다."),
            "items": [
                ("The product, or a reference for it", "제품 또는 참고 제품",
                 "Name, photo or link; the formula or INCI if you already hold it.", "제품명, 사진이나 링크. 처방·전성분이 "
                 "있다면 함께."),
                ("Quantity band, per SKU and per order", "수량 구간 (SKU별·주문별)",
                 "A trial quantity and the first-order quantity, not a single guess.", "테스트 수량과 첫 주문 수량을 "
                 "나눠서. 하나로 뭉뚱그리지 않아도 됩니다."),
                ("Destination country and port", "목적지 국가와 도착항",
                 "Country, port, and the registration route if you know it.", "국가, 항구, 알고 계신다면 등록 경로."),
                ("Documents you must have", "반드시 있어야 하는 서류",
                 "INCI, CoA, SDS, CFS, GMP, drawing, RoHS/REACH — whatever your regulator or customer asks for.",
                 "INCI, CoA, SDS, CFS, GMP, 도면, RoHS·REACH — 규제기관이나 고객사가 요구하는 것."),
                ("Certification and labelling rules", "인증·표시 요건",
                 "Who registers in your market, and in which language the label is read.", "수입국에서 누가 등록 명의를 "
                 "갖는지, 라벨을 어느 언어로 읽는지."),
                ("The date you actually need it", "실제로 필요한 시점",
                 "A sample date and a shipment window, not a wish.", "샘플이 필요한 날짜와 선적 희망 시점."),
                ("Whether a sample comes first", "샘플이 먼저인지",
                 "A sample round before the order, or approval on documents.", "주문 전 샘플 라운드가 필요한지, 서류 "
                 "승인으로 충분한지."),
            ],
        },
        "maker": {
            "h": ("If you are a manufacturer or supplier", "제조사·공급사라면"),
            "p": ("Six items. The certificate scope and the date on the price list matter most.",
                  "여섯 가지입니다. 인증서의 범위와 단가표의 기준일이 가장 중요합니다."),
            "items": [
                ("Legal entity and the site", "법인과 사업장",
                 "Manufacturer or brand owner, and the address that actually ships.", "제조사인지 브랜드 오너인지, 실제로 "
                 "출하하는 사업장 주소."),
                ("Certificates, with scope and validity", "인증서 (범위·유효기간 포함)",
                 "ISO 22716/CGMP, ISO 9001, ISO 14644, HACCP — the scope, not just the logo.", "ISO 22716/CGMP, "
                 "ISO 9001, ISO 14644, HACCP — 로고가 아니라 인증 범위."),
                ("The document set you issue today", "지금 발급하는 서류 세트",
                 "Full INCI, batch CoA, SDS, CFS; or a controlled drawing and material certificate 3.1.",
                 "전성분, 배치 CoA, SDS, CFS. 또는 리비전 관리 도면과 재질 증명서 3.1."),
                ("Capacity, MOQ band, lead time", "생산 능력·MOQ 구간·납기",
                 "Monthly capacity and the honest lead time for a first order.", "월 생산 능력과 첫 주문 기준의 실제 납기."),
                ("Export experience", "수출 이력",
                 "Which markets you have shipped to, and with which documents.", "어느 시장에 어떤 서류로 수출해 "
                 "보셨는지."),
                ("A dated price snapshot", "기준일이 있는 단가표",
                 "Issue date and Incoterms basis, so the quote can be issued from it.", "발급일과 인코텀즈 기준. "
                 "그것으로 견적을 발급합니다."),
            ],
        },
        "table": {
            "h": ("The document that usually decides the first reply, by vertical",
                  "업종별로 첫 회신을 가르는 서류"),
            "p": ("Full sets are on each vertical page. These are the ones that most often hold up a quote.",
                  "전체 세트는 업종 페이지에 있습니다. 아래는 견적이 가장 자주 막히는 서류입니다."),
            "cols": [("Vertical", "업종"), ("Checked first", "먼저 보는 서류"), ("What the desk looks for", "데스크가 보는 것")],
            "rows": [
                ("K-Beauty & Cosmetics", "화장품 · K-뷰티",
                 "Full INCI · batch CoA · SDS · CFS · ISO 22716",
                 "전성분·배치 CoA·SDS·CFS·ISO 22716",
                 "Restricted-ingredient check per destination, batch number against the invoice lot, site address and "
                 "scope on the GMP certificate, label language and Responsible Person.",
                 "수입국별 사용제한 원료, 인보이스 로트와 배치 번호의 일치, GMP 인증서의 사이트 주소·범위, 라벨 언어와 "
                 "책임자(RP)."),
                ("Semiconductor & Parts", "반도체 · 부품",
                 "Revision-controlled drawing · material certificate 3.1 · FAI",
                 "리비전 관리 도면·재질 증명서 3.1·FAI",
                 "The revision being quoted, the mill certificate behind the material, the dimensional report, cleanroom "
                 "and cleaning records, RoHS/REACH per part.",
                 "견적 대상 도면 리비전, 재질의 밀 시트, 치수 성적서, 청정도·세정 기록, 부품별 RoHS·REACH."),
                ("Raw Materials & Ingredients", "원료 · 소재",
                 "TDS · batch CoA · SDS (section 14) · grade statement",
                 "TDS·배치 CoA·SDS(14항)·등급 성명",
                 "The grade the price refers to, batch CoA against the specification, transport classification on the "
                 "SDS, allergen/GMO and halal/kosher statements where the market asks.",
                 "가격이 어느 등급 기준인지, 규격 대비 배치 CoA, SDS의 운송 분류, 시장이 요구할 때 알레르겐·GMO와 "
                 "할랄·코셔 성명."),
                ("Health Supplements & Healthcare", "건강기능식품 · 헬스케어",
                 "CFS · GMP · HACCP · ingredient specification",
                 "CFS·GMP·HACCP·원료 규격서",
                 "Prepared as the next vertical and not open for inquiry yet: health-functional food travels a food "
                 "route, with its own registration and claim rules.",
                 "다음 업종으로 준비 중이며 아직 문의를 받지 않습니다. 건강기능식품은 식품 경로로, 등록과 표방 규정이 "
                 "따로 있습니다."),
                ("Export Logistics & Customs", "수출입 물류 · 통관",
                 "Commercial invoice · packing list · HS code · certificate of origin · SDS",
                 "상업송장·패킹리스트·HS코드·원산지증명·SDS",
                 "Whether the file is consistent as a set before a forwarder quotes it: the same HS code on invoice, "
                 "declaration and origin certificate, CBM that matches the booking, the FTA form for the agreement "
                 "being claimed, and a dangerous-goods classification if the cargo flies.",
                 "포워더가 견적하기 전에 서류가 세트로 일관되는지. 인보이스·수출신고·원산지증명의 HS코드 일치, 부킹과 "
                 "맞는 CBM, 적용 협정에 맞는 FTA 서식, 항공 운송이면 위험물 분류."),
                ("Custom Manufacturing & Machining", "제조 · 임가공",
                 "Revision-controlled drawing · 3D model · CTQ / GD&amp;T · material certificate 3.1 · surface treatment spec",
                 "리비전 관리 도면·3D 모델·CTQ·GD&amp;T·재질 증명서 3.1·표면처리 사양",
                 "Whether the package is quotable before it is sent: the same revision on the 2D and the 3D, CTQ dimensions "
                 "with a measurement method, the material grade with its mill certificate, the quantity band, and whether "
                 "the finish is specified before or after the final cut.",
                 "보내기 전에 견적 가능한 묶음인지. 2D와 3D의 리비전 일치, 측정 방법이 붙은 CTQ 치수, 밀 시트가 있는 "
                 "재질 등급, 수량 구간, 그리고 후처리가 최종 가공 전인지 후인지."),
                ("Export Compliance & Certification", "수출 인증 · 시험 · 규제",
                 "Full formula or electrical specification · destination · existing certificate",
                 "전성분 또는 전기 사양·목적국·보유 인증서",
                 "Which route actually applies before a laboratory is asked: cosmetic or drug in the US, which registration "
                 "holder the market requires, and whether the certificate that already exists can be varied or renewed "
                 "instead of a new test being bought.",
                 "시험소에 묻기 전에 어느 경로가 실제로 적용되는지. 미국에서 화장품인지 의약품인지, 그 시장이 요구하는 "
                 "등록 명의자가 누구인지, 이미 있는 인증서를 새 시험 대신 변경·갱신할 수 있는지."),
            ],
        },
    },
    "faq": {
        "eyebrow": ("Frequently asked", "자주 묻는 질문"),
        "h2": ("The questions that come back most often.",
               "가장 자주 되돌아오는 질문."),
        "lead": ("Short answers. If yours is not here, the desk address below reaches a person, not a queue.",
                 "짧게 적었습니다. 여기에 없는 질문은 아래 데스크 주소로 보내 주십시오. 대기열이 아니라 사람이 읽습니다."),
        "items": [
            ("Do you hold stock? Is this a trading company?",
             "재고가 있습니까? 무역상사입니까?",
             "No stock, and no trading house. Nothing is bought into the desk ahead of an order, so there is no list "
             "price and no warehouse to ship from — production comes from the manufacturer's line, sample or mass "
             "order. The desk is independent: it is not a manufacturer, a brand owner, an importer of record or a "
             "registration agent, and it issues no certificate.",
             "재고는 없고 무역상사도 아닙니다. 주문 전에 데스크가 사두는 물건이 없으므로 실어 둘 가격표도, 출하할 창고도 "
             "없습니다. 샘플이든 양산이든 제조사 라인에서 나옵니다. 데스크는 독립적이며 제조사, 브랜드 오너, 수입자"
             "(Importer of Record), 등록 대행사가 아니고 어떤 인증서도 발급하지 않습니다."),
            ("How long is a quote valid?",
             "견적은 얼마나 유효합니까?",
             "A quote is issued from a dated manufacturer price snapshot as a provisional proforma invoice valid 14 "
             "days, with freight and insurance on the buyer's account under FOB. Prices, quantities and lead times stay "
             "provisional until the manufacturer confirms them in writing. When the snapshot's date has passed, the "
             "price is re-confirmed rather than extended.",
             "견적은 기준일이 있는 제조사 단가표로, 유효기간 14일의 가견적 프로포마 인보이스로 발급합니다. 운임·보험은 FOB "
             "기준 바이어 부담입니다. 가격·수량·납기는 제조사가 서면으로 확인하기 전까지 가견적입니다. 단가표 기준일이 "
             "지나면 기간을 늘리지 않고 다시 확인합니다."),
            ("What is the NCNDA, and why is it signed before names?",
             "NCNDA는 무엇이고, 왜 이름보다 먼저 체결합니까?",
             "It is a one-page non-circumvention and non-disclosure agreement, signed before a manufacturer or a buyer "
             "is introduced, and it runs 24 months after the introduction. Formulas and dossiers are shared only under "
             "NDA. Names first would let the two sides meet directly and leave the verification and the record behind — "
             "which is the only thing the desk actually sells.",
             "제조사나 바이어를 소개하기 전에 체결하는 1장짜리 비우회·비밀유지 계약이고, 소개 후 24개월간 적용됩니다. 배합표와 "
             "자료는 NDA 이후에만 공유합니다. 이름이 먼저 나가면 양쪽이 직접 만나면서 검증과 기록이 끊깁니다. 데스크가 "
             "실제로 파는 것이 그 검증과 기록입니다."),
            ("What email comes back after I send an inquiry?",
             "문의를 보내면 어떤 메일이 옵니까?",
             "The inquiry is recorded at the desk the moment you submit it, with a reference number. The desk answers "
             "from <b>bitcard1@gmail.com</b> — reply to that mail and the thread continues with your reference "
             "attached. If no mail has arrived, check the spam folder, then write to bitcard1@gmail.com and the desk "
             "will look the reference up.",
             "제출하는 순간 문의가 접수번호와 함께 데스크에 기록됩니다. 회신은 <b>bitcard1@gmail.com</b>에서 오며, "
             "그 메일에 회신하시면 문의 번호가 붙은 채로 대화가 이어집니다. 메일이 보이지 않으면 스팸함을 확인하신 "
             "뒤 bitcard1@gmail.com 으로 알려 주십시오. 접수번호로 찾아 드립니다."),
            ("How is the desk paid?",
             "수수료는 어떻게 됩니까?",
             "On FOB value, as a success fee under the written terms — the fee structure, rate, currency and payment "
             "point are stated in writing in the first reply, before any commitment. The desk does not add margin to "
             "the goods and does not buy them.",
             "FOB 가액 기준의 성과 보수 구조입니다. 수수료 구조와 요율, 통화, 지급 시점은 약속을 잡기 전에 첫 회신에서 "
             "서면으로 적어 보냅니다. 데스크는 제품에 마진을 붙이지 않고 제품을 사들이지도 않습니다."),
            ("Can you register the product, or issue the certificate?",
             "제품 등록이나 인증서 발급을 대신해 줄 수 있습니까?",
             "No. The desk is not a registration agent and issues no certificate. It checks the manufacturer's documents "
             "against your destination requirement and tells you what is missing, but registration, import licensing, "
             "local labelling and customs clearance belong to the importer of record and its appointed agent. Nothing "
             "on this site is a guarantee of registration, approval or customs clearance in any market.",
             "아니요. 데스크는 등록 대행사가 아니고 인증서를 발급하지 않습니다. 제조사 서류를 수입국 요건과 대조해 무엇이 "
             "빠졌는지 알려 드릴 뿐, 등록·수입 허가·현지 라벨·통관은 수입자와 그가 선임한 대행사 책임입니다. 이 사이트의 "
             "어떤 문장도 등록·승인·통관 보장이 아닙니다."),
            ("Can I get only a sample first?",
             "샘플만 먼저 받을 수 있습니까?",
             "Yes. A sample round normally comes before the order, and the order is confirmed on a PI afterwards. Sample "
             "cost and shipping terms are written into the provisional PI once the manufacturer confirms them; sample "
             "quantities are a target until that written confirmation.",
             "가능합니다. 보통 샘플 라운드를 거친 뒤 PI로 주문을 확정합니다. 샘플 비용과 운송 조건은 제조사가 확인한 뒤 "
             "가견적 PI에 함께 적습니다. 샘플 수량은 그 서면 확인 전까지 목표치입니다."),
            ("Do you source only from Korea?",
             "한국에서만 소싱합니까?",
             "No. Korea is the first partner network — the manufacturer line, the forwarders and the certification "
             "bodies the desk is in contact with today are Korean, and a Korea-origin file is checked fastest. A "
             "buyer anywhere can ask for a supplier in APAC, the EU, North America or the GCC: the inquiry is "
             "screened, the destination route is checked, and a partner is named only when one has been verified "
             "for that file. Every market's status is stated on the desk page — live, or open for inquiry.",
             "아니요. 한국이 첫 파트너망입니다 — 지금 데스크가 연락하고 있는 제조사 라인, 포워더, 인증기관이 한국 기업이고 "
             "한국 원산 파일이 가장 빨리 확인됩니다. 어느 나라 바이어든 APAC·EU·북미·GCC 공급사를 요청할 수 있고, 데스크는 "
             "문의를 검증하고 목적국 규제를 확인한 뒤, 그 건에 쓸 파트너가 검증된 때에만 이름을 밝힙니다. 시장별 상태는 데스크 "
             "메인에 가동인지 문의 접수인지 그대로 적혀 있습니다."),
            ("Which verticals are open right now?",
             "지금 어느 업종이 열려 있습니까?",
             "Cosmetics is the pilot line and is open. Semiconductor &amp; parts, raw materials &amp; ingredients, "
             "export logistics &amp; customs, custom manufacturing &amp; machining and export compliance &amp; "
             "certification are open for inquiry. Health "
             "supplements &amp; healthcare is prepared as the "
             "next vertical and not open yet — each page says which one it is instead of implying a supplier list.",
             "화장품이 파일럿 라인으로 열려 있습니다. 반도체·부품, 원료·소재, 수출입 물류·통관, 제조·임가공, 수출 "
             "인증·시험·규제는 문의를 받고 "
             "있습니다. "
             "건강기능식품·헬스케어는 다음 업종으로 준비 중이며 아직 열지 않았습니다. 각 페이지는 공급사 목록이 있는 것처럼 "
             "보이게 하지 않고 상태를 그대로 적습니다."),
        ],
    },
    "start": {
        "eyebrow": ("Start here", "여기서 시작"),
        "h2": ("An inquiry is the first of the four steps, not a commitment.",
               "문의는 네 단계 중 첫 단계이고, 약속이 아닙니다."),
        "p": ("Write in English or Korean. The desk answers in the language you wrote in, and the same four steps apply.",
               "영어로도 한국어로도 보내실 수 있습니다. 보내신 언어로 답하고, 같은 네 단계가 적용됩니다."),
        "list": [
            ("Form — recommended", "폼 — 권장", "The form at the bottom of any vertical page attaches the vertical and "
                                                  "the document set automatically.",
             "업종 페이지 하단의 폼은 업종과 서류 세트를 자동으로 붙여 접수합니다."),
            ("Email", "메일", "bitcard1@gmail.com — for a document, a drawing or a question that does not fit a form.",
             "bitcard1@gmail.com — 서류, 도면, 폼에 담기지 않는 질문."),
            ("Sourcing card", "소싱 명함", "The B2B sourcing card reaches the same desk, with the same reference number.",
             "B2B 소싱 명함으로 보내도 같은 데스크, 같은 접수번호로 들어옵니다."),
        ],
        "btn1": ("Send an inquiry", "문의하기"),
        "btn2": ("See the verticals", "업종별 전용관"),
    },
}
