# -*- coding: utf-8 -*-
"""Content for the AIDODO Global Trade vertical pages (EN source + KO dictionary).
Every string is a (english, korean) pair. The generator writes the English into
the HTML and registers the Korean in the page's window.B2B_KO dictionary."""

DOC_COLS = (("Document", "Issued by", "What it proves", "What the desk checks"),
            ("서류", "발급 주체", "증명하는 것", "데스크 점검 항목"))

VERTICALS = [
    # ------------------------------------------------------------------ 01
    {
        "slug": "cosmetics",
        "ko_slug": "화장품",
        "num": "01",
        "name_en": "K-Beauty & Cosmetics",
        "name_ko": "화장품 · K-뷰티",
        "status": ("Pilot — open", "파일럿 진행"),
        "status_cls": "status--live",
        "title": ("K-Beauty & Cosmetics B2B Sourcing · AIDODO Global Trade",
                  "화장품 B2B 소싱 · AIDODO Global Trade"),
        "desc": ("Cross-border cosmetics sourcing, Korea first: INCI, batch CoA, SDS, CFS and ISO 22716 screening, "
                 "destination registration (EU CPNP, US MoCRA, ASEAN, GCC ECAS/Montaji, Japan), OEM/ODM private label, "
                 "and a provisional PI before any price is discussed.",
                 "한국 우선 크로스보더 화장품 소싱. 전성분·배치 CoA·SDS·CFS·ISO 22716 점검, 수입국 등록(EU CPNP, "
                 "미국 MoCRA, 아세안, GCC ECAS·Montaji, 일본), OEM/ODM 자체 브랜드, 가격 이전의 가견적 PI."),
        "eyebrow": ("Vertical 01 · K-Beauty & Cosmetics", "업종 01 · 화장품 · K-뷰티"),
        "h1": ("One product track, one document set — and no claim that has to be defended.",
               "제품 트랙 하나, 서류 한 세트, 방어할 효능 표방 없음."),
        "sub": ("Cosmetics is the desk's pilot line: three soothing SKUs from a single Korean manufacturer, chosen because "
                "they travel the same <b>cosmetics</b> route in the EU, the US, the GCC, Japan, Canada and ASEAN. "
                "OEM/ODM private label is quoted the same way — formula, filling site, registration holder and label are "
                "settled before a price is discussed.",
                "화장품은 이 데스크의 파일럿 라인입니다. 한 제조사의 진정·수분 3종을 골랐고, EU·미국·GCC·일본·캐나다·아세안에서 "
                "모두 <b>화장품</b> 단일 트랙으로 통과하기 때문입니다. OEM/ODM 자체 브랜드도 같은 방식으로 견적합니다. "
                "처방, 충전 사이트, 등록 명의, 라벨을 먼저 확정하고 나서 가격을 말합니다."),
        "note": ("No factory price, no MOQ figure and no supplier name is published on this page. A quote is issued only "
                 "from a dated manufacturer price snapshot.",
                 "이 페이지에는 공장 단가, MOQ 수치, 공급사 실명을 싣지 않습니다. 견적은 기준일이 있는 제조사 단가표가 "
                 "확인된 뒤에만 발급합니다."),
        "cta1": ("Send a cosmetics inquiry", "화장품 소싱 문의"),
        "cta2": ("See the pilot line", "파일럿 라인 보기"),
        "cta2_href": "../#pilot",
        "board": [
            ("Document set", "기본 서류", "INCI · CoA · SDS · CFS", "전성분 · CoA · SDS · CFS",
             "ISO 22716 / CGMP", "ISO 22716 / CGMP"),
            ("Pilot SKUs", "파일럿 SKU", "3 soothing formats", "진정·수분 3종",
             "Ampoule · cream · sheet mask", "앰플 · 크림 · 시트마스크"),
            ("Quote basis", "견적 근거", "Dated snapshot", "확정 단가표",
             "Provisional PI, 14 days", "가견적 PI, 14일 유효"),
            ("Model", "운영 방식", "No stock", "재고 없음",
             "FOB success fee", "FOB 기준 성과 보수"),
        ],
        "verify": {
            "eyebrow": ("What the importer is asked for", "수입사가 실제로 요구받는 것"),
            "h2": ("The checks that decide whether the container leaves on time.",
                   "컨테이너가 제때 뜨는지를 가르는 점검 항목."),
            "lead": ("Cosmetics are cheap to make and expensive to register badly. These are the six things a customs broker, "
                     "a notified body or a retailer's QA team will ask for once the price is agreed.",
                     "화장품은 만들기는 싸고, 등록을 잘못하면 비쌉니다. 가격이 정해진 뒤 통관 대행사, 인증기관, 유통사 QA가 "
                     "실제로 요구하는 여섯 가지입니다."),
            "specs": [
                ("Composition", "성분",
                 "INCI and restricted ingredients", "전성분과 사용 제한 원료",
                 "Full INCI and the percentage band of each ingredient, checked against the destination's prohibited and "
                 "restricted list — EU Annex II, Korea's cosmetic safety standards, Japan's ingredient standards. A formula "
                 "that is legal in Seoul can be a rejection in Jakarta.",
                 "전성분과 성분별 배합 비율 구간을 수입국의 사용금지·제한 원료 목록과 대조합니다. EU Annex II, 국내 화장품 "
                 "안전기준, 일본 성분 기준입니다. 서울에서 적법한 처방이 자카르타에서는 반려 사유가 됩니다.",
                 ["INCI", "Annex II", "Restricted list"]),
                ("Quality", "품질",
                 "Manufacturing site and GMP", "제조 사이트와 GMP",
                 "Who fills the product and under which certificate: ISO 22716 or the US CGMP route. The certificate has to "
                 "cover the site that actually fills, not the brand owner's office.",
                 "누가 충전하고 어떤 인증 아래에서 만드는지 확인합니다. ISO 22716 또는 미국 CGMP입니다. 인증서는 실제로 충전하는 "
                 "사이트를 덮어야 하고, 브랜드 오너의 사무실을 덮어서는 안 됩니다.",
                 ["ISO 22716", "CGMP", "Batch CoA"]),
                ("Registration", "등록",
                 "Who holds the notification in each market", "시장별 등록 명의",
                 "EU CPNP needs a Responsible Person inside the Union. The US MoCRA route needs facility registration and "
                 "product listing. ASEAN, GCC (ECAS/Montaji), Japan and Canada each have their own holder and their own label. "
                 "The desk checks who holds each one before the documents are sent.",
                 "EU CPNP는 역내 책임자(RP)가 필요합니다. 미국 MoCRA는 시설 등록과 제품 리스팅이 필요합니다. 아세안, GCC"
                 "(ECAS·Montaji), 일본, 캐나다는 각각 다른 명의와 라벨을 요구합니다. 서류를 보내기 전에 각 시장의 명의자를 "
                 "확인합니다.",
                 ["CPNP", "MoCRA", "ASEAN", "ECAS", "Japan MAH"]),
                ("Claims", "표방",
                 "What the label is allowed to say", "라벨이 말해도 되는 것",
                 "A calming claim is marketing; a wrinkle-reduction claim is a functional cosmetics review in Korea and a drug "
                 "claim in the US. The pilot SKUs were chosen to avoid the second kind entirely — no efficacy dossier, no OTC route.",
                 "진정 표방은 마케팅이지만, 주름 개선 표방은 국내에서는 기능성 화장품 심사, 미국에서는 의약품 표방입니다. "
                 "파일럿 SKU는 두 번째 종류를 아예 피하도록 골랐습니다. 효능 입증 자료도, OTC 트랙도 없습니다.",
                 ["Claims", "Functional review", "OTC"]),
                ("Packaging", "포장",
                 "Primary packaging and fill", "1차 포장과 충전",
                 "Pump, airless, dropper or tube: the packaging supplier, its material statement, and the separate minimum for "
                 "the component versus the bulk. Packaging usually carries the longer lead time, not the formula.",
                 "펌프, 에어리스, 스포이드, 튜브. 포장 공급사와 소재 성명, 그리고 내용물과 부품의 최소 주문량이 따로 있다는 점을 "
                 "확인합니다. 리드타임이 긴 쪽은 대개 처방이 아니라 포장입니다.",
                 ["Primary pack", "Fill", "Lead time"]),
                ("OEM / ODM", "OEM / ODM",
                 "Private label without losing the formula", "처방을 잃지 않는 자체 브랜드",
                 "Formula ownership, exclusivity and development rounds are agreed under NDA before a sample is made. The "
                 "registration holder, the label owner and the brand owner are three different names on the paperwork, and all "
                 "three must be settled in writing.",
                 "샘플을 만들기 전에 NDA 아래에서 처방 소유권, 독점 여부, 개발 차수를 합의합니다. 등록 명의자, 라벨 소유자, "
                 "브랜드 오너는 서류상 서로 다른 이름이고, 셋 다 서면으로 정리되어야 합니다.",
                 ["OEM", "ODM", "NDA", "Exclusivity"]),
            ],
        },
        "docs": {
            "eyebrow": ("Document pack", "서류 세트"),
            "h2": ("Per SKU, per batch — the pack that goes to the importer",
                   "SKU별, 배치별 — 수입사로 넘어가는 서류 세트"),
            "lead": ("These are the documents the desk collects and checks for a cosmetics shipment. None of them is issued "
                     "by the desk.",
                     "화장품 선적 때 데스크가 모아서 확인하는 서류입니다. 이 가운데 데스크가 발급하는 서류는 없습니다."),
            "rows": [
                ("Full INCI / formula", "전성분·처방", "Manufacturer", "제조사",
                 "The composition the label and the notification are built on", "라벨과 등록의 근거가 되는 조성",
                 "Restricted-ingredient check per destination; allergen labelling", "수입국별 사용제한 원료 확인, 알레르겐 표시"),
                ("Batch CoA", "배치 CoA", "Manufacturer QC", "제조사 품질팀",
                 "That this batch met the specification", "이 배치가 규격에 들어왔다는 것",
                 "Batch number and date match the invoice lot; the parameters are actually listed", "배치 번호·제조일이 인보이스 로트와 일치하는지, 항목이 실제로 적혀 있는지"),
                ("SDS (GHS)", "SDS (GHS)", "Manufacturer", "제조사",
                 "Hazard and transport classification", "유해성·운송 분류",
                 "Language, version and cosmetic-use scope", "언어, 개정판, 화장품 용도 범위"),
                ("CFS — Certificate of Free Sale", "CFS — 자유판매증명", "MFDS / Korean authority", "식약처",
                 "The product is legally sold in Korea", "한국에서 적법하게 판매된다는 것",
                 "Product name and manufacturer match the PI", "제품명·제조사가 PI와 일치하는지"),
                ("ISO 22716 / CGMP certificate", "ISO 22716 / CGMP 인증서", "Certification body", "인증기관",
                 "The filling site works to cosmetics GMP", "충전 사이트가 화장품 GMP로 운영된다는 것",
                 "Site address, scope and validity date", "사이트 주소, 인증 범위, 유효기간"),
                ("Stability and micro test", "안정성·미생물 시험", "Third-party lab", "제3자 시험기관",
                 "The shelf life and PAO claim", "유통기한과 개봉 후 사용기간의 근거",
                 "Accelerated vs real-time; test date against shipment date", "가속·실시간 구분, 시험일과 선적일의 간격"),
                ("Artwork and label proof", "라벨·아트워크 시안", "Manufacturer / brand", "제조사·브랜드",
                 "The label says what the market requires", "라벨이 수입국 요건을 담고 있다는 것",
                 "Mandatory warnings, language, RP name and address", "필수 경고, 언어, 책임자(RP) 이름·주소"),
                ("Packaging specification", "포장 사양서", "Component supplier", "부품 공급사",
                 "The component fits the fill line and the market", "부품이 충전 라인과 시장에 맞는다는 것",
                 "Material statement, recyclability claim, drop test", "소재 성명, 재활용 표방, 낙하 시험"),
            ],
            "callout": ("Provisional", "가견적",
                        "No factory price is published here. A cosmetics quote is issued only from a dated manufacturer price "
                        "snapshot, as a provisional proforma invoice valid 14 days, with freight and insurance on the buyer's "
                        "account under FOB. Trial quantities are a target until the manufacturer confirms them in writing.",
                        "이 페이지에는 공장 단가를 싣지 않습니다. 화장품 견적은 기준일이 있는 제조사 단가표가 확인된 뒤에만, "
                        "유효기간 14일의 가견적 프로포마 인보이스로 발급합니다. 운임·보험은 FOB 기준 바이어 부담입니다. 테스트 "
                        "수량은 제조사가 서면으로 확인하기 전까지 목표입니다."),
        },
        "flow": {
            "eyebrow": ("How an order moves", "주문이 움직이는 순서"),
            "h2": ("Four steps. No step is skipped for speed.", "네 단계. 빠르게 하려고 건너뛰는 단계는 없습니다."),
            "lead": ("", ""),
            "steps": [
                ("Inquiry", "문의",
                 "SKU or formula, destination market, quantity band and the date you need it. A reference product or a "
                 "photo is enough to start.",
                 "SKU 또는 처방, 수입국, 수량 구간, 필요한 시점. 참고 제품이나 사진 한 장이면 시작할 수 있습니다."),
                ("Screening", "스크리닝",
                 "The manufacturer's document pack is checked against the destination requirement before anything is quoted.",
                 "견적을 말하기 전에 제조사 서류 세트를 수입국 요건과 대조합니다."),
                ("Provisional PI", "가견적 PI",
                 "Issued from a dated price snapshot: Incoterms, validity, document list and the terms that are not agreed yet.",
                 "기준일이 있는 단가표로 발급합니다. 인코텀즈, 유효기간, 서류 목록, 아직 합의되지 않은 조건을 함께 적습니다."),
                ("Sample to order", "샘플에서 주문까지",
                 "A sample round, then the order is confirmed on a PI. Freight and insurance stay on the buyer's account under FOB.",
                 "샘플 검토 후 PI로 주문을 확정합니다. FOB 기준 운임·보험은 바이어 부담입니다."),
            ],
        },
        "scope": {
            "eyebrow": ("Destination notes", "수입국 메모"),
            "h2": ("The same product, six different paperwork routes.", "같은 제품, 여섯 개의 다른 서류 경로."),
            "lead": ("Screening notes, not legal advice. The importer's registration agent has the final word in each market.",
                     "점검용 메모이며 법률 자문이 아닙니다. 각 시장의 최종 판단은 수입사의 등록 대행사에 있습니다."),
            "rows": [
                ("European Union", "유럽연합", "CPNP · RP · PIF", "CPNP · RP · PIF",
                 "Notification through CPNP before placing on the market, a Responsible Person established in the EU, and a "
                 "Product Information File with a safety assessment kept available. The label is in the language of the member "
                 "state of sale.",
                 "판매 전 CPNP 통보, EU 역내 책임자(RP), 안전성 평가를 포함한 제품정보파일(PIF) 보관. 라벨은 판매 회원국 언어로 "
                 "표기합니다."),
                ("United States", "미국", "MoCRA · FDA", "MoCRA · FDA",
                 "Cosmetics are not pre-approved, but MoCRA brought facility registration and product listing, adverse-event "
                 "reporting and safety substantiation. A claim that crosses into drug territory changes the route entirely.",
                 "화장품은 사전 승인 대상이 아니지만, MoCRA로 시설 등록·제품 리스팅, 부작용 보고, 안전성 입증 의무가 생겼습니다. "
                 "의약품 영역을 넘는 표방은 경로 자체를 바꿉니다."),
                ("ASEAN", "아세안", "ACD · national notification", "ACD · 국가별 통보",
                 "Notification per member state under the ASEAN Cosmetic Directive, with a local responsible entity and "
                 "local-language labelling.",
                 "아세안 화장품 지침(ACD)에 따라 회원국별로 통보하고, 현지 책임 주체와 현지어 라벨이 필요합니다."),
                ("GCC", "GCC", "ECAS · Montaji", "ECAS · Montaji",
                 "Product registration and conformity through the Gulf systems, with Arabic labelling and an in-market "
                 "responsible party.",
                 "걸프 시스템으로 제품 등록·적합성 확인을 하고, 아랍어 라벨과 역내 책임 주체가 필요합니다."),
                ("Japan", "일본", "Licence · notification", "허가 · 신고",
                 "A marketing authorisation holder in Japan, ingredient compliance against the Japanese standards, and import "
                 "notification per product.",
                 "일본 내 제조판매업 허가 법인, 일본 성분 기준에 대한 적합성, 제품별 수입 신고가 필요합니다."),
                ("Canada", "캐나다", "CNF · Hotlist", "CNF · Hotlist",
                 "Cosmetic Notification Form to Health Canada, an ingredient check against the Cosmetic Ingredient Hotlist, "
                 "and bilingual labelling.",
                 "헬스캐나다 화장품 신고서(CNF), 사용제한 성분 목록(Hotlist) 대조, 영어·불어 병기 라벨이 필요합니다."),
            ],
        },
        "inquiry": {
            "eyebrow": ("Cosmetics inquiry", "화장품 소싱 문의"),
            "h2": ("Tell us the market and the quantity band. We will tell you what is missing.",
                   "시장과 수량 구간을 알려 주십시오. 빠진 것이 무엇인지 답해 드립니다."),
            "lead": ("Whether you are importing Korean skincare or building a private label, the first reply is the same: what "
                     "the documents show, what the destination requires, and where the two do not meet yet.",
                     "한국 스킨케어를 수입하려는 쪽이든 자체 브랜드를 만들려는 쪽이든 첫 회신은 같습니다. 서류에 무엇이 찍혀 "
                     "있는지, 수입국이 무엇을 요구하는지, 아직 둘이 어디서 만나지 못하는지."),
            "cats": [                     ("Ready SKU (pilot line)", "Ready SKU · pilot line", "파일럿 SKU"),
                     ("OEM / ODM private label", "OEM/ODM private label", "OEM/ODM 자체 브랜드"),
                     ("Formula or sample only", "Formula or sample only", "처방·샘플만"),
                     ("Other cosmetics", "Other cosmetics", "기타 화장품")],
        },
    },

    # ------------------------------------------------------------------ 02
    {
        "slug": "semiconductor",
        "ko_slug": "반도체",
        "num": "02",
        "name_en": "Semiconductor & Parts",
        "name_ko": "반도체 · 부품",
        "status": ("Inquiry open", "문의 접수"),
        "status_cls": "",
        "title": ("Semiconductor Parts & Materials Sourcing · AIDODO Global Trade",
                  "반도체 부품·소재 소싱 · AIDODO Global Trade"),
        "desc": ("Cross-border sourcing, Korea first, for semiconductor packaging and test consumables, equipment spare parts, precision-machined "
                 "components, near-wafer materials, and PCB — rigid multilayer, flexible FPCB and metal core — with electronic "
                 "components, connectors and harnesses: drawing- or Gerber-first quotation, material certificates, FAI, "
                 "IPC-A-600 Class 2/3 and UL, cleanroom and RoHS/REACH documentation, second-source and EOL checks.",
                 "반도체 패키징·테스트 소모품, 장비 예비품, 정밀 가공 부품, 웨이퍼 인접 소재, 그리고 경성 다층 PCB·연성 FPCB·"
                 "메탈 PCB와 전자부품·커넥터·하네스의 한국 우선 크로스보더 소싱. 도면·거버 기반 견적, 재질 증명서, FAI, IPC-A-600 Class 2/3·"
                 "UL, 청정도, RoHS·REACH 서류, 2차 소스·EOL 점검."),
        "eyebrow": ("Vertical 02 · Semiconductor & Parts", "업종 02 · 반도체 · 부품"),
        "h1": ("A part number is not a specification. Send the drawing — or the Gerber.",
               "품번은 사양이 아닙니다. 도면을, 또는 거버를 보내 주십시오."),
        "sub": ("This vertical covers the unglamorous half of the supply chain: packaging and test consumables, equipment spare "
                "parts, precision-machined components and the materials that wear out — and the board itself, rigid multilayer, "
                "flex or metal core, with the components, connectors and harnesses that sit on it. A quote is made from a drawing "
                "revision, a Gerber (RS-274X) and a stackup, and a quantity band, not from a part number typed into a search box. "
                "<b>No supplier is named on this page</b> — a manufacturer is introduced per inquiry, under a 24-month NCNDA "
                "signed before any Gerber or BOM travels.",
                "이 업종은 공급망에서 눈에 덜 띄는 절반을 다룹니다. 패키징·테스트 소모품, 장비 예비품, 정밀 가공 부품, 그리고 "
                "닳아서 교체되는 소재에 더해, 기판 자체 — 경성 다층·연성 FPCB·메탈 PCB — 와 그 위에 올라가는 전자부품·"
                "커넥터·하네스까지 다룹니다. 견적은 검색창에 품번을 넣어 만드는 것이 아니라, 도면 리비전·거버(RS-274X)·적층 "
                "사양과 수량 구간에서 나옵니다. <b>이 페이지에는 공급사 실명을 싣지 않습니다.</b> 제조사는 문의별로, 거버·"
                "BOM이 오가기 전에 체결하는 NCNDA(24개월) 아래에서 소개합니다."),
        "note": ("No part number, factory price or supplier name appears on this page, and no board is quoted before a stackup "
                 "and a documented fabrication spec. A quote exists only after a drawing revision or Gerber set and a dated "
                 "manufacturer price snapshot.",
                 "이 페이지에는 품번, 공장 단가, 공급사 실명을 싣지 않으며, 적층과 제작 사양이 문서로 확인되기 전에는 기판 "
                 "단가를 말하지 않습니다. 견적은 도면 리비전이나 거버 세트, 기준일이 있는 제조사 단가표가 확인된 뒤에만 "
                 "존재합니다."),
        "cta1": ("Send a parts inquiry", "부품 소싱 문의"),
        "cta2": ("What we screen", "점검 항목 보기"),
        "cta2_href": "#verify",
        "board": [
            ("Quote basis", "견적 근거", "Drawing · Gerber", "도면 · 거버",
             "RS-274X + stackup", "RS-274X + 적층"),
            ("Material proof", "재질 증명", "Mill certificate", "밀 시트",
             "EN 10204 3.1", "EN 10204 3.1"),
            ("Compliance", "규제", "RoHS · REACH · 3TG", "RoHS · REACH · 3TG",
             "per part, dated", "부품별 · 기준일"),
            ("Continuity", "지속 공급", "Second source", "2차 소스",
             "EOL / last-time-buy", "EOL · 최종구매"),
        ],
        "verify": {
            "eyebrow": ("What the line asks before it approves a part", "라인이 부품을 승인하기 전에 묻는 것"),
            "h2": ("Eight things get a part or a board rejected. None of them is the price.",
                   "부품과 기판이 반려되는 이유 여덟 가지. 가격은 그중에 없습니다."),
            "lead": ("A cheaper part that fails incoming inspection costs more than the part. These are the checks made before a "
                     "quote is issued, so that the sample round is the first time the part is tested, not the first time the "
                     "questions are asked.",
                     "수입 검사에서 떨어지는 싼 부품은 부품값보다 비쌉니다. 견적 전에 확인하는 항목이며, 그래야 샘플 단계가 "
                     "부품을 처음 시험하는 자리가 되고, 질문을 처음 던지는 자리가 되지 않습니다."),
            "specs": [
                ("Specification", "사양",
                 "Drawing revision and tolerance", "도면 리비전과 공차",
                 "A 2D drawing with revision, a 3D model, the critical-to-quality dimensions and the GD&amp;T callouts. If the "
                 "revision is not fixed, two suppliers quote two different parts — and the buyer finds out at incoming inspection.",
                 "리비전이 있는 2D 도면, 3D 모델, 핵심 품질 특성 치수, GD&amp;T 표기. 리비전이 고정되지 않으면 두 공급사가 서로 다른 "
                 "부품을 견적하고, 바이어는 수입 검사에서야 그 사실을 알게 됩니다.",
                 ["Drawing rev.", "GD&amp;T", "CTQ"]),
                ("Material", "재질",
                 "What the mill certificate actually proves", "밀 시트가 실제로 증명하는 것",
                 "Heat number, chemistry and mechanical properties per EN 10204 3.1 — and what it does not prove: machining, "
                 "heat treatment after machining, surface finish, or that the certificate belongs to this lot. For ceramics and "
                 "polymers, the grade and the manufacturer's own CoA matter more than the trade name.",
                 "EN 10204 3.1에 따른 히트 번호, 화학 성분, 기계적 성질. 그리고 그것이 증명하지 않는 것: 가공, 가공 후 열처리, "
                 "표면 조도, 이 인증서가 이 로트의 것이라는 점. 세라믹과 폴리머는 상품명보다 등급과 제조사 자체 CoA가 더 "
                 "중요합니다.",
                 ["EN 10204 3.1", "Heat No.", "SUS316L", "Al2O3", "PEEK"]),
                ("Cleanliness", "청정도",
                 "Cleanroom class and cleaning method", "청정도 등급과 세정 방법",
                 "ISO 14644 class of the machining and assembly area, the cleaning or passivation step, particle limits where the "
                 "part touches a wafer, vacuum or plasma cleaning, and ESD-safe packaging for anything electrical.",
                 "가공·조립 구역의 ISO 14644 등급, 세정·패시베이션 공정, 웨이퍼에 닿는 부품의 파티클 허용치, 진공·플라즈마 세정, "
                 "전기 부품의 ESD 포장까지 확인합니다.",
                 ["ISO 14644", "Particle", "ESD"]),
                ("Inspection", "검사",
                 "FAI, CMM and the sampling plan", "FAI, CMM, 샘플링 계획",
                 "A first-article inspection report against the drawing, CMM data for the critical dimensions, the sampling level "
                 "for the production lot, and the calibration status of the gauges that produced the numbers.",
                 "도면 대비 초도품 검사(FAI) 성적서, 핵심 치수의 CMM 데이터, 양산 로트의 샘플링 수준, 그 숫자를 만든 측정기의 "
                 "교정 상태까지 확인합니다.",
                 ["FAI", "CMM", "AQL", "Calibration"]),
                ("Compliance", "규제",
                 "RoHS, REACH, conflict minerals — and export control", "RoHS, REACH, 분쟁광물, 수출통제",
                 "Per-part RoHS and REACH SVHC declarations with a date, China RoHS and Prop 65 where the buyer's market needs "
                 "them, and CMRT for 3TG. Export-control classification is not decided by the desk: it is confirmed with the "
                 "manufacturer and, where needed, a classification body.",
                 "부품별 RoHS·REACH SVHC 신고서와 기준일, 바이어 시장에 따라 중국 RoHS·Prop 65, 3TG에 대한 CMRT. 수출통제 "
                 "판정은 데스크가 하지 않습니다. 제조사와, 필요한 경우 판정 기관을 통해 확인합니다.",
                 ["RoHS", "REACH", "CMRT", "Export control"]),
                ("Continuity", "지속 공급",
                 "Second source before the first shortage", "첫 공급 중단 전에 2차 소스",
                 "A cross-reference or a qualified alternate, the manufacturer's PCN/EOL notice period, last-time-buy quantity, "
                 "tooling ownership and NRE, and whether the part is made to order or held in stock. A part that cannot be "
                 "re-ordered is a design risk, not a purchasing one.",
                 "크로스 레퍼런스 또는 검증된 대체품, 제조사의 PCN·EOL 통보 기간, 최종구매 수량, 금형·공구 소유권과 NRE, 수주생산인지 "
                 "재고 보유인지. 다시 주문할 수 없는 부품은 구매 리스크가 아니라 설계 리스크입니다.",
                 ["Second source", "PCN", "EOL", "Tooling"]),
                ("PCB data", "PCB 데이터",
                 "Gerber, stackup — and what actually fixes the price", "거버·적층, 그리고 단가를 고정하는 것",
                 "A rigid multilayer, flex or metal-core board is quoted from RS-274X Gerber data, an NC drill file, a layer "
                 "stackup with impedance targets, the surface finish (ENIG, HASL, OSP) and the copper weight. If the stackup or "
                 "the impedance is not fixed in writing, two fabricators quote two different boards.",
                 "경성 다층·연성·메탈 기판은 RS-274X 거버, NC 드릴, 임피던스 목표가 있는 적층 구조, 표면처리(ENIG·HASL·OSP), "
                 "동박 두께로 견적합니다. 적층이나 임피던스가 서면으로 고정되지 않으면 두 제조사가 서로 다른 기판을 견적합니다.",
                 ["Gerber RS-274X", "Stackup", "ENIG/HASL/OSP", "1–4 oz"]),
                ("BOM and components", "BOM·전자부품",
                 "The BOM decides the price, not the board", "단가를 정하는 것은 기판이 아니라 BOM",
                 "Assembly and component supply are priced from the BOM: MPN and manufacturer, quantity per board, the approved "
                 "alternates, and the lifecycle status. An EOL or NRND line without a qualified alternate is a design risk, and a "
                 "broker part with an unknown date code is a different part.",
                 "실장과 부품 공급은 BOM으로 견적합니다. MPN과 제조사, 보드당 수량, 승인된 대체품, 라이프사이클 상태입니다. 검증된 "
                 "대체품이 없는 EOL·NRND 품목은 설계 리스크이고, 데이트 코드를 알 수 없는 브로커 부품은 다른 부품입니다.",
                 ["BOM", "EOL / NRND", "Alternate", "IPC-A-610"]),
            ],
        },
        "docs": {
            "eyebrow": ("Document pack", "서류 세트"),
            "h2": ("The paperwork an incoming inspection asks for", "수입 검사가 요구하는 서류"),
            "lead": ("The desk collects this per part, per board and per lot. Where a manufacturer cannot issue one of these, the "
                     "gap is reported as a gap.",
                     "부품별·기판별·로트별로 모으는 서류입니다. 제조사가 발급할 수 없는 항목이 있으면, 그것을 없는 그대로 "
                     "보고합니다."),
            "rows": [
                ("Drawing (revision controlled)", "도면(리비전 관리)", "Buyer / manufacturer", "바이어·제조사",
                 "The only valid specification", "유일하게 유효한 사양",
                 "Revision quoted on the PO, not only in an email", "리비전이 PO에 적혀 있는지(메일만이 아니라)"),
                ("Datasheet / specification", "데이터시트·사양서", "Manufacturer", "제조사",
                 "The performance limits of the part", "부품의 성능 한계",
                 "Parameters match the tool or assembly, not a similar part", "유사 부품이 아니라 해당 장비·조립품과 일치하는지"),
                ("Material certificate 3.1", "재질 증명서 3.1", "Mill / material maker", "밀·소재 제조사",
                 "Heat number, chemistry, mechanicals", "히트 번호, 화학 성분, 기계적 성질",
                 "Heat number on the certificate matches the parts and the CoC", "인증서의 히트 번호가 부품·CoC와 일치하는지"),
                ("CoC / CoA", "CoC / CoA", "Manufacturer", "제조사",
                 "Conformance of this lot to the specification", "이 로트가 사양에 적합하다는 것",
                 "Lot and date code; scope covers all characteristics", "로트·데이트 코드, 모든 특성을 포함하는 범위인지"),
                ("FAI / dimensional report", "FAI·치수 성적서", "Manufacturer", "제조사",
                 "The actual measured values", "실제 측정값",
                 "Critical dimensions present; gauge calibration current", "핵심 치수 포함, 측정기 교정 유효"),
                ("Cleanroom and cleaning record", "청정도·세정 기록", "Manufacturer", "제조사",
                 "The claimed cleanliness", "주장하는 청정도",
                 "Class, method and date; packaging matches the claim", "등급·방법·일자, 포장이 주장과 일치하는지"),
                ("RoHS / REACH declaration", "RoHS·REACH 신고서", "Manufacturer", "제조사",
                 "Restricted substance status", "규제 물질 상태",
                 "Per part, dated, with the exemption cited if one is used", "부품별·기준일, 예외 조항 사용 시 명시"),
                ("CMRT (3TG)", "CMRT (3TG)", "Manufacturer", "제조사",
                 "Conflict-mineral sourcing", "분쟁광물 조달",
                 "Smelter list and reporting year", "제련소 목록과 보고 연도"),
                ("Gerber (RS-274X) · NC drill", "거버(RS-274X)·NC 드릴", "Buyer", "바이어",
                 "The fabrication data, layer by layer", "레이어별 제작 데이터",
                 "Revision, layer count, drill file and array in the same set", "리비전·층수·드릴·패널 배열이 한 세트에 있는지"),
                ("Stackup · impedance spec", "적층·임피던스 사양", "Buyer / fabricator", "바이어·제조사",
                 "Layer build-up and controlled impedance", "층 구성과 임피던스 제어",
                 "Dielectric, copper weight and target Ω fixed before the quote", "견적 전에 유전율·동박 두께·목표 임피던스 확정"),
                ("Fabrication notes", "제작 사양서", "Buyer", "바이어",
                 "Surface finish, copper weight, mask, thickness", "표면처리·동박 두께·마스크·기판 두께",
                 "ENIG, HASL or OSP named; IPC class and UL file stated", "ENIG·HASL·OSP 명시, IPC 클래스·UL 파일 기재"),
                ("IPC-A-600 / IPC-A-610 report", "IPC-A-600·IPC-A-610 성적서", "Fabricator / assembler", "제조사·실장사",
                 "The acceptance class actually applied", "실제로 적용한 합격 클래스",
                 "Class 2 or 3 named; microsection and AOI data attached", "Class 2·3 명시, 마이크로섹션·AOI 데이터 첨부"),
                ("BOM with lifecycle and alternates", "BOM·라이프사이클·대체품", "Buyer", "바이어",
                 "What is on the board, and what happens when it ends", "기판에 무엇이 있고, 단종되면 어떻게 되는지",
                 "MPN, manufacturer, approved alternates, EOL/NRND/LTB flag", "MPN·제조사·승인 대체품·EOL/NRND/LTB 표시"),
            ],
            "callout": ("Provisional", "가견적",
                        "A part number, a factory price and a supplier name are not published here. A quote is issued from a "
                        "drawing revision or a Gerber set and a dated manufacturer price snapshot, as a provisional PI valid "
                        "14 days. Tooling, stencil, NRE and first-article cost are quoted as separate lines, never hidden in the "
                        "unit price.",
                        "이 페이지에는 품번, 공장 단가, 공급사 실명을 싣지 않습니다. 견적은 도면 리비전이나 거버 세트, 기준일이 "
                        "있는 제조사 단가표로, 유효기간 14일의 가견적 PI로 발급합니다. 금형·스텐실·NRE·초도품 비용은 별도 "
                        "항목으로 견적하며 단가에 숨기지 않습니다."),
        },
        "rates": {
            "eyebrow": ("Boards and components · how each is quoted", "기판·부품 · 종류별 견적 기준"),
            "h2": ("Five kinds of board, five different ways to be quoted wrong.",
                   "기판 다섯 종류, 견적이 틀리는 방식도 다섯 가지."),
            "lead": ("A PCB is not one product. A four-layer control board, a flex antenna and an aluminium LED board are "
                     "priced on different variables, so each is normalised to the lines below before any number is compared. A "
                     "price appears only in a written quote with a data revision, a quantity band and a date.",
                     "PCB는 한 가지 제품이 아닙니다. 4층 제어 보드, 연성 안테나 기판, 알루미늄 LED 기판은 단가를 결정하는 "
                     "변수가 다릅니다. 그래서 숫자를 비교하기 전에 아래 항목으로 종류별 기준을 맞춥니다. 가격은 데이터 "
                     "리비전·수량 구간·기준일이 있는 서면 견적에서만 존재합니다."),
            "cols": (("Board / item", "종류"), ("What decides the price", "단가를 정하는 것"),
                     ("Process limits to state", "명시할 공정 한계"), ("What fails without it", "없으면 실패하는 것")),
            "rows": [
                (("Rigid multilayer PCB", "경성 다층 PCB"),
                 ("Layer count, panel utilisation, drill count", "층수, 패널 활용률, 드릴 수"),
                 ("4–20+ layers, min trace/space, via type", "4~20층 이상, 최소 선폭/간격, 비아 종류"),
                 ("Two fabricators quote two different boards", "두 제조사가 다른 기판을 견적")),
                (("Flexible FPCB", "연성 FPCB"),
                 ("PI material, coverlay, stiffener, bend requirement", "PI 소재, 커버레이, 스티프너, 굴곡 요구"),
                 ("1–6 layers, bend radius, plating", "1~6층, 굴곡 반경, 도금"),
                 ("Design passes the quote, fails the bend test", "견적은 통과하고 굴곡 시험에서 실패")),
                (("Metal-core PCB", "메탈 PCB"),
                 ("Aluminium/copper base, thermal dielectric, isolation", "알루미늄·구리 베이스, 방열 절연층, 절연 내압"),
                 ("Base thickness, thermal conductivity, withstand voltage", "베이스 두께, 열전도율, 절연 내압"),
                 ("Compared against an FR-4 price and under-specified", "FR-4 가격과 비교해 사양이 빠짐")),
                (("PCB assembly", "PCB 실장"),
                 ("BOM cost, placement count, sides, test coverage", "BOM 원가, 실장 점수, 면수, 시험 범위"),
                 ("SMT/THT mix, AOI · ICT · FCT, MSL handling", "SMT/THT 혼합, AOI·ICT·FCT, MSL 취급"),
                 ("A price built on an assumed BOM", "가정한 BOM으로 만든 단가")),
                (("Connector · harness", "커넥터·하네스"),
                 ("Connector MPN, wire gauge, length, labour", "커넥터 MPN, 전선 규격, 길이, 작업비"),
                 ("Pinout, AWG, shielding, continuity and pull test", "핀아웃, AWG, 차폐, 연속성·인장 시험"),
                 ("A harness that mates with nothing", "결합되지 않는 하네스")),
            ],
            "note": ("Why it stays provisional", "왜 가견적인가",
                     "Every line above is a variable the buyer controls, and each one can move the price before the panel is "
                     "even nested. A 24-month NCNDA is signed before a Gerber or a BOM is released, so the data set can be "
                     "checked with a fabricator without it leaving the desk's control.",
                     "위 항목은 모두 바이어가 결정하는 변수이고, 패널을 짜기 전에도 가격을 움직입니다. 거버나 BOM이 나가기 전에 "
                     "NCNDA(24개월)를 체결하므로, 데이터 세트를 통제 밖으로 내보내지 않고 제조사와 검토할 수 있습니다."),
        },
        "flow": {
            "eyebrow": ("How a part moves", "부품이 움직이는 순서"),
            "h2": ("From drawing to first article", "도면에서 초도품까지"),
            "lead": ("", ""),
            "steps": [
                ("Drawing, Gerber or BOM", "도면·거버·BOM",
                 "For a part: 2D/3D, revision, material, quantity band and the standard it must meet. For a board: Gerber "
                 "RS-274X, stackup and impedance, surface finish, copper weight and IPC class. For an assembly: the BOM with "
                 "its alternates.",
                 "부품은 2D/3D, 리비전, 재질, 수량 구간, 충족해야 하는 규격. 기판은 거버(RS-274X), 적층·임피던스, 표면처리, "
                 "동박 두께, IPC 클래스. 실장은 대체품까지 담은 BOM."),
                ("Screening and NCNDA", "스크리닝·NCNDA",
                 "The manufacturer is checked for the process it actually runs — machining, cleaning, assembly — before drawings "
                 "travel. NCNDA first.",
                 "도면이 오가기 전에 제조사가 실제로 운영하는 공정(가공·세정·조립)을 확인합니다. NCNDA가 먼저입니다."),
                ("Provisional quote", "가견적",
                 "Unit price from a dated snapshot, with tooling, NRE, the minimum of the process and the lead time as separate lines.",
                 "기준일이 있는 단가표로 단가를 내고, 금형·NRE·공정 최소 수량·리드타임을 별도 항목으로 적습니다."),
                ("Sample, FAI, then order", "샘플·FAI·주문",
                 "A sample and a first article against the drawing; production begins only after the FAI is approved in writing.",
                 "도면 대비 샘플과 초도품을 확인하고, FAI가 서면 승인된 뒤에만 양산을 시작합니다."),
            ],
        },
        "scope": {
            "eyebrow": ("Scope", "소싱 범위"),
            "h2": ("What this vertical sources", "이 업종에서 소싱하는 것"),
            "lead": ("Six groups, each with its own failure mode. Anything outside them is answered honestly rather than "
                     "stretched to fit.",
                     "여섯 그룹이고, 각각 실패하는 방식이 다릅니다. 그 밖의 품목은 억지로 끼워 맞추지 않고 사실대로 답합니다."),
            "rows": [
                ("Packaging and test consumables", "패키징·테스트 소모품",
                 "trays · sockets · tapes · blades", "트레이 · 소켓 · 테이프 · 블레이드",
                 "Consumables that touch the device: JEDEC trays, test sockets and pogo pins, dicing blades and tape, carrier "
                 "tape. The checks are dimensional repeatability, material consistency across lots and a supplier that can hold "
                 "a shelf life.",
                 "디바이스에 닿는 소모품입니다. JEDEC 트레이, 테스트 소켓과 포고핀, 다이싱 블레이드와 테이프, 캐리어 테이프. "
                 "치수 반복성, 로트 간 소재 편차, 유통기한을 지킬 수 있는 공급사인지가 점검 항목입니다."),
                ("Equipment spare parts", "장비 예비품",
                 "ceramic · quartz · seals · motors", "세라믹 · 석영 · 씰 · 모터",
                 "Wear parts and spares for tools already in the field. The hard part is not making the part but proving "
                 "equivalence: material grade, surface finish, dimensional match and the tool model it fits.",
                 "이미 현장에 들어가 있는 장비의 소모·교체 부품입니다. 어려운 것은 제작이 아니라 동등성 증명입니다. 재질 등급, "
                 "표면 조도, 치수 일치, 그리고 어느 장비 모델에 맞는 부품인지."),
                ("Precision machining and assembly", "정밀 가공·조립",
                 "CNC · turning · surface finish", "CNC · 선삭 · 표면 조도",
                 "Small, tight-tolerance metal and polymer parts, often with a cleaning or coating step. Drawing, tolerance, Ra "
                 "and inspection method decide whether two quotes are comparable at all.",
                 "작고 공차가 빡빡한 금속·폴리머 부품이며, 세정이나 코팅 공정이 붙는 경우가 많습니다. 도면, 공차, 표면 조도, "
                 "검사 방법이 정해져야 두 견적이 비교 가능해집니다."),
                ("Materials and near-wafer parts", "소재·웨이퍼 인접 부품",
                 "Si · SiC · Al2O3 · PEEK", "Si · SiC · Al2O3 · PEEK",
                 "Substrates, carriers and high-purity materials where the certificate and the handling matter more than the shape. "
                 "Purity, particles and outgassing are asked for before price.",
                 "기판, 캐리어, 고순도 소재입니다. 형상보다 증명서와 취급이 중요한 품목이고, 가격보다 순도·파티클·아웃개싱을 먼저 "
                 "확인합니다."),
                ("Rigid · flex · metal PCB", "경성·연성·메탈 PCB",
                 "multilayer · FPCB · alu core", "다층 · FPCB · 알루미늄",
                 "Boards from a four-layer rigid control board to a six-layer flex and an aluminium-core power board. Gerber, "
                 "stackup, impedance, surface finish and copper weight are checked before a fabricator sees the file, and the "
                 "acceptance class (IPC-A-600 Class 2 or 3) is agreed, not assumed.",
                 "4층 경성 제어 보드부터 6층 연성, 알루미늄 메탈 전원 기판까지. 제조사에 파일이 가기 전에 거버·적층·임피던스·"
                 "표면처리·동박 두께를 확인하고, 합격 클래스(IPC-A-600 Class 2·3)는 추정하지 않고 합의합니다."),
                ("Components · connectors · harness", "전자부품·커넥터·하네스",
                 "BOM · connector · crimp harness", "BOM · 커넥터 · 압착 하네스",
                 "BOM-driven component supply, board connectors with the mating part identified, and crimped harnesses with a "
                 "pinout and a continuity test. Lifecycle status, and the difference between an authorised and a broker part, "
                 "are stated on the quote.",
                 "BOM 기반 부품 공급, 상대품이 확인된 보드 커넥터, 핀아웃과 연속성 시험이 있는 압착 하네스. 라이프사이클 상태와 "
                 "정품 유통·브로커 부품의 차이를 견적서에 적습니다."),
            ],
        },
        "inquiry": {
            "eyebrow": ("Semiconductor inquiry", "반도체 부품 문의"),
            "h2": ("Send the drawing revision, the Gerber set or the BOM.", "도면 리비전, 거버 세트, 또는 BOM을 보내 주십시오."),
            "lead": ("A part number alone is answered with a question. With a drawing revision, a material and a target date — or "
                     "a Gerber set, a stackup and a BOM — the first reply can say which documents exist and where the gaps are.",
                     "품번만 보내시면 질문으로 답하게 됩니다. 도면 리비전·재질·목표일이 있거나, 거버 세트·적층 사양·BOM이 "
                     "있으면 첫 회신에서 어떤 서류가 있고 어디가 비어 있는지 말씀드릴 수 있습니다."),
            "cats": [                     ("Packaging / test consumable", "Packaging / test consumable", "패키징·테스트 소모품"),
                     ("Equipment spare part", "Equipment spare part", "장비 예비품"),
                     ("Precision machined part", "Precision machined part", "정밀 가공품"),
                     ("PCB / FPCB fabrication", "PCB / FPCB fabrication", "PCB·FPCB 제작"),
                     ("PCB assembly (SMT)", "PCB assembly (SMT)", "PCB 실장(SMT)"),
                     ("Components · connector · harness", "Components · connector · harness", "전자부품·커넥터·하네스"),
                     ("Material / substrate", "Material / substrate", "소재·기판")],
        },
    },

    # ------------------------------------------------------------------ 03
    {
        "slug": "ingredients",
        "ko_slug": "원료",
        "num": "03",
        "name_en": "Raw Materials & Ingredients",
        "name_ko": "원료 · 소재",
        "status": ("Inquiry open", "문의 접수"),
        "status_cls": "",
        "title": ("Raw Materials & Ingredient Sourcing — Korea and partner origins · AIDODO Global Trade",
                  "원료·소재 소싱 · AIDODO Global Trade"),
        "desc": ("Ingredient sourcing by grade, Korea first: cosmetic, food, health-functional and industrial raw materials with "
                 "TDS, batch CoA, SDS, certificate of origin, halal/kosher and heavy-metal reports, sample-first and a "
                 "provisional PI before any price.",
                 "등급별 원료 소싱, 한국 원산 우선. 화장품·식품·건강기능식품·산업용 원료의 TDS, 배치 CoA, SDS, 원산지증명, 할랄·코셔, "
                 "중금속 성적서. 샘플 우선, 가격 이전의 가견적 PI."),
        "eyebrow": ("Vertical 03 · Raw Materials & Ingredients", "업종 03 · 원료 · 소재"),
        "h1": ("Same CAS number, different grade. The grade comes first.",
               "같은 CAS 번호, 다른 등급. 등급을 먼저 확정합니다."),
        "sub": ("This vertical covers cosmetic, food, health-functional and industrial raw materials. Two suppliers can quote the "
                "same CAS number and deliver two different products: the grade decides the document set, the testing and the "
                "price. The desk settles the grade in writing before a sample is sent.",
                "화장품·식품·건강기능식품·산업용 원료를 다룹니다. 같은 CAS 번호로 두 공급사가 견적해도 서로 다른 제품이 옵니다. "
                "등급이 서류 세트와 시험 항목, 가격을 결정합니다. 데스크는 샘플을 보내기 전에 등급을 서면으로 확정합니다."),
        "note": ("No price per kilogram, no MOQ and no supplier name is published on this page. A quote follows a sample and a "
                 "batch-specific CoA.",
                 "이 페이지에는 kg당 가격, MOQ, 공급사 실명을 싣지 않습니다. 견적은 샘플과 배치별 CoA 다음에 나옵니다."),
        "cta1": ("Send an ingredient inquiry", "원료 소싱 문의"),
        "cta2": ("What we check", "점검 항목 보기"),
        "cta2_href": "#verify",
        "board": [
            ("Grade", "등급", "Cosmetic · food · technical", "화장품 · 식품 · 산업용",
             "fixed before the quote", "견적 전에 확정"),
            ("Batch proof", "배치 증명", "CoA per lot", "로트별 CoA",
             "spec vs actual", "규격 대비 실측"),
            ("Origin", "원산지", "COO · FTA · HS", "COO · FTA · HS",
             "tariff before price", "가격보다 관세 먼저"),
            ("Sample", "샘플", "Lab sample first", "실험실 샘플 먼저",
             "then drum or IBC", "그 다음 드럼·IBC"),
        ],
        "verify": {
            "eyebrow": ("What a formulator or a QA team asks", "처방 연구원이나 QA가 묻는 것"),
            "h2": ("Six questions that decide whether a drum is accepted.", "드럼 한 통이 입고되느냐를 가르는 여섯 가지 질문."),
            "lead": ("The usual failure in ingredients is not fraud but a grade mismatch: food-grade material offered for a cosmetic "
                     "brief, or a technical grade with the right assay and the wrong impurity profile.",
                     "원료에서 흔한 실패는 사기가 아니라 등급 불일치입니다. 화장품 과제에 식품 등급을 제안하거나, 함량은 맞지만 "
                     "불순물 프로파일이 다른 공업용 등급을 보내는 경우입니다."),
            "specs": [
                ("Grade", "등급",
                 "Which grade, in writing", "어떤 등급인지, 서면으로",
                 "Cosmetic, food, feed, technical or pharmacopoeial (USP/EP/JP). The same substance has different impurity limits, "
                 "different testing and a different price per kilogram. The grade is written on the quote, the CoA and the label — "
                 "or it is not agreed.",
                 "화장품용, 식품용, 사료용, 공업용, 또는 약전 등급(USP/EP/JP). 같은 물질도 불순물 한도, 시험 항목, kg당 가격이 "
                 "다릅니다. 등급은 견적서와 CoA, 라벨에 적혀야 하고, 적혀 있지 않으면 합의된 것이 아닙니다.",
                 ["cosmetic", "food", "USP/EP", "technical"]),
                ("Specification", "규격",
                 "TDS against the batch CoA", "TDS와 배치 CoA의 대조",
                 "The TDS states the target; the CoA states what this lot actually measured. Assay method, impurity profile, heavy "
                 "metals, microbial limits, residual solvents, particle size and moisture are checked line by line, not by the "
                 "headline assay.",
                 "TDS는 목표 규격을, CoA는 이 로트의 실측값을 적습니다. 함량 시험법, 불순물 프로파일, 중금속, 미생물 한도, "
                 "잔류용매, 입도, 수분을 항목별로 대조하며, 대표 함량 숫자 하나로 판단하지 않습니다.",
                 ["Assay", "Impurity", "Heavy metals", "Residual solvents"]),
                ("Safety data", "안전 자료",
                 "SDS and what section 14 says", "SDS와 14항의 의미",
                 "GHS classification, UN number, packing group and transport mode decide whether the material moves by sea, by "
                 "air, or not at all in the quantity requested. The importer's Korean MSDS obligation is checked at the same time.",
                 "GHS 분류, UN 번호, 포장 등급, 운송 모드가 해상인지 항공인지, 아니면 요청 수량으로는 아예 못 보내는지를 "
                 "결정합니다. 수입사의 국내 MSDS 작성 의무도 함께 확인합니다.",
                 ["GHS", "UN No.", "IMDG", "IATA"]),
                ("Origin and tariff", "원산지·관세",
                 "Country of origin, not country of shipping", "선적국이 아니라 원산지",
                 "Certificate of origin, FTA eligibility (KORUS, EU-Korea, RCEP), HS code and anti-dumping exposure. A two-percent "
                 "tariff difference can outweigh the price difference the buyer negotiated for.",
                 "원산지증명, FTA 적용 가능성(KORUS, 한-EU, RCEP), HS 코드, 반덤핑 노출. 2%의 관세 차이가 바이어가 협상한 "
                 "가격 차이를 덮어버릴 수 있습니다.",
                 ["COO", "FTA", "HS", "Anti-dumping"]),
                ("Certification", "인증",
                 "Halal, kosher, non-GMO, organic", "할랄, 코셔, Non-GMO, 유기",
                 "A certificate is only useful if it covers this manufacturing site and this line, and if the certifier is "
                 "recognised in the buyer's market. The desk checks the scope and the expiry date, not just the logo.",
                 "인증서는 이 제조 사이트와 이 라인을 덮고, 그 인증기관이 바이어 시장에서 인정될 때만 쓸모가 있습니다. 로고만 "
                 "보지 않고 범위와 유효기간을 확인합니다.",
                 ["Halal", "Kosher", "Non-GMO", "Organic"]),
                ("Handling", "취급",
                 "Packaging, shelf life and retest", "포장, 유통기한, 재시험",
                 "25 kg bag, 200 L drum or IBC; a food-contact statement for the packaging; storage temperature, humidity and "
                 "light sensitivity; shelf life and retest date against the buyer's production schedule.",
                 "25kg 지대, 200L 드럼, IBC. 포장재의 식품접촉 성명, 보관 온도·습도·차광, 바이어 생산 일정에 맞춘 유통기한과 "
                 "재시험일을 확인합니다.",
                 ["Packaging", "Storage", "Shelf life", "Retest"]),
            ],
        },
        "docs": {
            "eyebrow": ("Document pack", "서류 세트"),
            "h2": ("The document set behind one drum", "드럼 한 통 뒤에 있는 서류 세트"),
            "lead": ("Per lot, per grade. The desk collects these and reports any line the manufacturer cannot issue.",
                     "로트별, 등급별로 모으는 서류입니다. 제조사가 발급하지 못하는 항목은 그대로 보고합니다."),
            "rows": [
                ("TDS (technical data sheet)", "TDS(기술자료)", "Manufacturer", "제조사",
                 "The specification the material is sold against", "어떤 규격으로 판매되는지",
                 "Grade, application and limits stated, not implied", "등급·용도·한도가 암시가 아니라 명시인지"),
                ("Batch CoA", "배치 CoA", "Manufacturer QC", "제조사 품질팀",
                 "What this lot measured", "이 로트의 실측값",
                 "Batch number, test methods and limits printed beside the results", "배치 번호, 시험법, 규격 한도가 결과 옆에 있는지"),
                ("SDS (GHS)", "SDS (GHS)", "Manufacturer", "제조사",
                 "Hazard, handling and transport", "유해성·취급·운송",
                 "Current version; section 14 matches the shipping mode", "최신판, 14항이 실제 운송 모드와 일치하는지"),
                ("Certificate of origin / FTA", "원산지증명·FTA", "Chamber of commerce / authority", "상공회의소·기관",
                 "Origin and tariff eligibility", "원산지와 관세 적용 근거",
                 "Origin criterion stated; issuer recognised by the buyer's customs", "원산지 기준 명시, 바이어 세관이 인정하는 발급기관인지"),
                ("Allergen / GMO statement", "알레르겐·GMO 성명", "Manufacturer", "제조사",
                 "Labelling and claim basis", "라벨·표방의 근거",
                 "Covers this line, dated and signed", "이 라인을 덮는지, 날짜와 서명이 있는지"),
                ("Halal / kosher / organic certificate", "할랄·코셔·유기 인증서", "Certifier", "인증기관",
                 "Claim basis for the market", "시장별 표방 근거",
                 "Site scope, product scope, expiry", "사이트 범위, 제품 범위, 유효기간"),
                ("Heavy metals / micro report", "중금속·미생물 성적서", "Third-party lab", "제3자 시험기관",
                 "Safety limits against the destination rule", "수입국 기준 대비 안전 한도",
                 "Methods and limits stated; sample date against lot date", "시험법·한도 명시, 시료일과 로트일의 간격"),
                ("Food additive / excipient grade statement", "식품첨가물·부형제 등급 성명", "Manufacturer", "제조사",
                 "FCC, USP/EP/JP conformity", "FCC, USP/EP/JP 적합성",
                 "Grade and monograph edition named", "등급과 공전 판(edition) 명시"),
            ],
            "callout": ("Provisional", "가견적",
                        "No price per kilogram, no MOQ and no supplier name is published here. A quote follows a sample and a "
                        "batch-specific CoA from a dated manufacturer price snapshot, as a provisional PI valid 14 days.",
                        "이 페이지에는 kg당 가격, MOQ, 공급사 실명을 싣지 않습니다. 견적은 샘플과 배치별 CoA를 확인한 뒤, 기준일이 "
                        "있는 제조사 단가표로 유효기간 14일의 가견적 PI로 발급합니다."),
        },
        "flow": {
            "eyebrow": ("How a drum moves", "드럼이 움직이는 순서"),
            "h2": ("Sample first, drum second", "샘플 먼저, 드럼은 그다음"),
            "lead": ("", ""),
            "steps": [
                ("Brief", "과제 접수",
                 "Application, grade, target specification, destination market and the annual volume band.",
                 "용도, 등급, 목표 규격, 수입국, 연간 수량 구간."),
                ("Grade and document check", "등급·서류 점검",
                 "The grade is fixed in writing and the manufacturer's documents are checked against the destination rule.",
                 "등급을 서면으로 고정하고, 제조사 서류를 수입국 기준과 대조합니다."),
                ("Sample", "샘플",
                 "A lab sample with its CoA; the buyer tests it in its own formulation or process before volume is discussed.",
                 "CoA가 붙은 실험실 샘플. 수량을 논하기 전에 바이어가 자기 처방이나 공정에서 시험합니다."),
                ("Provisional PI", "가견적 PI",
                 "Price per kg from a dated snapshot, packaging, Incoterms and lead time — with the grade on the document.",
                 "기준일이 있는 단가표로 kg당 가격, 포장, 인코텀즈, 리드타임을 적고, 서류에 등급을 명시합니다."),
            ],
        },
        "scope": {
            "eyebrow": ("By use", "용도별"),
            "h2": ("The same substance, four different rulebooks.", "같은 물질, 네 개의 다른 규정집."),
            "lead": ("The document emphasis changes with the use. A material that is fine for a cosmetic brief can be unusable "
                     "for a food brief with the very same CoA.",
                     "용도가 바뀌면 서류의 무게중심도 바뀝니다. 화장품 과제에 맞는 원료가 같은 CoA로 식품 과제에는 쓸 수 없는 "
                     "경우가 있습니다."),
            "rows": [
                ("Cosmetic ingredients", "화장품 원료", "safety standards · INCI", "안전기준 · INCI",
                 "Restricted and prohibited lists per market, INCI naming, purity and impurity limits, and a supplier statement "
                 "that the material is intended for cosmetic use.",
                 "수입국별 사용제한·금지 원료 목록, INCI 명칭, 순도·불순물 한도, 그리고 화장품 용도로 공급한다는 제조사 성명."),
                ("Food and food additives", "식품·식품첨가물", "food code · additives", "식품공전 · 첨가물",
                 "A food-grade statement, additive monograph conformity, allergen and GMO statements, and the importer's "
                 "food-import registration.",
                 "식품 등급 성명, 첨가물 공전 적합성, 알레르겐·GMO 성명, 수입사의 수입식품 등록."),
                ("Health-functional ingredients", "건강기능식품 원료", "MFDS · functional raw material", "식약처 · 기능성 원료",
                 "Whether the ingredient is a recognised functional raw material, an individually recognised one, or neither. "
                 "That single answer changes the entire registration route.",
                 "그 원료가 고시형 기능성 원료인지, 개별인정형인지, 아니면 둘 다 아닌지. 이 한 가지 답이 등록 경로 전체를 "
                 "바꿉니다."),
                ("Industrial and technical", "산업용·기술 등급", "purity · performance", "순도 · 성능",
                 "Assay and performance matter more than food-contact statements, but transport classification and any impurity "
                 "limit that affects the process still have to be on the CoA.",
                 "식품접촉 성명보다 함량과 성능이 중요하지만, 운송 분류와 공정에 영향을 주는 불순물 한도는 여전히 CoA에 있어야 "
                 "합니다."),
            ],
        },
        "inquiry": {
            "eyebrow": ("Ingredients inquiry", "원료 소싱 문의"),
            "h2": ("Name the substance, the grade and the use.", "물질명, 등급, 용도를 알려 주십시오."),
            "lead": ("A CAS number and a quantity is a start. A grade, an application and a destination market is a brief the desk "
                     "can actually screen.",
                     "CAS 번호와 수량은 시작입니다. 등급, 용도, 수입국까지 있어야 데스크가 실제로 점검할 수 있는 과제가 됩니다."),
            "cats": [                     ("Cosmetic ingredient", "Cosmetic ingredient", "화장품 원료"),
                     ("Food / food additive", "Food / food additive", "식품·식품첨가물"),
                     ("Health-functional ingredient", "Health-functional ingredient", "건강기능식품 원료"),
                     ("Industrial / technical", "Industrial / technical", "산업용·기술 등급")],
        },
    },

    # ------------------------------------------------------------------ 04
    {
        "slug": "healthcare",
        "ko_slug": "헬스케어",
        "num": "04",
        "name_en": "Health Supplements & Healthcare",
        "name_ko": "건강기능식품 · 헬스케어",
        "status": ("Next — opening", "다음 단계"),
        "status_cls": "status--next",
        "title": ("Health Supplements & Healthcare Sourcing · AIDODO Global Trade",
                  "건강기능식품·헬스케어 소싱 · AIDODO Global Trade"),
        "desc": ("The food track of the AIDODO sourcing desk: health-functional foods and supplements with their own GMP, "
                 "registration and claims rules. Prepared and scheduled to open after the first cosmetics shipment — "
                 "inquiries are accepted now.",
                 "AIDODO 소싱 데스크의 식품 트랙. 건강기능식품과 서플리먼트의 GMP, 등록, 표방 규정. 첫 화장품 선적 이후 개시 "
                 "예정이며 지금 문의를 접수합니다."),
        "eyebrow": ("Vertical 04 · Health Supplements & Healthcare", "업종 04 · 건강기능식품 · 헬스케어"),
        "h1": ("A food track, not an extension of skincare.", "스킨케어의 연장이 아니라, 별도의 식품 트랙입니다."),
        "sub": ("Health-functional foods and supplements are regulated as food, with their own registration, their own claims "
                "rules and their own document set. The desk opens this vertical after the first cosmetics shipment closes, with "
                "its own manufacturers and its own buyers. Inquiries are accepted now; a quote still needs a confirmed "
                "manufacturer snapshot.",
                "건강기능식품과 서플리먼트는 식품으로 규제되며, 별도의 등록, 별도의 표방 규정, 별도의 서류 세트를 가집니다. 이 "
                "업종은 첫 화장품 선적이 마무리된 뒤 전용 제조사와 전용 바이어로 엽니다. 문의는 지금 접수하고, 견적은 여전히 "
                "제조사 확정 단가표가 있어야 가능합니다."),
        "note": ("This vertical is prepared, not open. The status is stated on purpose: no supplier, price or MOQ is published, "
                 "and no delivery date is promised before a manufacturer confirms one.",
                 "이 업종은 준비 단계이며 아직 열리지 않았습니다. 상태를 분명히 적는 이유는, 공급사·가격·MOQ를 싣지 않고 "
                 "제조사가 확인하기 전에 납기를 약속하지 않기 위해서입니다."),
        "cta1": ("Register an inquiry", "문의 접수하기"),
        "cta2": ("What we will check", "점검 예정 항목"),
        "cta2_href": "#verify",
        "board": [
            ("Status", "상태", "Next — opening", "다음 단계",
             "after the first cosmetics shipment", "화장품 첫 선적 이후"),
            ("Track", "트랙", "Food, not cosmetics", "화장품이 아닌 식품",
             "own registration", "별도 등록"),
            ("Documents", "서류", "CFS · GMP · HACCP · CoA", "CFS · GMP · HACCP · CoA",
             "plus ingredient specification", "원료 규격 포함"),
            ("Claims", "표방", "Per-market rules", "시장별 규정",
             "disease claims prohibited", "질병 표방 금지"),
        ],
        "verify": {
            "eyebrow": ("Where a supplement inquiry actually stops", "서플리먼트 문의가 실제로 멈추는 지점"),
            "h2": ("Most inquiries stop at the ingredient, not at the price.",
                   "대부분의 문의는 가격이 아니라 원료에서 멈춥니다."),
            "lead": ("Whether the ingredient may be sold at all in the destination, and under which claim, decides everything that "
                     "follows — formula, label, registration and price. The desk screens that first.",
                     "그 원료가 수입국에서 판매될 수 있는지, 어떤 표방이 가능한지가 이후의 모든 것 — 처방, 라벨, 등록, 가격 — 을 "
                     "결정합니다. 데스크는 그것을 먼저 확인합니다."),
            "specs": [
                ("Ingredient", "원료",
                 "Is the ingredient allowed at all?", "그 원료가 허용되는가",
                 "In Korea: a recognised functional raw material, an individually recognised one, or neither. In the US: a dietary "
                 "ingredient, an NDI, or a drug. In the EU: a permitted substance, a novel food, or not. This answer decides "
                 "whether a product can exist in that market.",
                 "국내에서는 고시형 기능성 원료, 개별인정형, 또는 둘 다 아님. 미국에서는 디어터리 성분, NDI, 또는 의약품. EU에서는 "
                 "허용 물질, 신소재 식품, 또는 불가. 이 답이 그 시장에 제품이 존재할 수 있는지를 결정합니다.",
                 ["Functional raw material", "NDI", "Novel food"]),
                ("Manufacturing", "제조",
                 "GMP and HACCP at the actual site", "실제 사이트의 GMP·HACCP",
                 "Health-functional food GMP at the manufacturing site, HACCP where food safety applies, facility registration for "
                 "the US route, and an audit report that names the line rather than the group.",
                 "제조 사이트의 건강기능식품 GMP, 식품안전이 적용되는 곳의 HACCP, 미국 경로의 시설 등록, 그리고 그룹이 아니라 "
                 "라인을 특정하는 심사 보고서.",
                 ["GMP", "HACCP", "Facility registration"]),
                ("Registration", "등록",
                 "Who registers what, in which country", "누가 어느 나라에 무엇을 등록하는가",
                 "Korea: importer registration, product-level import declaration and business registration. US: facility "
                 "registration plus FSVP on the importer. EU: member-state notification. Japan: notification for foods with "
                 "function claims. Each market has a different holder.",
                 "국내: 수입식품 판매업 등록, 제품별 수입 신고, 영업 등록. 미국: 시설 등록과 수입자 책임(FSVP). EU: 회원국별 "
                 "통보. 일본: 기능성 표시 식품 신고. 시장마다 명의자가 다릅니다.",
                 ["Import declaration", "FSVP", "Notification"]),
                ("Claims", "표방",
                 "The sentence that changes the product class", "제품 분류를 바꾸는 문장",
                 "A structure/function sentence, a recognised functional claim and a disease claim are three different legal "
                 "objects. The intended label is screened against the destination's claim rules before a formula is developed "
                 "around it.",
                 "구조·기능 표방, 인정된 기능성 표방, 질병 표방은 서로 다른 법적 대상입니다. 처방을 개발하기 전에 의도한 라벨을 "
                 "수입국 표방 규정과 대조합니다.",
                 ["Labelling", "Structure/function", "Disease claim"]),
                ("Documents", "서류",
                 "The pack a food authority expects", "식품 당국이 기대하는 서류",
                 "CFS, GMP and HACCP certificates, batch CoA, ingredient specification, nutrition analysis, allergen statement and "
                 "shelf-life data. A missing allergen statement stops a container faster than a price difference.",
                 "CFS, GMP·HACCP 인증서, 배치 CoA, 원료 규격, 영양 성분 분석, 알레르겐 성명, 유통기한 자료. 알레르겐 성명이 "
                 "빠지면 가격 차이보다 빨리 컨테이너가 멈춥니다.",
                 ["CFS", "CoA", "Nutrition", "Allergen"]),
                ("Logistics", "물류",
                 "Temperature, moisture, shelf life", "온도, 습도, 유통기한",
                 "Supplements travel badly: heat and humidity degrade actives, and a short shelf life consumes the buyer's sell-by "
                 "window. Storage condition, packaging barrier and remaining shelf life at arrival are quoted as terms, not as "
                 "hopes.",
                 "서플리먼트는 운송에 약합니다. 열과 습도가 유효 성분을 떨어뜨리고, 짧은 유통기한은 바이어의 판매 기간을 "
                 "먹어버립니다. 보관 조건, 포장 차단성, 도착 시 잔여 유통기한을 희망이 아니라 조건으로 적습니다.",
                 ["Storage temp.", "Moisture", "Shelf life"]),
            ],
        },
        "docs": {
            "eyebrow": ("Document pack", "서류 세트"),
            "h2": ("The pack for a food-track shipment", "식품 트랙 선적의 서류 세트"),
            "lead": ("These are the documents checked once this vertical opens. They are listed now so that a buyer can see what "
                     "the first reply will ask for.",
                     "이 업종이 열리면 확인할 서류입니다. 첫 회신이 무엇을 요구할지 미리 볼 수 있도록 지금 적어 둡니다."),
            "rows": [
                ("CFS — Certificate of Free Sale", "CFS — 자유판매증명", "MFDS / authority", "식약처",
                 "Legal sale in Korea", "한국에서 적법한 판매",
                 "Product and manufacturer match the PI", "제품·제조사가 PI와 일치하는지"),
                ("GMP certificate", "GMP 인증서", "MFDS / certification body", "식약처·인증기관",
                 "The site meets health-functional food GMP", "사이트가 건강기능식품 GMP를 충족한다는 것",
                 "Site and product scope, validity", "사이트·제품 범위, 유효기간"),
                ("HACCP certificate", "HACCP 인증서", "Certification body", "인증기관",
                 "Food-safety control at the line", "라인의 식품안전 관리",
                 "Line scope, audit date", "라인 범위, 심사일"),
                ("Batch CoA", "배치 CoA", "Manufacturer QC", "제조사 품질팀",
                 "This lot against specification", "이 로트의 규격 적합",
                 "Functional marker content, not just appearance", "외관만이 아니라 기능성 지표 성분 함량"),
                ("Ingredient specification", "원료 규격서", "Manufacturer", "제조사",
                 "What the actives are and their limits", "유효 성분과 그 한도",
                 "Recognised or individually recognised status in the destination", "수입국에서 고시형·개별인정형 여부"),
                ("Nutrition and allergen analysis", "영양·알레르겐 분석", "Third-party lab", "제3자 시험기관",
                 "The numbers printed on the label", "라벨에 찍히는 숫자",
                 "Per serving and per 100 g, method stated", "1회 제공량·100g 기준, 시험법 명시"),
                ("Shelf-life / stability data", "유통기한·안정성 자료", "Manufacturer / lab", "제조사·시험기관",
                 "The expiry date on the box", "박스에 찍히는 유통기한",
                 "Real-time vs accelerated; remaining life at arrival", "실시간·가속 구분, 도착 시 잔여 기한"),
            ],
            "callout": ("Prepared", "준비 단계",
                        "This vertical is not open yet. No supplier, no price and no MOQ is published, and no launch date is "
                        "promised. When it opens, it opens on a confirmed manufacturer snapshot and a document pack that has "
                        "passed the screening above.",
                        "이 업종은 아직 열리지 않았습니다. 공급사, 가격, MOQ를 싣지 않고 개시일도 약속하지 않습니다. 열릴 때는 "
                        "제조사 확정 단가표와 위 점검을 통과한 서류 세트를 기준으로 엽니다."),
        },
        "flow": {
            "eyebrow": ("How it will run", "운영 예정 순서"),
            "h2": ("Register now, quote when it opens", "지금 접수하고, 열리면 견적합니다"),
            "lead": ("", ""),
            "steps": [
                ("Register the inquiry", "문의 접수",
                 "Ingredient, function, destination and volume band. A reference product helps; the intended claim sentence "
                 "helps more.",
                 "원료, 기능, 수입국, 수량 구간. 참고 제품도 도움이 되지만, 의도한 표방 문장이 더 도움이 됩니다."),
                ("Eligibility check", "적격성 점검",
                 "Whether the ingredient and the claim are possible in that market — before a manufacturer is approached.",
                 "제조사에 접근하기 전에, 그 원료와 표방이 해당 시장에서 가능한지 확인합니다."),
                ("Manufacturer screen", "제조사 스크리닝",
                 "GMP and HACCP scope, export experience for the category, and the document pack.",
                 "GMP·HACCP 범위, 해당 카테고리 수출 경험, 서류 세트를 확인합니다."),
                ("Quote when open", "개시 후 견적",
                 "A provisional PI from a dated snapshot, with the claim and the grade written on it.",
                 "기준일이 있는 단가표로 가견적 PI를 발급하고, 표방과 등급을 서류에 적습니다."),
            ],
        },
        "scope": {
            "eyebrow": ("Markets", "시장"),
            "h2": ("Five markets, five different doors.", "다섯 시장, 다섯 개의 다른 문."),
            "lead": ("Screening notes, not legal advice. The importer's registration agent holds the final word in each market.",
                     "점검용 메모이며 법률 자문이 아닙니다. 각 시장의 최종 판단은 수입사의 등록 대행사에 있습니다."),
            "rows": [
                ("Korea", "대한민국", "MFDS", "식약처",
                 "Import business registration, product-level import declaration, functional raw material status, and labelling "
                 "review under the food labelling and advertising act.",
                 "수입식품 판매업 등록, 제품별 수입 신고, 기능성 원료 해당 여부, 식품 등의 표시·광고법에 따른 라벨 검토."),
                ("United States", "미국", "FDA · DSHEA", "FDA · DSHEA",
                 "The dietary supplement route under DSHEA: facility registration, NDI consideration for a new ingredient, a "
                 "structure/function notification, and FSVP responsibility on the importer.",
                 "DSHEA에 따른 디어터리 서플리먼트 경로. 시설 등록, 신규 원료의 NDI 검토, 구조·기능 표방 통보, 수입자의 FSVP "
                 "책임."),
                ("European Union", "유럽연합", "2002/46/EC · novel food", "2002/46/EC · 신소재 식품",
                 "Food supplement rules sit on a common directive with member-state implementation; novel foods need "
                 "authorisation, and claims fall under the health-claims regulation.",
                 "식품 보충제 규정은 공통 지침과 회원국 시행이 겹쳐 있고, 신소재 식품은 승인이 필요하며, 표방은 건강강조표시 "
                 "규정의 적용을 받습니다."),
                ("Japan", "일본", "Foods with function claims", "기능성 표시 식품",
                 "Foods with function claims require notification with scientific evidence to the Consumer Affairs Agency, and the "
                 "importer needs a Japanese entity.",
                 "기능성 표시 식품은 소비자청에 과학적 근거를 붙여 신고해야 하고, 수입자에게 일본 내 법인이 있어야 합니다."),
                ("ASEAN", "아세안", "national food authorities", "국가별 식품 당국",
                 "Product registration per country, local-language labelling and, in several markets, a local responsible importer.",
                 "국가별 제품 등록, 현지어 라벨, 여러 시장에서 현지 책임 수입자."),
            ],
        },
        "inquiry": {
            "eyebrow": ("Healthcare inquiry · pre-open", "헬스케어 문의 · 개시 전"),
            "h2": ("Register the inquiry now; the quote comes when the vertical opens.",
                   "지금 문의를 남겨 주십시오. 견적은 업종이 열릴 때 나옵니다."),
            "lead": ("This vertical is prepared but not open. An inquiry is logged now so that the first manufacturer screen starts "
                     "with a real requirement rather than a brochure.",
                     "이 업종은 준비 중이며 아직 열리지 않았습니다. 지금 문의를 남겨 두면 첫 제조사 스크리닝이 소개서가 아니라 "
                     "실제 요구에서 시작됩니다."),
            "cats": [                     ("Health-functional food", "Health-functional food", "건강기능식품"),
                     ("Dietary supplement (US)", "Dietary supplement (US)", "미국 디어터리 서플리먼트"),
                     ("Functional food / beverage", "Functional food / beverage", "기능성 식품·음료"),
                     ("Medical device / other", "Medical device / other", "의료기기·기타")],
        },
    },

    # ------------------------------------------------------------------ 05
    {
        "slug": "logistics",
        "ko_slug": "물류",
        "num": "05",
        "name_en": "Export Logistics & Customs",
        "name_ko": "수출입 물류 · 통관",
        "status": ("Inquiry open", "문의 접수"),
        "status_cls": "",
        "title": ("Export Logistics & Customs Document Check · AIDODO Global Trade",
                  "수출입 물류·통관 서류 검증 · AIDODO Global Trade"),
        "desc": ("Export logistics desk for shippers in Korea and partner markets: commercial invoice, packing list, HS code and certificate "
                 "of origin checked against the booking before the file reaches a forwarder, then ocean FCL, LCL and "
                 "air freight compared across three to five partner forwarders on one all-in basis.",
                 "한국과 제휴 시장 화주를 위한 수출 물류 데스크. 상업송장·패킹리스트·HS코드·원산지증명을 포워더에 넘기기 전에 부킹과 "
                 "대조하고, 제휴 포워더 3~5곳의 해상 FCL·LCL·항공 운임을 같은 올인 기준으로 비교합니다."),
        "eyebrow": ("Vertical 05 · Export Logistics & Customs", "업종 05 · 수출입 물류 · 통관"),
        "h1": ("The forwarder quotes exactly what you send it. Fix the file first.",
               "포워더는 받은 서류 그대로 견적합니다. 서류를 먼저 바로잡으십시오."),
        "sub": ("A freight rate takes an hour to obtain. What costs a week is a commercial invoice whose lines do not add "
                "up, an HS code that differs between the invoice and the origin certificate, or an FTA form issued on the "
                "wrong template. This desk checks the export file against the booking before an RFQ leaves, then puts one "
                "normalised RFQ in front of three to five partner forwarders — verified Korean forwarders first — and returns a single table: same "
                "Incoterm, same all-in scope, same quote date. <b>No freight rate is published here</b> — a rate holds "
                "only for the lane, the mode and the date it was quoted for.",
                "운임 한 건은 한 시간이면 받습니다. 한 주를 잃는 것은 줄이 맞지 않는 상업송장, 인보이스와 원산지증명에서 "
                "서로 다른 HS코드, 서식이 틀린 FTA 원산지증명입니다. 이 데스크는 RFQ가 나가기 전에 수출 서류를 부킹과 "
                "대조하고, 같은 기준으로 정리한 하나의 RFQ를 제휴 포워더 3~5곳(한국 검증 업체 명단 우선)에 보내 하나의 표로 돌려드립니다. "
                "인코텀즈도, 올인 범위도, 견적 기준일도 같습니다. <b>운임은 이 페이지에 싣지 않습니다.</b> 운임은 그 "
                "레인과 모드, 견적일 안에서만 유효합니다."),
        "note": ("This desk is not a licensed customs broker and not a freight forwarder: it does not clear "
                 "customs, issue a bill of lading or carry cargo. The forwarder and the broker of record do that. What "
                 "happens here is the file check before the RFQ and the written comparison after it.",
                 "이 데스크는 관세사가 아니고 포워더도 아닙니다. 통관을 대신하지 않고, 선하증권을 발급하지 않으며, 화물을 "
                 "운송하지 않습니다. 그것은 포워더와 신고 대리인이 합니다. 이 데스크가 하는 일은 RFQ 이전의 서류 점검과 "
                 "그 뒤의 서면 비교입니다."),
        "cta1": ("Send an export file for a check", "수출 서류 점검 요청"),
        "cta2": ("How freight is compared", "운임 비교 방식"),
        "cta2_href": "#rates",
        "board": [
            ("File check", "서류 점검", "C/I · P/L · HS · CO", "상업송장·패킹리스트·HS·원산지",
             "before the RFQ", "RFQ 이전"),
            ("Rate basis", "운임 기준", "All-in · dated", "올인 · 기준일",
             "FCL · LCL · air", "FCL · LCL · 항공"),
            ("Partners", "제휴 포워더", "3–5 houses", "3~5곳",
             "Korean, screened", "국내 · 검증"),
            ("Linked cargo", "연계 화물", "Cosmetics · parts · ingredients", "화장품 · 부품 · 원료",
             "from this desk", "이 데스크 3개 업종"),
        ],
        "verify": {
            "eyebrow": ("What stops a shipment after the rate is agreed",
                        "운임을 정한 뒤에 선적을 막는 것"),
            "h2": ("Six checks. None of them is the freight rate.",
                   "여섯 가지 점검. 그중에 운임은 없습니다."),
            "lead": ("A booked rate is not a cleared shipment. These are the things a forwarder, a broker or a "
                     "destination authority asks for after the container is already on the books — checked here before "
                     "the RFQ goes out, so the quote is answered once.",
                     "부킹된 운임은 통관된 선적이 아닙니다. 컨테이너가 이미 부킹된 뒤에 포워더·관세사·수입국 당국이 "
                     "요구하는 항목입니다. RFQ가 나가기 전에 여기서 확인하므로, 견적은 한 번에 끝납니다."),
            "specs": [
                ("Value", "금액",
                 "The invoice and the customs value it builds",
                 "상업송장과 그것이 만드는 과세가격",
                 "Incoterms 2020 term, currency, unit price basis (per kg, per piece, per carton) and whether freight and "
                 "insurance sit inside the price. A single lump sum at the bottom of the invoice is not a customs value; "
                 "it is a question that arrives after the cargo does.",
                 "인코텀즈 2020 조건, 통화, 단가 기준(kg당·개당·카톤당), 그리고 운임·보험이 가격에 포함되어 있는지. "
                 "인보이스 맨 아래의 총액 한 줄은 과세가격이 아니라, 화물이 도착한 뒤에 오는 질문입니다.",
                 ["Incoterms 2020", "Currency", "Unit basis"]),
                ("Classification", "분류",
                 "One HS code across four documents",
                 "네 서류에 같은 HS코드",
                 "The six-digit heading is international, Korea declares ten digits, and the code has to be identical on "
                 "the invoice, the packing list, the origin certificate and the export declaration. The code decides duty, "
                 "FTA eligibility and, for some products, whether an import permit is needed at all.",
                 "6단위 호는 국제 공통이고 한국은 10단위로 신고합니다. 그 코드가 상업송장·패킹리스트·원산지증명·수출신고서 "
                 "네 곳에서 같아야 합니다. 코드가 관세율과 FTA 적용 여부, 그리고 품목에 따라 수입 허가 필요 여부까지 "
                 "결정합니다.",
                 ["HS 6", "HS 10 (KR)", "Duty", "Permit"]),
                ("Origin", "원산지",
                 "The right certificate, not merely a certificate",
                 "아무 증명서가 아니라 맞는 증명서",
                 "General or simplified certificate of origin, or the specific FTA form for the agreement being claimed — "
                 "KORUS, EU, RCEP, ASEAN. The product-specific rule has to be met, the HS code on the form has to match "
                 "the invoice, and the issuing body has to be one the destination accepts.",
                 "일반·간이 원산지증명이거나, 적용하려는 협정의 전용 서식입니다. KORUS, EU, RCEP, 아세안. 품목별 원산지 "
                 "결정기준을 충족해야 하고, 증명서의 HS코드가 인보이스와 같아야 하며, 발급기관이 수입국이 인정하는 곳이어야 "
                 "합니다.",
                 ["CO", "FTA form", "RCEP", "PSR"]),
                ("Dimensions", "치수·중량",
                 "CBM and chargeable weight decide the price",
                 "CBM과 청구 중량이 운임을 정한다",
                 "LCL is charged per W/M — one cubic metre or one tonne, whichever is greater — so the packing list's carton "
                 "dimensions are not a detail, they are the freight. Air freight is charged on the greater of actual and "
                 "volumetric weight, and cosmetic cartons are usually light and bulky.",
                 "LCL은 W/M 기준, 즉 1CBM과 1톤 중 큰 쪽으로 과금됩니다. 그래서 패킹리스트의 카톤 치수는 세부 사항이 "
                 "아니라 운임 자체입니다. 항공은 실중량과 용적 중량 중 큰 쪽으로 과금되고, 화장품 카톤은 대개 가볍고 "
                 "부피가 큽니다.",
                 ["CBM", "W/M", "Volumetric"]),
                ("Carriage", "운송 계약",
                 "Who holds the B/L, and who pays the freight",
                 "B/L을 누가 쥐고, 운임을 누가 내는가",
                 "House or master bill, consignee and notify party, and whether freight is prepaid or collect — which has "
                 "to follow the Incoterm, not the habit of the last shipment. Under FOB the buyer pays freight; an invoice "
                 "that quietly builds it in is a dispute waiting at destination.",
                 "하우스·마스터 선하증권, 수하인과 통지처, 운임 선불·후불 여부입니다. 이는 지난 선적의 관행이 아니라 "
                 "인코텀즈를 따라야 합니다. FOB에서는 바이어가 운임을 부담합니다. 인보이스에 그것을 슬며시 넣으면 "
                 "도착지에서 분쟁이 됩니다.",
                 ["HBL / MBL", "Consignee", "Prepaid / collect"]),
                ("Restriction", "규제 물품",
                 "Dangerous goods and destination documents",
                 "위험물과 수입국 서류",
                 "SDS section 14, UN number and packing instruction for anything flammable, pressurised or battery-powered "
                 "— alcohol-based cosmetics and aerosols included. Air has its own rules and its own surcharge. The "
                 "destination side is checked at the same time: CPNP or MoCRA for cosmetics, an import declaration for "
                 "food, local-language labelling.",
                 "인화성·가압·배터리 품목의 SDS 14항, UN 번호, 포장 지침입니다. 알코올 기반 화장품과 에어로졸도 "
                 "포함됩니다. 항공은 규정도 할증도 따로 있습니다. 수입국 쪽도 함께 봅니다. 화장품의 CPNP·MoCRA, "
                 "식품의 수입신고, 현지어 라벨입니다.",
                 ["MSDS §14", "UN / PI", "CPNP · MoCRA", "Label"]),
            ],
        },
        "docs": {
            "eyebrow": ("Export file", "수출 서류"),
            "h2": ("The eight documents that travel with the cargo", "화물과 함께 가는 여덟 가지 서류"),
            "lead": ("Each one is issued by someone else, and each one can be right while the set is wrong. The desk checks "
                     "them as a set, against the booking.",
                     "각 서류는 발급 주체가 다르고, 각각 맞아도 세트로는 틀릴 수 있습니다. 데스크는 부킹과 대조해 세트로 "
                     "점검합니다."),
            "rows": [
                ("Commercial invoice", "상업송장", "Shipper", "화주",
                 "Value and the terms of sale", "금액과 매매 조건",
                 "Incoterms term, currency, unit basis, per-line HS code, and that the lines add up to the total",
                 "인코텀즈 조건, 통화, 단가 기준, 줄별 HS코드, 그리고 줄의 합이 총액과 맞는지"),
                ("Packing list", "패킹리스트", "Shipper", "화주",
                 "What physically ships", "실제로 실리는 것",
                 "Carton count, dimensions, gross and net weight, CBM — and whether that CBM matches the booking",
                 "카톤 수, 치수, 총중량·순중량, CBM, 그리고 그 CBM이 부킹과 맞는지"),
                ("HS code and export declaration", "HS코드·수출신고", "Shipper / broker", "화주·관세사",
                 "Duty, regulation and that the goods left legally", "관세율·규제, 그리고 적법하게 나갔는지",
                 "Same ten-digit code on invoice, declaration and origin certificate; declared value equals the invoice",
                 "인보이스·수출신고·원산지증명의 10단위 코드 일치, 신고가액과 인보이스 금액의 일치"),
                ("Certificate of origin", "원산지증명", "Chamber / KITA / aT", "상공회의소·무역협회·aT",
                 "Origin, and a preferential rate if claimed", "원산지, 그리고 특혜 적용 시 그 근거",
                 "The form matches the agreement claimed, the HS code matches the invoice, the issuer is accepted at destination",
                 "적용 협정과 서식의 일치, 인보이스와의 HS코드 일치, 수입국이 인정하는 발급기관인지"),
                ("Bill of lading or air waybill", "선하증권·항공운송장", "Carrier / forwarder", "선사·포워더",
                 "The contract of carriage and title", "운송 계약과 권리증서",
                 "HBL against MBL, consignee and notify party, freight prepaid or collect as the Incoterm requires",
                 "HBL·MBL 구분, 수하인·통지처, 인코텀즈에 맞는 운임 선불·후불"),
                ("Insurance certificate", "보험증권", "Insurer", "보험사",
                 "Cover, and who holds it", "보험 범위와 보험 권리자",
                 "Under CIF the shipper insures at 110% of the invoice value; under FOB the buyer does, and the file says so",
                 "CIF면 화주가 인보이스 금액의 110%로 보험에 들고, FOB면 바이어가 들며, 서류에 그 사실이 적혀 있는지"),
                ("MSDS / DG declaration", "MSDS·위험물 신고", "Manufacturer", "제조사",
                 "Transport classification", "운송 분류",
                 "Section 14, UN number, packing instruction, and whether air accepts it at all",
                 "14항, UN 번호, 포장 지침, 그리고 항공 운송이 가능한 품목인지"),
                ("Destination import documents", "수입국 서류", "Importer / broker", "수입자·현지 대행사",
                 "Market access at the other end", "도착지 시장 접근",
                 "Registration (CPNP, MoCRA, food import), permit, local-language label — listed before the booking, not after",
                 "등록(CPNP·MoCRA·식품 수입신고), 허가, 현지어 라벨. 부킹 전에 목록화되어 있는지"),
            ],
            "callout": ("Quoted, not listed", "게시하지 않고 견적",
                        "No freight rate, no transit time and no clearance promise is published on this page. Rates are "
                        "written quotes with a lane, a mode, an all-in scope and a date; anything older than the quote's "
                        "own validity is re-quoted rather than repeated.",
                        "이 페이지에는 운임, 리드타임, 통관 보장을 싣지 않습니다. 운임은 레인·모드·올인 범위·기준일이 있는 "
                        "서면 견적이며, 견적 자체의 유효기간이 지나면 그대로 옮기지 않고 다시 받습니다."),
        },
        "rates": {
            "eyebrow": ("Partner forwarders · how freight is compared", "제휴 포워더 · 운임 비교 방식"),
            "h2": ("Three to five quotes are comparable only when they contain the same lines.",
                   "3~5곳의 견적은 같은 항목을 담고 있을 때만 비교할 수 있습니다."),
            "lead": ("Every forwarder quotes a little differently: one folds the terminal handling into the ocean freight, "
                     "one leaves the document fee out, one quotes port-to-port while the other quotes door-to-door. Before "
                     "anything is compared, the scope is normalised to the lines below, each with its own date. The partner "
                     "houses are Korean small and mid-sized forwarders that take LCL and air cargo for cosmetics, "
                     "ingredients and semiconductor parts — three to five are being contracted now, and a lane appears in a "
                     "comparison only after that house has confirmed it in writing.",
                     "포워더마다 견적을 담는 방식이 조금씩 다릅니다. 어떤 곳은 터미널 비용을 해상운임에 넣고, 어떤 곳은 "
                     "서류비를 빼고, 어떤 곳은 port-to-port, 다른 곳은 door-to-door로 견적합니다. 비교 전에 아래 항목으로 "
                     "범위를 맞추고, 항목마다 기준일을 붙입니다. 제휴 대상은 화장품·원료·반도체 부품의 LCL과 항공을 "
                     "취급하는 국내 중소·중견 포워더이며, 지금 3~5곳과 제휴를 진행하고 있습니다. 레인은 그 포워더가 "
                     "서면으로 확인한 뒤에만 비교표에 올라갑니다."),
            "cols": (("What is compared", "비교 항목"), ("Ocean FCL", "해상 FCL"),
                     ("Ocean LCL", "해상 LCL"), ("Air freight", "항공")),
            "rows": [
                (("Quote unit", "견적 단위"),
                 ("per 20GP or 40HQ container", "20GP·40HQ 컨테이너당"),
                 ("per W/M (1 CBM or 1,000 kg)", "W/M 기준(1CBM 또는 1톤)"),
                 ("per chargeable kg", "청구 중량 kg당")),
                (("Freight line", "기준 운임"),
                 ("ocean freight, per container", "해상운임, 컨테이너당"),
                 ("ocean freight, per W/M", "해상운임, W/M당"),
                 ("air freight, per kg", "항공운임, kg당")),
                (("Origin charges", "출발지 비용"),
                 ("THC, document fee, seal, VGM", "THC·서류비·씰·VGM"),
                 ("CFS, THC, document fee", "CFS·THC·서류비"),
                 ("terminal, screening, AWB fee", "터미널·스크리닝·AWB 비용")),
                (("Destination charges", "도착지 비용"),
                 ("THC, delivery order, demurrage", "THC·D/O·체선료"),
                 ("CFS, delivery order, storage", "CFS·D/O·보관료"),
                 ("handling, storage, customs", "핸들링·보관·통관")),
                (("Transit time", "리드타임"),
                 ("port-to-port and door-to-door, in days", "port-to-port·door-to-door, 일수"),
                 ("with CFS cut-off, in days", "CFS 마감 포함, 일수"),
                 ("airport-to-airport and door-to-door", "공항 간·door-to-door")),
                (("Cut-off and free time", "마감·무료 기간"),
                 ("port cut-off, demurrage and detention days", "반입 마감, 체선·체화 무료일"),
                 ("CFS cut-off, destination storage days", "CFS 마감, 도착지 보관 무료일"),
                 ("flight cut-off, time on hand", "편 마감, 보관 시간")),
                (("Scope stated", "범위 표기"),
                 ("included and excluded, line by line", "포함·별도 항목 구분"),
                 ("included and excluded, line by line", "포함·별도 항목 구분"),
                 ("included and excluded, line by line", "포함·별도 항목 구분")),
                (("Validity", "유효기간"),
                 ("quote date and validity, in writing", "견적일과 유효기간, 서면"),
                 ("quote date and validity, in writing", "견적일과 유효기간, 서면"),
                 ("quote date and validity, in writing", "견적일과 유효기간, 서면")),
            ],
            "note": ("Same lines, one date", "같은 항목, 한 기준일",
                     "What the shipper gets back is one table with the same lines in the same order, the differences named, "
                     "and the quote date on every column. The shipper books directly with the forwarder it chooses; the "
                     "desk is paid an introduction fee by the forwarder, disclosed before the RFQ is sent, and never takes "
                     "a spread on the freight.",
                     "화주가 돌려받는 것은 같은 항목이 같은 순서로 놓인 하나의 표, 차이가 표시된 항목, 그리고 열마다 붙은 "
                     "견적일입니다. 부킹은 화주가 고른 포워더와 직접 합니다. 데스크는 포워더로부터 소개 수수료를 받고, 그 "
                     "사실은 RFQ를 보내기 전에 밝히며, 운임에 마진을 얹지 않습니다."),
        },
        "flow": {
            "eyebrow": ("How a shipment is prepared", "선적이 준비되는 순서"),
            "h2": ("From the export file to a booked container", "수출 서류에서 부킹된 컨테이너까지"),
            "lead": ("", ""),
            "steps": [
                ("The file comes in", "서류 접수",
                 "Invoice, packing list, HS code, origin certificate where one is needed, SDS if the cargo is regulated, "
                 "and the booking request: lane, mode, cargo-ready date, weight and CBM, Incoterm.",
                 "인보이스, 패킹리스트, HS코드, 필요한 경우 원산지증명과 규제 품목의 SDS, 그리고 부킹 요청입니다. "
                 "레인, 모드, 화물 준비일, 중량·CBM, 인코텀즈."),
                ("Checked against the booking", "부킹과 대조",
                 "Value, code, origin, dimensions and documents are cross-checked as a set; what is missing or "
                 "inconsistent is listed back in writing, with the document that has to change.",
                 "금액·코드·원산지·치수·서류를 세트로 대조합니다. 빠졌거나 서로 맞지 않는 항목은 어느 서류를 고쳐야 "
                 "하는지와 함께 서면으로 돌려드립니다."),
                ("One normalised RFQ", "표준 RFQ 하나",
                 "The same scope goes to three to five partner forwarders on the same day, with the same lane, weight, "
                 "CBM and Incoterm — so the answers can be compared at all.",
                 "같은 범위를 같은 날 제휴 포워더 3~5곳에 보냅니다. 레인, 중량, CBM, 인코텀즈가 같아야 답을 비교할 수 "
                 "있습니다."),
                ("One comparison table", "비교표 하나",
                 "All-in cost, transit time, cut-off, free time and validity per forwarder, with the differences that "
                 "survive normalisation named rather than hidden in a total.",
                 "포워더별 올인 비용, 리드타임, 마감, 무료 기간, 유효기간입니다. 범위를 맞춰도 남는 차이는 총액에 "
                 "묻지 않고 항목으로 적습니다."),
                ("The shipper books", "화주가 부킹",
                 "The contract is between the shipper and the forwarder it chooses. The desk stays for the document "
                 "follow-up and the second shipment, and is paid by the forwarder, not by a margin on the freight.",
                 "계약은 화주와 화주가 고른 포워더 사이에 있습니다. 데스크는 서류 후속과 두 번째 선적까지 함께하고, "
                 "운임 마진이 아니라 포워더로부터 보수를 받습니다."),
            ],
        },
        "scope": {
            "eyebrow": ("Scope", "취급 범위"),
            "h2": ("What this desk takes on", "이 데스크가 맡는 것"),
            "lead": ("Small and mid-sized export cargo, in the three product lines the desk already sources — plus the "
                     "documents that go with them.",
                     "데스크가 이미 소싱하는 세 제품군의 중소 규모 수출 화물, 그리고 그 화물에 붙는 서류입니다."),
            "rows": [
                ("Ocean FCL", "해상 FCL", "20GP · 40HQ", "20GP · 40HQ",
                 "Full containers of cosmetics cartons, ingredient drums and palletised parts, loaded at Busan or "
                 "Incheon. The file check matters most here: one wrong HS code on a 40HQ is a hold on the whole box.",
                 "화장품 카톤, 원료 드럼, 팔레트 부품의 컨테이너 화물입니다. 부산·인천에서 선적합니다. 이 규모에서 서류 "
                 "점검이 가장 중요합니다. 40HQ 한 대의 HS코드 하나가 컨테이너 전체를 세웁니다."),
                ("Ocean LCL", "해상 LCL", "1–8 CBM", "1~8 CBM",
                 "Consolidated lots charged per W/M, with a CFS cut-off that is earlier than the port cut-off. Cosmetic "
                 "cartons are bulky for their weight, so the CBM is usually the number that decides the price.",
                 "W/M 기준으로 과금되는 혼재 화물이고, CFS 마감이 항만 마감보다 이릅니다. 화장품 카톤은 중량에 비해 "
                 "부피가 커서 보통 CBM이 가격을 결정합니다."),
                ("Air freight", "항공", "45 kg+", "45kg 이상",
                 "Semiconductor samples, spare parts and small ingredient lots where the date matters more than the rate. "
                 "Charged on the greater of actual and volumetric weight, with DG rules if the cargo needs them.",
                 "반도체 샘플, 예비품, 소량 원료처럼 운임보다 날짜가 중요한 화물입니다. 실중량과 용적 중량 중 큰 쪽으로 "
                 "과금하고, 해당되면 위험물 규정이 붙습니다."),
                ("Documents and regulated cargo", "서류·규제 화물", "DG · temperature", "위험물 · 온도",
                 "Alcohol-based cosmetics, aerosols, lithium batteries, and anything that needs a temperature range or a "
                 "destination registration before it can move. The classification is settled before a rate is requested.",
                 "알코올 기반 화장품, 에어로졸, 리튬 배터리, 그리고 온도 관리나 수입국 등록이 선행되어야 하는 품목입니다. "
                 "운임을 요청하기 전에 분류를 확정합니다."),
                ("Linked shipments", "연계 선적", "cosmetics · parts · ingredients", "화장품 · 부품 · 원료",
                 "An export from another vertical of this desk arrives with its document check already done — the "
                 "cosmetics CPNP route, the semiconductor drawing revision, the ingredient grade — so the freight "
                 "conversation starts from a file that is already consistent.",
                 "이 데스크의 다른 업종 전용관에서 나온 수출 건은 서류 점검이 이미 끝난 상태로 옵니다. 화장품 CPNP 경로, "
                 "반도체 도면 리비전, 원료 등급입니다. 그래서 운임 협의가 이미 일관된 파일에서 시작합니다."),
            ],
        },
        "inquiry": {
            "eyebrow": ("Logistics inquiry", "물류 문의"),
            "h2": ("Send the lane and the file. The check comes before the rate.",
                   "레인과 서류를 보내 주십시오. 운임보다 점검이 먼저입니다."),
            "lead": ("Cargo-ready date, origin and destination, mode, weight and CBM, Incoterm, and whatever documents "
                     "already exist. If a document is missing, that is the first thing the reply will say — before a "
                     "number is quoted.",
                     "화물 준비일, 출발지·도착지, 모드, 중량·CBM, 인코텀즈, 그리고 이미 있는 서류입니다. 빠진 서류가 "
                     "있으면 숫자를 말하기 전에 그것부터 알려 드립니다."),
            "phQty": ("e.g. 3 CBM / 120 kg / 12 cartons", "예: 3 CBM / 120 kg / 12카톤"),
            "cats": [("Cosmetics export", "Cosmetics export", "화장품 수출"),
                     ("Semiconductor / parts export", "Semiconductor / parts export", "반도체·부품 수출"),
                     ("Ingredients export", "Ingredients export", "원료 수출"),
                     ("Import into Korea", "Import into Korea", "한국 수입"),
                     ("Other / general cargo", "Other / general cargo", "기타·일반 화물")],
        },
    },

    # ------------------------------------------------------------------ 06
    {
        "slug": "manufacturing",
        "ko_slug": "제조",
        "num": "06",
        "name_en": "Custom Manufacturing & Machining",
        "name_ko": "제조 · 임가공",
        "status": ("Inquiry open", "문의 접수"),
        "status_cls": "",
        "title": ("Custom Manufacturing & Machining B2B Sourcing · AIDODO Global Trade",
                  "주문 가공·임가공 B2B 소싱 · AIDODO Global Trade"),
        "desc": ("Contract manufacturing across borders, Korea first, for drawings that are not finished yet: drawing revision, CTQ, tolerance, "
                 "material, finish and quantity checked before a machine shop quotes; one normalised RFQ to several "
                 "verified Korean CNC, sheet-metal and precision shops, returned as one unit-price and lead-time table, "
                 "under a 24-month NCNDA.",
                 "아직 끝나지 않은 도면을 위한 한국 우선 크로스보더 임가공 소싱. 도면 리비전·CTQ·공차·재질·표면처리·수량을 공장이 견적하기 "
                 "전에 점검하고, 같은 기준의 RFQ 하나를 검증된 국내 CNC·판금·정밀가공 공장 여러 곳에 보내 단가·납기 비교표 "
                 "하나로 돌려드립니다. 도면은 NCNDA 24개월로 보호합니다."),
        "eyebrow": ("Vertical 06 · Custom Manufacturing & Machining", "업종 06 · 제조 · 임가공"),
        "h1": ("Half the quotes never arrive because the drawing was never finished.",
               "견적이 오지 않는 절반은, 도면이 끝나지 않았기 때문입니다."),
        "sub": ("A machine shop quotes exactly what the drawing says. When the revision, the tolerance, the material grade or "
                "the finish is missing, the shop either guesses — and the guess is wrong — or it sends a question and the week "
                "goes by. This desk finishes the package before it travels: 2D revision, 3D model, CTQ and GD&amp;T, material "
                "and mill certificate, surface treatment, quantity band and target date. Then <b>one normalised RFQ</b> goes "
                "to several verified shops — Korean CNC, sheet-metal and precision shops first — on the same day and comes back as one table: "
                "unit price at the same quantity bands, set-up and tooling as separate lines, lead time, and what each shop "
                "excluded. <b>No shop is named on this page</b> — drawings travel only under a 24-month NCNDA.",
                "가공공장은 도면에 적힌 그대로 견적합니다. 리비전·공차·재질 등급·표면처리 가운데 하나가 빠지면, 공장은 추측하거나"
                "(그리고 그 추측은 틀립니다) 질문을 보내고 일주일이 지나갑니다. 이 데스크는 도면이 오가기 전에 서류 묶음을 먼저 "
                "완성합니다. 2D 리비전, 3D 모델, CTQ와 GD&amp;T, 재질과 밀 시트, 표면처리, 수량 구간, 목표일입니다. 그다음 "
                "<b>같은 기준으로 정리한 RFQ 하나</b>를 검증된 공장 여러 곳(국내 CNC·판금·정밀가공 공장 우선)에 같은 날 보내고, 하나의 "
                "표로 돌려받습니다. 같은 수량 구간의 개당 단가, 셋업·금형을 별도 항목으로, 리드타임, 그리고 각 공장이 제외한 "
                "항목까지 적습니다. <b>이 페이지에는 공장 실명을 싣지 않습니다.</b> 도면은 24개월 NCNDA 아래에서만 오갑니다."),
        "note": ("No shop name, unit price or MOQ figure is published on this page. A price exists only against a fixed "
                 "drawing revision, a named material and a quantity band, and it is quoted per shop, never averaged.",
                 "이 페이지에는 공장 실명, 개당 단가, MOQ 수치를 싣지 않습니다. 가격은 도면 리비전과 재질, 수량 구간이 고정된 "
                 "뒤에만 존재하고, 공장별로 견적하며 평균을 내지 않습니다."),
        "cta1": ("Send a drawing for a check", "도면 점검 요청"),
        "cta2": ("How quotes are compared", "견적 비교 방식"),
        "cta2_href": "#rates",
        "board": [
            ("Quote basis", "견적 근거", "Drawing revision", "도면 리비전",
             "2D + 3D, same rev.", "2D·3D 같은 리비전"),
            ("Package", "서류 묶음", "CTQ · tolerance · finish", "CTQ·공차·표면처리",
             "settled before the RFQ", "RFQ 이전에 확정"),
            ("Shops", "가공 공장", "Several, simultaneous", "복수 동시 RFQ",
             "CNC · sheet metal · finishing", "CNC·판금·후처리"),
            ("Guardrail", "보호", "NCNDA 24 months", "NCNDA 24개월",
             "no advance, no stock", "선금·재고 0"),
        ],
        "verify": {
            "eyebrow": ("What a machine shop needs before it can quote",
                        "가공공장이 견적을 내려면 필요한 것"),
            "h2": ("Six things that stop a quote — none of them is the price.",
                   "견적을 멈추는 여섯 가지. 그중에 가격은 없습니다."),
            "lead": ("A shop that cannot answer in one pass answers in three, and each round costs a working day. These are the "
                     "things checked here before the RFQ leaves, so that the first quote is the one that can be compared.",
                     "한 번에 답하지 못하는 공장은 세 번에 나눠 답하고, 그때마다 하루가 사라집니다. RFQ가 나가기 전에 여기서 "
                     "확인하는 항목이며, 그래야 첫 견적이 비교 가능한 견적이 됩니다."),
            "specs": [
                ("Drawing", "도면",
                 "A revision, a model and a drawing that agree", "리비전과 모델과 도면이 서로 맞는가",
                 "A 2D drawing with a revision block, a 3D model (STEP, IGES or Parasolid), unit and scale stated, no open "
                 "shells. If the 2D says rev.C and the model is rev.B, two shops quote two different parts — and the buyer "
                 "finds that out at incoming inspection, after the tooling is already cut.",
                 "리비전 블록이 있는 2D 도면, 3D 모델(STEP·IGES·Parasolid), 단위와 축척 표기, 열린 솔리드가 없는지. 2D는 "
                 "rev.C인데 모델이 rev.B이면 두 공장이 서로 다른 부품을 견적하고, 바이어는 금형을 깎은 뒤 수입 검사에서야 "
                 "그 사실을 알게 됩니다.",
                 ["Rev. block", "STEP / IGES", "Unit", "Closed solid"]),
                ("Critical features", "핵심 치수",
                 "What is measured, and how", "무엇을 어떻게 측정하는가",
                 "CTQ dimensions marked, GD&amp;T callouts, the general tolerance standard (KS B ISO 2768 or the drawing's "
                 "own), and the measurement method for each critical feature — CMM, pin gauge, profilometer. A ±0.01 mm "
                 "callout with no stated method is a disagreement with a date on it.",
                 "CTQ 치수 표시, GD&amp;T 기호, 일반공차 기준(KS B ISO 2768 또는 도면 자체 기준), 그리고 핵심 치수별 측정 "
                 "방법(CMM·핀게이지·조도계). 측정 방법 없이 적힌 ±0.01mm는 날짜가 박힌 분쟁입니다.",
                 ["CTQ", "GD&amp;T", "ISO 2768", "CMM"]),
                ("Material", "재질",
                 "Grade, form and certificate", "등급, 형상, 증명서",
                 "Grade and standard (SUS304, S45C, AL6061-T6, POM, PEEK), form (plate, bar, forging, casting), and whether "
                 "a mill certificate to EN 10204 3.1 is required. A substitute grade offered because the requested one had "
                 "a four-week lead time is a design change, not a purchasing decision: it is approved in writing, or it is "
                 "not used.",
                 "등급과 규격(SUS304, S45C, AL6061-T6, POM, PEEK), 형상(판재·봉재·단조·주조), EN 10204 3.1 밀 시트 필요 "
                 "여부. 요청한 재질의 리드타임이 4주라서 대체 등급을 제안하는 것은 구매 결정이 아니라 설계 변경입니다. "
                 "서면 승인을 받거나, 쓰지 않습니다.",
                 ["SUS304", "S45C", "AL6061", "EN 10204 3.1"]),
                ("Finishing", "후처리",
                 "The step that changes the dimension", "치수를 바꾸는 공정",
                 "Anodising, zinc plating, electroless nickel, powder coating, heat treatment, passivation: the standard "
                 "(ASTM, ISO, JIS), the thickness, the colour and the masking. Plating adds thickness to every surface, so "
                 "a shop that quoted the part before plating quoted a different part. Heat treatment after machining moves "
                 "the part, so the drawing has to say whether the finish comes before or after the final cut.",
                 "아노다이징, 아연 도금, 무전해 니켈, 분체 도장, 열처리, 패시베이션. 규격(ASTM·ISO·JIS), 두께, 색, 마스킹. "
                 "도금은 모든 면에 두께를 더하므로, 도금 전 치수로 견적한 공장은 다른 부품을 견적한 것입니다. 가공 후 "
                 "열처리는 부품을 변형시키므로, 최종 가공 전인지 후인지를 도면이 말해야 합니다.",
                 ["Anodising", "Zn plating", "Heat treat", "ASTM / JIS"]),
                ("Quantity", "수량",
                 "One piece or one thousand", "한 개인가, 천 개인가",
                 "The build quantity, the expected annual volume, and the band the quote is for. One prototype and one "
                 "thousand production parts are two different processes: a prototype is machined from solid, a thousand may "
                 "be cast or pressed with tooling. A quote without a quantity band cannot be compared with another quote, "
                 "and set-up cost is where two quotes diverge most.",
                 "제작 수량, 예상 연간 물량, 견적 대상 수량 구간. 시제품 1개와 양산 1,000개는 공정이 다릅니다. 시제품은 "
                 "소재에서 깎고, 1,000개는 금형을 써서 주조·프레스할 수 있습니다. 수량 구간이 없는 견적은 다른 견적과 비교할 "
                 "수 없고, 차이가 가장 크게 벌어지는 곳이 셋업비입니다.",
                 ["1 pc", "100 pcs", "1,000+", "Set-up"]),
                ("Lead time", "납기",
                 "Two dates, not one", "날짜는 하나가 아니라 둘",
                 "When the first article can be inspected, and when the production lot ships. The second depends on material "
                 "arrival and on the finishing line, which is usually the bottleneck rather than the machining. When a shop "
                 "gives one date, the next question is which of the two it meant.",
                 "초도품을 검사할 수 있는 날짜와 양산 로트가 나가는 날짜입니다. 뒤의 날짜는 소재 입고와 후처리 라인에 달려 "
                 "있고, 병목은 대개 가공이 아니라 후처리입니다. 공장이 날짜를 하나만 주면, 둘 중 어느 쪽인지 되묻는 것이 다음 "
                 "질문입니다.",
                 ["FAI date", "Lot date", "Material", "Finishing"]),
            ],
        },
        "docs": {
            "eyebrow": ("Package", "서류 묶음"),
            "h2": ("The eight items that travel with a part", "부품 하나와 함께 가는 여덟 가지"),
            "lead": ("Each one is written by a different side, and each one can be right while the set is wrong. The desk checks "
                     "them as a set, before the RFQ and again before the PO.",
                     "각 항목은 쓰는 주체가 다르고, 각각 맞아도 묶음으로는 틀릴 수 있습니다. 데스크는 RFQ 전에, 그리고 PO 전에 "
                     "한 번 더 세트로 점검합니다."),
            "rows": [
                ("2D drawing (revision controlled)", "2D 도면(리비전 관리)", "Buyer / design", "바이어·설계",
                 "The only specification that counts", "유일하게 유효한 사양",
                 "The revision on the RFQ, on the PO and on the inspection report is the same",
                 "RFQ·PO·검사성적서에 적힌 리비전이 같은지"),
                ("3D model", "3D 모델", "Buyer / design", "바이어·설계",
                 "The geometry CAM and inspection actually use", "CAM과 검사가 실제로 쓰는 형상",
                 "Same revision as the 2D, closed solid, unit in mm, features that can be cut",
                 "2D와 같은 리비전인지, 닫힌 솔리드인지, 단위가 mm인지, 실제로 깎을 수 있는 형상인지"),
                ("Specification and CTQ list", "사양서·CTQ 목록", "Buyer", "바이어",
                 "Which dimensions decide acceptance", "어느 치수가 합격을 가르는가",
                 "CTQ marked, tolerance class stated, measurement method named",
                 "CTQ 표시, 공차 등급 명시, 측정 방법 기재"),
                ("Material certificate (3.1)", "재질 증명서(3.1)", "Mill / material maker", "밀·소재 제조사",
                 "Heat number, chemistry, mechanicals", "히트 번호, 화학 성분, 기계적 성질",
                 "The heat number on the certificate matches the parts and the CoC",
                 "증명서의 히트 번호가 부품·CoC와 일치하는지"),
                ("Surface treatment specification", "표면처리 사양", "Buyer / finisher", "바이어·후처리업체",
                 "Thickness, standard and colour", "두께·규격·색",
                 "Thickness and standard say whether the dimension is measured before or after treatment",
                 "두께와 규격이 처리 전·후 어느 치수인지 구분해 적고 있는지"),
                ("FAI / dimensional report", "FAI·치수 성적서", "Machine shop", "가공공장",
                 "The measured values", "실제 측정값",
                 "Every CTQ present, gauge calibration current, balloon numbers match the drawing",
                 "CTQ 전부 포함, 측정기 교정 유효, 도면 번호와 대응"),
                ("CoC / lot traceability", "CoC·로트 추적", "Machine shop", "가공공장",
                 "This lot conforms, and where its material came from", "이 로트의 적합성과 소재 출처",
                 "Lot and date code; the material lot traces back to the certificate",
                 "로트·데이트 코드, 소재 로트가 증명서까지 추적되는지"),
                ("NCNDA (24 months)", "NCNDA(24개월)", "Both sides", "양측",
                 "The drawing stays confidential and the route is not bypassed", "도면 비밀유지와 경로 우회 금지",
                 "Signed before the first drawing travels; the parts in scope are named",
                 "첫 도면이 오가기 전 서명, 대상 부품이 범위에 적혀 있는지"),
            ],
            "callout": ("Provisional", "가견적",
                        "No shop name, no unit price and no MOQ figure is published here. A price is quoted per shop against a "
                        "fixed drawing revision, a named material, a stated finish and a quantity band, and issued as a "
                        "provisional PI valid 14 days. Tooling, set-up, first article and finishing are separate lines, never "
                        "folded into the unit price.",
                        "이 페이지에는 공장 실명, 개당 단가, MOQ 수치를 싣지 않습니다. 가격은 도면 리비전과 재질, 표면처리, "
                        "수량 구간이 고정된 뒤에 공장별로 견적하며, 유효기간 14일의 가견적 PI로 발급합니다. 금형·셋업·초도품·"
                        "후처리는 별도 항목이고 단가에 접어 넣지 않습니다."),
        },
        "rates": {
            "eyebrow": ("Shops · how quotes are compared", "가공 공장 · 견적 비교 방식"),
            "h2": ("Five quotes are comparable only when they contain the same lines.",
                   "다섯 개 견적은 같은 항목을 담고 있을 때만 비교할 수 있습니다."),
            "lead": ("Every machine shop quotes a little differently: one folds set-up into the unit price, one leaves the "
                     "material out because the buyer supplies it, one quotes before plating while another quotes after, one "
                     "adds a minimum charge. Before anything is compared, the scope is normalised to the lines below, each "
                     "with its own date — so the difference that survives the normalisation is a real difference and not a "
                     "formatting one. Two to four shops are chosen per inquiry for the process and the finish the part "
                     "actually needs; a shop appears in a comparison only after it has answered in the standard lines.",
                     "가공공장마다 견적을 담는 방식이 조금씩 다릅니다. 어떤 곳은 셋업비를 개당 단가에 넣고, 어떤 곳은 소재를 "
                     "바이어가 주는 것으로 보고 빼고, 어떤 곳은 도금 전, 다른 곳은 도금 후로 견적하며, 어떤 곳은 최소 청구액을 "
                     "붙입니다. 비교 전에 아래 항목으로 범위를 맞추고 항목마다 기준일을 붙입니다. 그래야 살아남는 차이가 서식 "
                     "차이가 아니라 실제 차이입니다. 공장은 문의별로 그 부품에 실제로 필요한 공정과 후처리 기준으로 2~4곳을 "
                     "고르고, 표준 항목으로 답한 공장만 비교표에 올립니다."),
            "cols": (("What is compared", "비교 항목"), ("CNC milling · turning", "CNC 밀링·선삭"),
                     ("Sheet metal · press", "판금·프레스"), ("Prototype · small lot", "시제품·소량")),
            "rows": [
                (("Quote unit", "견적 단위"),
                 ("unit price per quantity band (1–10 / 11–100 / 101–1,000+)", "수량 구간별 개당 단가(1~10 / 11~100 / 101~1,000+)"),
                 ("unit price, plus tooling and program as separate lines", "개당 단가, 금형·프로그램은 별도 항목"),
                 ("unit price, or a minimum charge per order", "개당 단가 또는 주문당 최소 청구")),
                (("Set-up and program", "셋업·프로그램"),
                 ("CAM, fixture and set-up quoted separately", "CAM·치공구·셋업비 별도 표기"),
                 ("tooling, laser program and bending tools quoted separately", "금형·레이저 프로그램·벤딩 공구 별도"),
                 ("modelling and print set-up quoted separately", "모델링·출력 셋업 별도")),
                (("Material", "재질"),
                 ("grade stated; material included or supplied by the buyer", "등급 명시, 소재비 포함인지 바이어 지급인지"),
                 ("sheet thickness and grade; minimum sheet or shear quantity", "판재 두께·재질, 최소 판재·전단 수량"),
                 ("material chosen by the shop unless specified", "지정이 없으면 공장 선택")),
                (("Tolerance and inspection", "공차·검사"),
                 ("drawing tolerance; CMM or FAI included or extra", "도면 공차, CMM·FAI 포함 여부"),
                 ("outside dimensions, weld and inspection standard", "외형 치수, 용접·검사 기준"),
                 ("achievable accuracy and post-processing", "구현 가능 정밀도와 후가공")),
                (("Finishing", "후처리"),
                 ("plating or heat treatment included; dimension before or after", "도금·열처리 포함 여부, 처리 전·후 치수 기준"),
                 ("painting, zinc or powder coating included or extra", "도장·아연·분체 포함 여부"),
                 ("paint or polish included or extra", "도색·연마 포함 여부")),
                (("Lead time", "납기"),
                 ("sample date and production date, separately", "샘플·양산 리드타임 구분"),
                 ("tooling lead time shown on its own line", "금형 제작 기간 별도 표기"),
                 ("working days from order", "발주 후 영업일")),
                (("Minimum charge", "최소 청구"),
                 ("minimum quantity and minimum amount", "최소 수량·최소 금액"),
                 ("minimum sheet, shear or lot quantity", "최소 판재·전단·로트 수량"),
                 ("minimum order amount", "최소 주문 금액")),
                (("Validity", "유효기간"),
                 ("quote date and validity; re-confirmed if material moves", "견적일·유효기간, 소재가 변동하면 재확인"),
                 ("quote date and validity", "견적일·유효기간"),
                 ("quote date and validity", "견적일·유효기간")),
            ],
            "note": ("Same lines, one date", "같은 항목, 한 기준일",
                     "What comes back is one table with the same lines in the same order, the differences named instead of "
                     "buried in a total, and a quote date on every column. The buyer contracts with the shop directly. The "
                     "desk is paid an introduction fee only on an order that closes, at a rate agreed in writing, and that "
                     "is disclosed to both sides before the RFQ is sent; no margin is added to the part price. Nothing is "
                     "bought into stock and no deposit is advanced on the buyer's behalf.",
                     "돌려받는 것은 같은 항목이 같은 순서로 놓인 하나의 표, 총액에 묻지 않고 이름을 붙인 차이, 그리고 열마다 "
                     "붙은 견적일입니다. 계약은 바이어와 공장이 직접 합니다. 데스크는 성사된 주문에 대해서만, 서면으로 합의한 "
                     "요율의 소개 수수료를 받고, 그 사실은 RFQ 발송 전에 양측에 밝히며, 부품 단가에 마진을 얹지 않습니다. "
                     "재고로 사들이는 물건도, 바이어를 대신해 선금을 넣는 일도 없습니다."),
        },
        "flow": {
            "eyebrow": ("How an order moves", "주문이 움직이는 순서"),
            "h2": ("From an unfinished drawing to an approved first article",
                   "덜 끝난 도면에서 승인된 초도품까지"),
            "lead": ("", ""),
            "steps": [
                ("Drawing and brief", "도면·과제 접수",
                 "The 2D and 3D you have, the quantity band, the material if it is already fixed, the finish if it is "
                 "decided, and the date the parts are needed. If no drawing exists yet, a photo and a sketch is enough to "
                 "start.",
                 "가지고 있는 2D·3D, 수량 구간, 이미 정해졌다면 재질, 결정되었다면 표면처리, 부품이 필요한 날짜. 도면이 "
                 "아직 없다면 사진과 스케치로도 시작할 수 있습니다."),
                ("Package check", "서류 묶음 점검",
                 "What is missing is returned in writing — the revision, a CTQ dimension, the tolerance class, the finish "
                 "standard, the material form — and settled before a shop sees the file. This is the step that saves the "
                 "week.",
                 "빠진 것을 서면으로 돌려드립니다. 리비전, CTQ 치수, 공차 등급, 표면처리 규격, 소재 형상입니다. 공장이 파일을 "
                 "보기 전에 정리합니다. 일주일을 아끼는 단계가 여기입니다."),
                ("NCNDA, then shops", "NCNDA·공장 선정",
                 "A one-page NCNDA is signed first, then two to four shops are chosen for the process and the finish the "
                 "part actually needs — not the biggest name, the one that runs that machine and that finishing line.",
                 "1장짜리 NCNDA를 먼저 체결하고, 그다음 부품에 실제로 필요한 공정과 후처리를 하는 공장 2~4곳을 고릅니다. "
                 "이름이 가장 큰 곳이 아니라, 그 장비와 그 후처리 라인을 가진 곳입니다."),
                ("One RFQ, one table", "RFQ 하나, 비교표 하나",
                 "The same package and the same quantity bands go to all of them on the same day, and the answers come back "
                 "as one table: unit price, set-up, tooling, lead time, and what each shop excluded.",
                 "같은 서류 묶음과 같은 수량 구간을 같은 날 모두에게 보내고, 답을 하나의 표로 받습니다. 개당 단가, 셋업, "
                 "금형, 리드타임, 그리고 각 공장이 제외한 항목입니다."),
                ("Sample, FAI, then production", "샘플·FAI·양산",
                 "A sample and a first-article inspection against the drawing; production starts only after the FAI is "
                 "approved in writing. The buyer pays the shop directly — the desk holds no part, no tooling and no money.",
                 "도면 대비 샘플과 초도품 검사. FAI가 서면 승인된 뒤에만 양산을 시작합니다. 대금은 바이어가 공장에 직접 "
                 "지급하고, 데스크는 부품도 금형도 대금도 보관하지 않습니다."),
            ],
        },
        "scope": {
            "eyebrow": ("Scope", "취급 범위"),
            "h2": ("Five kinds of work, each with its own way of going wrong.",
                   "다섯 가지 가공, 각각 다른 방식으로 틀어집니다."),
            "lead": ("Anything outside these five is answered honestly rather than stretched to fit.",
                     "이 다섯 밖의 품목은 억지로 끼워 맞추지 않고 사실대로 답합니다."),
            "rows": [
                ("CNC machining", "CNC 정밀가공", "milling · turning · 5-axis", "밀링·선삭·5축",
                 "Small and medium metal and polymer parts that can be cut from a drawing: aluminium, stainless, brass, tool "
                 "steel, POM, PEEK. The quote turns on the tolerance, the number of set-ups and whether the part needs a "
                 "fixture — not on the material alone.",
                 "도면대로 깎을 수 있는 중소형 금속·폴리머 부품입니다. 알루미늄, 스테인리스, 황동, 공구강, POM, PEEK. "
                 "견적을 가르는 것은 공차, 셋업 횟수, 치공구 필요 여부이며 재질만이 아닙니다."),
                ("Sheet metal and press", "판금·프레스", "laser · bending · welding", "레이저·벤딩·용접",
                 "Brackets, enclosures, chassis and covers: laser cut, bent, welded, tapped and finished. Here the drawing needs "
                 "the flat pattern, the bend allowance and the weld symbol, or two shops will quote two different enclosures.",
                 "브래킷, 인클로저, 섀시, 커버. 레이저 절단·벤딩·용접·탭·후처리입니다. 이 경우 도면에 전개도와 벤드 "
                 "허용치, 용접 기호가 있어야 합니다. 없으면 두 공장이 서로 다른 인클로저를 견적합니다."),
                ("Prototype and small lot", "시제품·소량", "1–100 pcs", "1~100개",
                 "When the design is not frozen, the first round is a few parts to test, not a thousand to stock. Machined "
                 "from solid or printed, with the understanding that the second round is quoted again rather than carried "
                 "over at the same price.",
                 "설계가 아직 고정되지 않았을 때, 첫 라운드는 재고를 위한 1,000개가 아니라 시험할 몇 개입니다. 소재에서 "
                 "깎거나 프린팅하며, 두 번째 라운드는 같은 단가로 이월하지 않고 다시 견적합니다."),
                ("Surface and heat treatment", "표면처리·열처리", "anodising · plating · hardening", "아노다이징·도금·경화",
                 "A finishing-only inquiry is welcome: the part is made and only the finish is missing. The specification "
                 "decides the line — ASTM or JIS, thickness, colour, masking — and the finish decides the final dimension.",
                 "후처리만 필요한 문의도 받습니다. 부품은 이미 있고 표면처리만 남은 경우입니다. 규격(ASTM·JIS), 두께, 색, "
                 "마스킹이 라인을 정하고, 후처리가 최종 치수를 정합니다."),
                ("Assembly and inspection", "조립·검사", "sub-assembly · jig · packing", "부분조립·지그·포장",
                 "More than one part means somebody has to assemble and check them together. A sub-assembly, a simple jig and "
                 "export packing are quoted as their own lines, so the buyer can see what the assembly step actually costs.",
                 "부품이 둘 이상이면 누군가는 조립해서 함께 검사해야 합니다. 부분조립, 간단한 지그, 수출 포장을 각각 별도 "
                 "항목으로 견적해, 조립 단계에 실제로 얼마가 드는지 보이게 합니다."),
            ],
        },
        "inquiry": {
            "eyebrow": ("Manufacturing inquiry", "제조·임가공 문의"),
            "h2": ("Send the drawing you have, even if it is not finished yet.",
                   "아직 덜 끝난 도면이라도 보내 주십시오."),
            "lead": ("A fixed revision, a material, a quantity band and a date get the fastest answer. Without them the first "
                     "reply is the list of what is missing — which is still faster than waiting a week for a shop to ask the "
                     "same question.",
                     "리비전이 고정된 도면, 재질, 수량 구간, 날짜가 있으면 답이 가장 빠릅니다. 없으면 첫 회신이 빠진 항목 "
                     "목록이 됩니다. 그래도 공장이 같은 질문을 할 때까지 일주일을 기다리는 것보다는 빠릅니다."),
            "phQty": ("e.g. 20 pcs / 3 parts / 1,000 pcs", "예: 20개 / 3종 / 1,000개"),
            "cats": [("CNC milled / turned part", "CNC milled / turned part", "CNC 밀링·선삭 부품"),
                     ("Sheet metal / press part", "Sheet metal / press part", "판금·프레스 부품"),
                     ("Prototype / small lot", "Prototype / small lot", "시제품·소량"),
                     ("Surface or heat treatment", "Surface or heat treatment", "표면·열처리"),
                     ("Assembly / other", "Assembly / other", "조립·기타")],
        },
    },
    # ------------------------------------------------------------------ 07
    {
        "slug": "compliance",
        "ko_slug": "인증",
        "num": "07",
        "name_en": "Export Compliance & Certification",
        "name_ko": "수출 인증 · 시험 · 규제",
        "status": ("Inquiry open", "문의 접수"),
        "status_cls": "",
        "title": ("Export Compliance, Testing & Registration · AIDODO Global Trade",
                  "수출 인증·시험·규제 사전 진단 및 대행 매칭 · AIDODO Global Trade"),
        "desc": ("Cross-border export compliance desk: the certificate, the test and the label rule a product actually needs is "
                 "identified first — from the formula, the electrical specification and the destination — before any "
                 "laboratory is asked. US MoCRA and FDA, EU CPNP, CE, REACH, FCC, UL, halal and ISO routes are checked "
                 "against the file, then several testing laboratories, certification bodies and registration "
                 "consultancies are asked on the same lines and the answers come back as one quote and lead-time table. "
                 "Full formula and circuit data travel only under a 24-month NCNDA; no margin is added to agency or test "
                 "fees, and this desk issues no certificate.",
                 "수출 인증·시험·규제 데스크. 시험소에 묻기 전에 처방·전기 사양·목적국을 기준으로 그 제품에 실제로 필요한 "
                 "인증·시험·라벨 규정을 먼저 판별합니다. 미국 MoCRA·FDA, EU CPNP, CE, REACH, FCC, UL, 할랄, ISO 경로를 "
                 "서류와 대조하고, 그다음 시험소·인증기관·등록 대행사 여러 곳(국내 기관 우선)에 같은 항목으로 견적을 요청해 하나의 "
                 "견적·기간 비교표로 돌려드립니다. 전성분과 회로 자료는 NCNDA 24개월 아래에서만 오가고, 대행비·시험비에 "
                 "마진을 얹지 않으며, 이 데스크는 어떤 인증서도 발급하지 않습니다."),
        "eyebrow": ("Vertical 07 · Export Compliance & Certification", "업종 07 · 수출 인증 · 시험 · 규제"),
        "h1": ("The container is stopped by the test nobody ordered — not by the price.",
               "선적을 세우는 것은 가격이 아니라, 아무도 주문하지 않은 시험입니다."),
        "sub": ("A laboratory tests exactly what it is asked to test. Ask for the wrong test and the report comes back "
                "valid and useless: a cosmetic tested to a food standard, a 2.4 GHz module certified without its antenna, "
                "a supplement labelled as a cosmetic. So the route is fixed here first. Is the product a cosmetic or a "
                "drug in the US? A cosmetic or a medical device in the EU? A radio device or a fixed appliance? Which "
                "document can the body actually issue, and which one the importer already holds has to be renewed instead? "
                "Only then does <b>one normalised request</b> go to several accredited laboratories, certification "
                "bodies and registration consultancies — same test items, same sample quantity, same market, and separate "
                "lines for fee, lead time and exclusions, so the quotes can finally be compared. <b>No laboratory is named "
                "on this page, no certificate is issued here, and the final judgment stays with the accredited body and "
                "the importer of record.</b>",
                "시험소는 시키는 것만 시험합니다. 잘못 시키면 성적서는 유효한데 아무 시장도 열지 못합니다. 식품 기준으로 "
                "시험한 화장품, 안테나를 빼고 인증한 2.4GHz 모듈, 화장품처럼 라벨을 붙인 건기식이 그렇습니다. 그래서 이 "
                "데스크는 경로를 먼저 고정합니다. 이 제품이 미국에서 화장품인지 의약품인지, EU에서 화장품인지 의료기기인지, "
                "무선 기기인지 고정형 전기기기인지, 어떤 기관이 무엇을 발급할 수 있는지, 수입사가 이미 가진 서류는 갱신인지 "
                "신규인지. 그다음에야 <b>같은 기준으로 정리한 요청 하나</b>가 인정 시험소·인증기관·등록 대행사 여러 "
                "곳(국내 기관 우선)으로 갑니다. 같은 시험 항목, 같은 시료 수량, 같은 시장, 그리고 수수료·기간·제외 항목을 각각 별도 줄로. "
                "그래야 견적이 비로소 비교됩니다. <b>이 페이지에는 시험소 실명을 싣지 않고, 이 데스크는 어떤 인증서도 "
                "발급하지 않으며, 최종 판단은 인정 기관과 수입자(Importer of Record)에게 있습니다.</b>"),
        "note": ("No fee, lead time or laboratory name is published on this page. A test is priced only against a fixed "
                 "formula or a fixed electrical specification and a named destination, and a certificate exists only as "
                 "issued by the accredited body — never as a preview here.",
                 "이 페이지에는 수수료, 기간, 시험소 실명을 싣지 않습니다. 시험은 처방이나 전기 사양이 고정되고 목적국이 "
                 "정해진 뒤에만 견적되며, 인증서는 인정 기관이 발급한 것으로만 존재합니다. 이 페이지에서 미리 보여 주지 "
                 "않습니다."),
        "cta1": ("Send a product for a route check", "품목·목적국 진단 요청"),
        "cta2": ("How quotes are compared", "견적 비교 방식"),
        "cta2_href": "#rates",
        "board": [
            ("Route first", "경로 판별", "Formula · spec · market", "처방·사양·목적국",
             "what applies, in writing", "무엇이 적용되는지 서면으로"),
            ("Quotes", "견적", "Several bodies at once", "복수 기관 동시",
             "same lines, one table", "같은 항목, 표 하나"),
            ("Guardrail", "보호", "NCNDA 24 months", "NCNDA 24개월",
             "full formula · circuit", "전성분·회로도"),
            ("Fee", "보수", "No margin on test fees", "시험비 마진 없음",
             "introduction fee on closing", "성사 시 소개 수수료"),
        ],
        "verify": {
            "eyebrow": ("What decides whether a certificate opens the market",
                        "인증서가 시장을 여는지를 가르는 것"),
            "h2": ("Six things settled before a laboratory is asked anything.",
                   "시험소에 무엇을 묻기 전에 정하는 여섯 가지."),
            "lead": ("A test is the cheapest part of compliance and the easiest to buy twice. These six decide which test "
                     "is the right one, who may issue it and whether the label survives the port — so they are settled "
                     "first, in writing, and the request leaves only after that.",
                     "시험은 규제 대응에서 가장 싸고, 가장 쉽게 두 번 사게 되는 부분입니다. 아래 여섯 가지가 어느 시험이 "
                     "맞는 시험인지, 누가 발급할 수 있는지, 라벨이 통관에서 살아남는지를 가릅니다. 그래서 먼저 서면으로 "
                     "정하고, 그 뒤에 요청을 보냅니다."),
            "specs": [
                ("Route", "경로",
                 "What the product is, in the law of that market", "그 시장의 법에서 이 제품은 무엇인가",
                 "The same tube is a cosmetic in the EU and becomes a drug in the US the moment it makes a therapeutic "
                 "claim. The same lamp is a luminaire, a medical device or a children's toy depending on who uses it. "
                 "The classification decides the directive, the label, the registration holder and the test — and it is "
                 "written down before anything is priced, because a reclassification after the test is a second test.",
                 "같은 튜브가 EU에서는 화장품이고, 치료 효능을 표방하는 순간 미국에서는 의약품이 됩니다. 같은 램프도 "
                 "누가 쓰느냐에 따라 조명기구·의료기기·어린이 완구로 갈립니다. 이 분류가 적용 규정과 라벨, 등록 명의, "
                 "시험을 정합니다. 그래서 가격을 말하기 전에 서면으로 정합니다. 시험 뒤의 재분류는 시험을 두 번 사는 "
                 "일이기 때문입니다.",
                 ["Cosmetic / drug", "Medical device", "Radio", "Toy"]),
                ("Market", "목적국",
                 "Which registration, and who is allowed to hold it", "어떤 등록이고, 누가 명의자가 될 수 있는가",
                 "US cosmetics need a facility registration and a product listing under MoCRA, with a US agent, unless "
                 "the small-business exemption applies. The EU needs a Responsible Person established in the Union and a "
                 "CPNP notification before the first sale; the UK has its own SCPN. ASEAN, GCC, Japan and China each have "
                 "their own holder. The Korean exporter cannot be the holder of most of them, and a file that ignores "
                 "this is a file the customs broker rejects.",
                 "미국 화장품은 소규모 사업자 예외가 아니면 MoCRA 시설 등록과 제품 리스팅이 필요하고, 미국 대리인(US "
                 "agent)을 두어야 합니다. EU는 역내 책임자(Responsible Person)와 첫 판매 전 CPNP 신고가, 영국은 별도의 "
                 "SCPN이 필요합니다. 아세안·GCC·일본·중국도 각자의 명의자가 있습니다. 한국 수출사는 대부분의 명의자가 될 "
                 "수 없고, 이 점을 무시한 서류는 통관 대행사가 되돌려 보냅니다.",
                 ["MoCRA", "CPNP · RP", "SCPN", "NMPA"]),
                ("Basis", "근거 자료",
                 "The one sheet every test rests on", "모든 시험이 올라가는 한 장",
                 "The full formula with INCI names and percentage ranges, or the electrical specification — input and "
                 "output, frequency, radio module and antenna, battery chemistry — or the nutrition composition per "
                 "serving. A test is only as accurate as this sheet: a small change in a preservative level can void a "
                 "preservative challenge test, and a different antenna voids a radio certificate.",
                 "INCI 명칭과 함량 범위가 있는 전성분, 또는 전기 사양(입출력, 주파수, 무선 모듈과 안테나, 배터리 화학), "
                 "또는 1회 제공량 기준 영양 성분입니다. 시험은 이 한 장만큼만 정확합니다. 방부제 함량이 조금만 달라져도 "
                 "방부력 시험(challenge test)이 무효가 되고, 안테나가 바뀌면 무선 인증이 무효가 됩니다.",
                 ["INCI + %", "Input / output", "RF module", "Nutrition"]),
                ("Holder", "명의자",
                 "Who is legally answerable after the sale", "판매 뒤 법적 책임을 지는 쪽",
                 "The EU Responsible Person, the UK RP, the US agent, the Chinese filing entity, the Japanese marketing "
                 "licence holder. Each is a contract and a name on a label, not a formality: adverse-event reporting and "
                 "recall obligations land on that entity. So it is settled before the test is booked, not after the "
                 "certificate arrives.",
                 "EU 책임자(RP), 영국 RP, 미국 대리인, 중국 등록 명의자, 일본 제조판매업 라이선스 보유자입니다. 각각은 "
                 "계약이고 라벨에 적히는 이름이며, 형식이 아닙니다. 이상반응 보고와 회수 의무가 그 주체에 떨어지기 "
                 "때문입니다. 그래서 시험을 예약하기 전에 정하고, 인증서가 온 뒤에 정하지 않습니다.",
                 ["EU RP", "US agent", "MAH", "Recall"]),
                ("Label", "라벨",
                 "The part that fails at the port", "통관에서 걸리는 부분",
                 "Mandatory language, warnings, net content, manufacturer and importer address, batch code, period after "
                 "opening or expiry — and the claims that change the product's legal class. A label approved in one "
                 "market is not a label: the EU requires the RP's address, the US requires the responsible person, and a "
                 "therapeutic claim turns a cosmetic into a drug that needs a different route entirely.",
                 "의무 표기 언어, 경고, 내용량, 제조사·수입사 주소, 배치 코드, 개봉 후 사용기간 또는 유효기간, 그리고 "
                 "제품의 법적 분류를 바꾸는 표방입니다. 한 시장에서 승인된 라벨은 라벨이 아닙니다. EU는 RP 주소를, "
                 "미국은 책임자 표기를 요구하고, 치료 효능 표방은 화장품을 전혀 다른 경로가 필요한 의약품으로 바꿉니다.",
                 ["Language", "Warnings", "Claims", "Batch / PAO"]),
                ("Validity", "기간·유효성",
                 "Two dates, and the trigger to re-test", "날짜 둘, 그리고 재시험 조건",
                 "When the test can start — samples, documents and the laboratory's queue — and how long the result "
                 "stands. Some certificates run three years, some are tied to the edition of a standard, and a formula "
                 "change, a new model or a new antenna is a re-test rather than a variation. That date decides whether "
                 "the launch slips.",
                 "시험을 시작할 수 있는 날짜(시료·서류·시험소 대기열)와 그 결과가 유효한 기간입니다. 어떤 인증은 3년이고, "
                 "어떤 인증은 규격 개정판에 묶여 있습니다. 처방 변경, 새 모델, 새 안테나는 변경 신고가 아니라 재시험입니다. "
                 "출시가 밀리는지를 가르는 것이 이 날짜입니다.",
                 ["Lead time", "3 years", "Standard rev.", "Re-test "]),
            ],
        },
        "docs": {
            "eyebrow": ("Package", "서류 묶음"),
            "h2": ("The eight items an accredited body and a customs broker both read.",
                   "인정 기관과 통관 대행사가 함께 읽는 여덟 가지"),
            "lead": ("Each one is written by a different side, and each one can be correct while the set is wrong. The desk "
                     "checks them as a set before the request goes out, and again before the certificate is filed.",
                     "각 항목은 쓰는 주체가 다르고, 각각 맞아도 묶음으로는 틀릴 수 있습니다. 데스크는 요청이 나가기 전에, "
                     "그리고 인증서를 제출하기 전에 한 번 더 세트로 점검합니다."),
            "rows": [
                ("Full formula sheet (INCI + %)", "전성분표(INCI·함량)", "Brand / manufacturer", "브랜드·제조사",
                 "What is actually in the product", "제품에 실제로 든 것",
                 "Percentages sum, restricted and allergen substances flagged, matches the artwork and the batch CoA",
                 "함량 합계, 사용제한·알레르겐 성분 표시, 라벨 원안·배치 CoA와 일치하는지"),
                ("Electrical specification and schematic", "전기 사양·회로도", "Hardware team", "하드웨어 팀",
                 "What the test report is measured against", "성적서가 무엇을 기준으로 측정되는가",
                 "Input/output, frequency, radio module and antenna, battery chemistry, and the exact model list",
                 "입출력, 주파수, 무선 모듈·안테나, 배터리 화학, 그리고 시험 대상 모델 목록이 정확한지"),
                ("Test report", "시험 성적서", "Accredited laboratory", "인정 시험소",
                 "The measured values against a named standard", "지정 규격 대비 실측값",
                 "Report number, standard and edition, sample identification, and the laboratory's accredited scope",
                 "성적서 번호, 규격과 개정판, 시료 식별, 시험소의 인정 범위에 해당하는지"),
                ("Declaration of conformity", "적합성 선언(DoC)", "Manufacturer or notified body", "제조사·인증기관",
                 "That the directive is met, and by whom", "어떤 지침을 누가 충족했다고 선언하는가",
                 "Directives and standards listed, signatory and date, and whether a notified body was actually involved",
                 "적용 지침·규격 목록, 서명자와 날짜, 인증기관(Notified Body)이 실제로 개입했는지"),
                ("Facility registration / listing", "시설 등록·제품 리스팅", "US agent / FDA", "미국 대리인·FDA",
                 "MoCRA registration and product listing", "MoCRA 등록과 제품 리스팅",
                 "Registration number, facility address matching the manufacturing site, one listing per SKU",
                 "등록 번호, 제조 사업장과 일치하는 시설 주소, SKU별 리스팅 여부"),
                ("CPNP notification and PIF", "CPNP 신고·PIF", "EU Responsible Person", "EU 책임자",
                 "The product is notified before it is sold", "판매 전 신고되었는가",
                 "RP name and address, product name and INCI, and the CPSR and PIF behind the notification",
                 "RP 이름·주소, 제품명·INCI, 신고 뒤에 있는 안전성 평가(CPSR)와 PIF"),
                ("SDS (GHS)", "SDS(GHS)", "Manufacturer / SDS author", "제조사·SDS 작성자",
                 "Hazard, transport and handling", "유해성·운송·취급",
                 "Language of the destination, section 14 transport classification, revision date, formula match",
                 "목적국 언어, 14항 운송 분류, 개정일, 처방과 일치하는지"),
                ("NCNDA (24 months)", "NCNDA(24개월)", "Both sides", "양측",
                 "Formula and circuit stay confidential", "처방·회로의 비밀유지",
                 "Signed before the first file moves; the SKUs, models and markets in scope are named",
                 "첫 자료가 오가기 전 서명, 대상 SKU·모델·시장이 범위에 적혀 있는지"),
            ],
            "callout": ("Not a certificate", "인증서 아님",
                        "Nothing on this page is a certificate, a legal opinion or a guarantee of approval. The certificate "
                        "is issued by the accredited body alone, and the registration holder — EU Responsible Person, US "
                        "agent, Chinese filing entity — is appointed by the exporter or the importer, not by this desk. "
                        "What the desk does is narrow and written down: fix the route, complete the file, collect "
                        "comparable quotes, and hand the engagement to a qualified body.",
                        "이 페이지의 어떤 문장도 인증서, 법률 의견, 승인 보장이 아닙니다. 인증서는 인정 기관만 발급하고, "
                        "등록 명의자(EU 책임자, 미국 대리인, 중국 등록 명의자)는 수출사나 수입사가 선임하며 이 데스크가 "
                        "선임하지 않습니다. 데스크가 하는 일은 좁고 서면으로 남습니다. 경로를 고정하고, 서류를 완성하고, "
                        "비교 가능한 견적을 모아, 자격 있는 기관에 연결하는 일입니다."),
        },
        "rates": {
            "eyebrow": ("Quotes · how they are compared", "견적 · 비교 방식"),
            "h2": ("Three quotes are comparable only when they contain the same lines.",
                   "세 개의 견적은 같은 항목을 담고 있을 때만 비교할 수 있습니다."),
            "lead": ("A laboratory quotes exactly the scope it is asked for: one includes the report and the other does "
                     "not, one prices the retest and another charges for it later, one folds the local representative's "
                     "fee into the total and one leaves it out. Before anything is compared, the request is normalised to "
                     "the lines below, each with its own date — so what survives is a real difference and not a "
                     "formatting one. Two to three bodies are chosen per product for the accredited scope the file "
                     "actually needs; a body appears in a comparison only after it has answered in the standard lines.",
                     "시험소는 요청받은 범위만 견적합니다. 어떤 곳은 성적서를 포함하고 어떤 곳은 빼며, 어떤 곳은 재시험을 "
                     "미리 가격에 넣고 어떤 곳은 나중에 청구하며, 어떤 곳은 현지 대리인 비용을 총액에 넣고 어떤 곳은 "
                     "빼놓습니다. 비교 전에 아래 항목으로 요청을 맞추고 항목마다 기준일을 붙입니다. 그래야 살아남는 "
                     "차이가 서식 차이가 아니라 실제 차이입니다. 기관은 문의별로 그 서류에 실제로 필요한 인정 범위 "
                     "기준으로 2~3곳을 고르고, 표준 항목으로 답한 곳만 비교표에 올립니다."),
            "cols": (("What is compared", "비교 항목"),
                     ("Cosmetics · US / EU", "화장품 · 미국·EU"),
                     ("Electronics · EU / US", "전자 · EU·미국"),
                     ("Food · supplements · halal", "식품·건기식·할랄")),
            "rows": [
                (("Scope quoted", "견적 범위"),
                 ("MoCRA listing · CPNP notification · CPSR/PIF · label review", "MoCRA 등록·CPNP 신고·CPSR/PIF·라벨 검토"),
                 ("CE EMC/LVD/RED test · FCC · UL/ETL · RoHS/REACH", "CE EMC/LVD/RED 시험·FCC·UL/ETL·RoHS/REACH"),
                 ("FDA facility registration · FSVP · label · halal audit", "FDA 시설 등록·FSVP·라벨·할랄 심사")),
                (("Fee unit", "수수료 단위"),
                 ("per SKU per market, variants quoted as a separate line", "SKU·시장 단위, 파생 제품은 별도 항목"),
                 ("per model and per test standard", "모델·시험 규격 단위"),
                 ("per product and per site audit", "제품·사업장 심사 단위")),
                (("Samples", "시료"),
                 ("retail units per SKU, stated in the quote", "SKU당 완제품 수량을 견적에 명시"),
                 ("units per model, plus a separately supplied module for radio", "모델당 수량, 무선은 모듈 별도 지급"),
                 ("retail units plus batch and process records", "완제품과 배치·공정 기록")),
                (("Lead time", "기간"),
                 ("document review and challenge test shown separately", "서류 검토와 방부력 시험 기간을 구분"),
                 ("test days, report issue and body review shown separately", "시험 일수·성적서 발급·기관 검토를 구분"),
                 ("registration and site audit shown separately", "등록 기간과 심사 기간을 구분")),
                (("Usually excluded", "보통 제외되는 항목"),
                 ("translation, artwork change, local representative fee", "번역, 라벨 수정, 현지 대리인 비용"),
                 ("sample shipping, retest after failure, factory audit", "시료 운송, 불합격 후 재시험, 공장 심사"),
                 ("audit travel, annual renewal, additional testing", "심사 출장, 연간 갱신, 추가 시험")),
                (("Validity", "유효기간"),
                 ("quote 30 days; notification stands until the formula changes", "견적 30일, 신고는 처방 변경 전까지"),
                 ("quote 30 days; certificate 3 years or the standard's revision", "견적 30일, 인증은 3년 또는 규격 개정 시"),
                 ("quote 30 days; certificate 1–3 years", "견적 30일, 인증 1~3년")),
                (("Paid to", "지급 대상"),
                 ("the registration body, directly", "등록 기관에 직접"),
                 ("the laboratory, directly", "시험소에 직접"),
                 ("the certifier, directly", "인증기관에 직접")),
            ],
            "note": ("Same lines, one date", "같은 항목, 한 기준일",
                     "What comes back is one table with the same lines in the same order, the differences named instead of "
                     "buried in a total, and a quote date on every column. The client contracts with the body directly and "
                     "pays it directly. The desk is paid an introduction fee only on an engagement that closes, at a rate "
                     "agreed in writing and disclosed to both sides before the request is sent; no margin is added to the "
                     "agency fee or the test fee, and nothing is charged upfront.",
                     "돌려받는 것은 같은 항목이 같은 순서로 놓인 하나의 표, 총액에 묻지 않고 이름을 붙인 차이, 그리고 열마다 "
                     "붙은 견적일입니다. 계약과 대금은 고객과 기관이 직접 합니다. 데스크는 성사된 건에 대해서만, 서면으로 "
                     "합의한 요율의 소개 수수료를 받고, 그 사실은 요청을 보내기 전에 양측에 밝히며, 대행비와 시험비에 "
                     "마진을 얹지 않습니다. 초기 비용은 없습니다."),
        },
        "flow": {
            "eyebrow": ("How an engagement moves", "진행 순서"),
            "h2": ("From a formula and a destination to a certificate the port accepts",
                   "처방과 목적국에서 통관이 받아 주는 인증서까지"),
            "lead": ("", ""),
            "steps": [
                ("Product and destination", "제품·목적국 접수",
                 "The formula or the electrical specification, the destination markets, the model or SKU list, and any "
                 "certificate you already hold. A photo of the current label helps more than a description of it.",
                 "처방 또는 전기 사양, 목적국, 모델·SKU 목록, 이미 보유한 인증서입니다. 현재 라벨은 설명보다 사진 한 장이 "
                 "정확합니다."),
                ("Route check, in writing", "경로 판별(서면)",
                 "Which regulation applies, which body may issue what, what is not needed at all — and what cannot be "
                 "done for you: REACH registration belongs to the EU importer or an Only Representative, not to a Korean "
                 "exporter. This note arrives before any quote does.",
                 "어떤 규정이 적용되는지, 어떤 기관이 무엇을 발급할 수 있는지, 필요 없는 것은 무엇인지, 그리고 대신할 수 "
                 "없는 것은 무엇인지 적습니다. REACH 등록은 EU 수입사나 유일대리인(Only Representative)의 몫이고 한국 "
                 "수출사의 것이 아닙니다. 이 메모가 어떤 견적보다 먼저 도착합니다."),
                ("NCNDA, then bodies", "NCNDA·기관 선정",
                 "A one-page NCNDA is signed first, then two to three laboratories or consultancies are chosen for the "
                 "accredited scope this file actually needs — not the largest name, the one whose scope covers this test "
                 "and this market.",
                 "1장짜리 NCNDA를 먼저 체결하고, 그다음 이 서류에 실제로 필요한 인정 범위를 가진 시험소·대행사 2~3곳을 "
                 "고릅니다. 이름이 가장 큰 곳이 아니라, 이 시험과 이 시장을 인정 범위에 가진 곳입니다."),
                ("One request, one table", "요청 하나, 비교표 하나",
                 "The same normalised request goes to all of them on the same day and the answers come back as one "
                 "table: fee, lead time, samples, exclusions and validity, each on its own line.",
                 "같은 기준의 요청을 같은 날 모두에게 보내고, 답을 하나의 표로 받습니다. 수수료, 기간, 시료, 제외 항목, "
                 "유효기간이 각각 별도 줄로 옵니다."),
                ("Direct contract, certificate filed", "직접 계약·인증서 제출",
                 "The client contracts with the body and pays it directly; the certificate is issued by the body and filed "
                 "by the importer or the Responsible Person. The desk holds no certificate, no filing authority and no "
                 "money.",
                 "고객이 기관과 직접 계약하고 직접 지급합니다. 인증서는 기관이 발급하고 수입사나 책임자가 제출합니다. "
                 "데스크는 인증서도, 제출 권한도, 대금도 보관하지 않습니다."),
            ],
        },
        "scope": {
            "eyebrow": ("Scope", "취급 범위"),
            "h2": ("Five kinds of file, each blocked by a different document.",
                   "다섯 가지 서류, 각각 다른 서류에서 막힙니다."),
            "lead": ("Anything outside these five is answered honestly rather than stretched to fit. Medical device "
                     "registration and pharmaceutical licensing are referred to a specialist, not handled here.",
                     "이 다섯 밖의 건은 억지로 끼워 맞추지 않고 사실대로 답합니다. 의료기기 등록과 의약품 허가는 전문 "
                     "기관으로 안내하며, 이 데스크가 직접 다루지 않습니다."),
            "rows": [
                ("Cosmetics and personal care", "화장품·퍼스널케어", "MoCRA · CPNP · ASEAN · Japan · China", "MoCRA·CPNP·아세안·일본·중국",
                 "Facility registration and product listing for the US, a Responsible Person and CPNP notification for the "
                 "EU, safety assessment and PIF behind both, notification in ASEAN, a marketing licence holder in Japan, "
                 "and filing in China. The same SKU usually needs two or three of these at once.",
                 "미국은 시설 등록과 제품 리스팅, EU는 책임자와 CPNP 신고, 둘 다의 뒤에 안전성 평가와 PIF, 아세안은 "
                 "신고, 일본은 제조판매업 명의자, 중국은 등록·신고입니다. 같은 SKU가 보통 이 중 두세 개를 동시에 "
                 "필요로 합니다."),
                ("Electronics, PCB and radio", "전자·PCB·무선", "CE · FCC · UL/ETL · RoHS", "CE·FCC·UL/ETL·RoHS",
                 "EMC and safety testing for CE, the radio equipment directive where a module transmits, FCC equipment "
                 "authorisation for the US, UL or ETL as the safety mark a retailer asks for, and RoHS/REACH for the "
                 "materials. A board with a module and an external antenna is tested as the combination, not as the module.",
                 "CE는 EMC·안전 시험, 모듈이 송신하면 무선기기 지침(RED), 미국은 FCC 기기 인증, 유통사가 요구하는 안전 "
                 "마크로 UL 또는 ETL, 소재는 RoHS·REACH입니다. 모듈과 외장 안테나가 붙은 보드는 모듈이 아니라 그 조합 "
                 "그대로 시험합니다."),
                ("Food, supplements and halal", "식품·건기식·할랄", "FDA · FSVP · EU notification · halal", "FDA·FSVP·EU 신고·할랄",
                 "US facility registration and prior notice, FSVP duties that sit with the US importer, Supplement Facts "
                 "labelling and claim rules, EU food supplement notification market by market, and halal certification "
                 "where the buyer or the country requires it — including the audit of the site, not just the product.",
                 "미국 시설 등록과 사전 통지, 미국 수입사에게 있는 FSVP 의무, 서플리먼트 표기(Supplement Facts)와 표방 "
                 "규정, EU 시장별 건강기능식품 신고, 바이어나 국가가 요구할 때의 할랄 인증입니다. 할랄은 제품만이 아니라 "
                 "사업장 심사까지 포함합니다."),
                ("Chemicals, materials and SDS", "화학·소재·SDS", "REACH · CLP · K-REACH · GHS", "REACH·CLP·K-REACH·GHS",
                 "SDS authoring to GHS in the destination language, CLP labelling for the EU, K-REACH registration and "
                 "SDS duties in Korea, and SVHC communication. REACH registration itself can only be filed by the EU "
                 "importer, a EU manufacturer or an Only Representative — so what is arranged here is the dossier and the "
                 "Only Representative route, stated as such.",
                 "목적국 언어의 GHS 기준 SDS 작성, EU CLP 라벨, 국내 K-REACH 등록과 SDS 의무, SVHC 정보 전달입니다. "
                 "REACH 등록 자체는 EU 수입사·EU 제조사·유일대리인만 신고할 수 있으므로, 이 데스크가 준비하는 것은 "
                 "등록 서류와 유일대리인 경로이며 그렇게 명시합니다."),
                ("An existing certificate", "기존 인증 보완", "variation · extension · renewal", "변경·확장·갱신",
                 "A certificate that already exists is often the cheaper route: a new model added to an existing report, a "
                 "formula change handled as a variation, a standard revision checked against the current report, or a "
                 "renewal that is still possible. It is checked before a new test is bought.",
                 "이미 있는 인증서가 더 싼 길인 경우가 많습니다. 기존 성적서에 새 모델을 추가하는 일, 처방 변경을 변경 "
                 "신고로 처리하는 일, 규격 개정을 현재 성적서와 대조하는 일, 아직 가능한 갱신입니다. 새 시험을 사기 전에 "
                 "이것부터 확인합니다."),
            ],
        },
        "inquiry": {
            "eyebrow": ("Compliance inquiry", "인증·시험 문의"),
            "h2": ("Send the product, the destination and the paperwork you already have.",
                   "제품과 목적국, 이미 가진 서류를 보내 주십시오."),
            "lead": ("A formula or a specification, a destination and a model list get the fastest route check. Without them "
                     "the first reply is the list of what is missing — which is still faster than buying a test that opens "
                     "no market.",
                     "처방이나 사양, 목적국, 모델 목록이 있으면 진단이 가장 빠릅니다. 없으면 첫 회신이 빠진 항목 "
                     "목록이 됩니다. 그래도 아무 시장도 열지 못하는 시험을 사는 것보다는 빠릅니다."),
            "phQty": ("e.g. 3 SKUs / 2 models / 2 markets", "예: SKU 3개 / 모델 2개 / 시장 2곳"),
            "cats": [("Cosmetics · MoCRA / CPNP", "Cosmetics · MoCRA / CPNP", "화장품 · MoCRA·CPNP"),
                     ("Electronics · CE / FCC / UL", "Electronics · CE / FCC / UL", "전자 · CE·FCC·UL"),
                     ("Food · supplements · halal", "Food · supplements · halal", "식품·건기식·할랄"),
                     ("Chemicals · REACH / SDS", "Chemicals · REACH / SDS", "화학 · REACH·SDS"),
                     ("ISO / corporate certification", "ISO / corporate certification", "ISO·기업 인증"),
                     ("Existing certificate / other", "Existing certificate / other", "기존 인증 보완·기타")],
        },
    },
]
