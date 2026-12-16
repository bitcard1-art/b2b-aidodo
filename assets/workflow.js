/* ============================================================
   b2b.aidodo.kr — 접수 후 업무 흐름 (Workflow · both sides)
   Section #workflow: role tabs + 5-step timeline + detail panel
   Post-submit tracker: #wfTrack inside the inquiry result panel
   Language: follows <html lang> and the "b2b:lang" event fired by
   the page language switcher.
   ============================================================ */
(function () {
  "use strict";

  var UI = {
    flow: {
      buyer:  { ko: "수입업체(바이어) 흐름", en: "Importer (overseas buyer) flow" },
      seller: { ko: "수출업체(제조사) 흐름", en: "Exporter (Korean manufacturer) flow" }
    },
    screen:   { ko: "실제 화면 예시", en: "Example screen" },
    check:    { ko: "체크 항목", en: "Checklist" },
    duration: { ko: "소요 시간", en: "Time required" },
    who:      { ko: "승인 주체", en: "Who approves" },
    stepsAria: {
      buyer:  { ko: "수입업체(바이어) 5단계", en: "Importer flow — 5 steps" },
      seller: { ko: "수출업체(제조사) 5단계", en: "Exporter flow — 5 steps" }
    },
    trackK: { ko: "접수 직후 진행 상황 · POST-INQUIRY TRACKER", en: "After submission · POST-INQUIRY TRACKER" },
    trackT: { ko: "문의가 지금 어디쯤 있는지", en: "Where your inquiry is right now" },
    side: {
      buyer:  { ko: "수입업체(바이어) 흐름", en: "Importer (buyer) flow" },
      seller: { ko: "수출업체(제조사) 흐름", en: "Exporter (manufacturer) flow" }
    },
    stDone: { ko: "완료", en: "Done" },
    stNow:  { ko: "진행 중", en: "In progress" },
    stWait: { ko: "대기", en: "Pending" },
    nextK:  { ko: "다음에 일어나는 일", en: "What happens next" },
    note: {
      ko: "이 트래커는 접수 직후의 표준 진행 안내입니다. 실제 단계 완료는 godori@aidodo.kr 회신과 내 계정의 문의 내역에서 확인할 수 있습니다.",
      en: "This tracker is the standard guidance right after submission. Actual step completion is confirmed by the reply from godori@aidodo.kr and in your account inquiry history."
    }
  };

  var NEXT = [
    {
      ko: "한국 영업시간 기준 30분 이내 — 접수 확인과 빠진 서류를 1차 회신합니다.",
      en: "Within 30 minutes in Korean business hours — a first reply confirming the inquiry and naming anything still missing."
    },
    {
      ko: "영업일 기준 24시간 이내 — 규제·실사 확인과 NCNDA 체결을 거쳐 가견적 PI 초안을 보냅니다.",
      en: "Within one business day (24h) — after the regulatory and due-diligence checks and NCNDA signing, a draft provisional PI."
    },
    {
      ko: "단가·출고 확정은 담당 본부장과 제조사 대표의 승인(PPR) 후에만 — 그 전까지 가격은 가견적입니다.",
      en: "Unit price and release are confirmed only after approval (PPR) by the desk head and the manufacturer's principal — until then every price is provisional."
    },
    {
      ko: "모든 단계는 시각과 함께 TRACE에 기록되며, 수정은 기존 기록을 덮어쓰지 않고 새 항목으로 추가됩니다.",
      en: "Every step is written to the TRACE log with a timestamp; corrections are added as new entries and never overwrite the earlier record."
    }
  ];

  var TRACK = {
    buyer: [
      {
        t: { ko: "Step 1 · 접수 완료", en: "Step 1 · Inquiry received" },
        d: { ko: "문의가 접수되어 내 계정의 문의 내역에 귀속되었습니다.", en: "Your inquiry is in, linked to the inquiry history in your account." }
      },
      {
        t: { ko: "Step 2 · AI 수요·규제·KYB 분석 중", en: "Step 2 · AI demand, regulation & KYB analysis in progress" },
        d: { ko: "목적국 관세·필수 인증과 후보 제조사를 분석합니다. (즉시~2시간)", en: "Analysing destination tariffs, required certificates and candidate manufacturers. (now–2 hours)" }
      },
      {
        t: { ko: "Step 3 · 공급사 실사(KYB) 리포트", en: "Step 3 · Supplier KYB report" },
        d: { ko: "법인·공장·도메인 확인서를 정리해 보냅니다. (1~2 영업일)", en: "Legal entity, factory site and domain checks compiled and sent. (1–2 business days)" }
      },
      {
        t: { ko: "Step 4 · 소량 파일럿 PI & 30/40/30 결제", en: "Step 4 · Pilot PI & 30/40/30 payment" },
        d: { ko: "파일럿 PI와 분할 정산 일정을 양측 대표가 서명합니다.", en: "Both principals sign the pilot PI and the staged payment schedule." }
      },
      {
        t: { ko: "Step 5 · 선적 전 검품 → 수령 · TRACE 완료", en: "Step 5 · Pre-shipment inspection → arrival · TRACE complete" },
        d: { ko: "검품 성적서 확인 → 중도금 40% → 도착 후 잔금 30% → TRACE 완료.", en: "Inspection report → 40% → 30% on arrival → TRACE record closed." }
      }
    ],
    seller: [
      {
        t: { ko: "Step 1 · 인콰이어리 수신 & GLEIF 실존 확인", en: "Step 1 · Inquiry received & GLEIF check" },
        d: { ko: "해외 바이어 문의가 AI 요약과 함께 접수되고 법인 상태·사업장·도메인을 확인합니다. (30분~2시간)", en: "The overseas buyer's inquiry is in with an AI summary; legal status, site and domain are checked. (30 min–2 h)" }
      },
      {
        t: { ko: "Step 2 · 공급 서류·생산 준비 확인 & NCNDA 체결", en: "Step 2 · Supply documents & production readiness — NCNDA" },
        d: { ko: "사업자등록증·공장·MOQ·리드타임을 확인하고 NCNDA(우회거래 금지·기밀유지)를 체결합니다. (1~2 영업일)", en: "Registration, factory, MOQ and lead time checked, and the NCNDA (non-circumvention, confidentiality) is signed. (1–2 business days)" }
      },
      {
        t: { ko: "Step 3 · AI 가견적(PI) 초안", en: "Step 3 · AI draft PI" },
        d: { ko: "출고가·물류·수수료(또는 순마진 50:50)·제13조의2 조항이 들어간 초안을 만듭니다.", en: "Draft with ex-works price, freight, fee (or 50:50 net margin) and the Article 13-2 clauses." }
      },
      {
        t: { ko: "Step 4 · 대표 승인(PPR)", en: "Step 4 · Principal approval (PPR)" },
        d: { ko: "사람 승인 없이는 단가·출고를 확정하지 않습니다.", en: "No unit price or release is confirmed without a person's approval." }
      },
      {
        t: { ko: "Step 5 · 파일럿 선적 · 대금 수령 · TRACE", en: "Step 5 · Pilot shipment · payment · TRACE" },
        d: { ko: "30/40/30 분할 정산과 수정 이력을 영구 기록합니다.", en: "The 30/40/30 schedule and every revision are recorded for good." }
      }
    ]
  };

  var DATA = {
    buyer: {
      steps: [
        {
          t: { ko: "RFQ 접수 (웹 · AI MCP)", en: "RFQ received (web · AI MCP)" },
          s: { ko: "품목·수량·목적국 입력 · 안전거래 4단계 자동 적용", en: "Item, quantity and destination entered · four-step safe trade applied automatically" },
          time: { ko: "즉시", en: "Instant" },
          screenHead: { ko: "접수 확인 · INQUIRY RECEIVED", en: "INQUIRY RECEIVED · confirmation" },
          rows: [
            { l: { ko: "접수번호", en: "Reference" }, v: { ko: "B2B-2026-0042 (예시)", en: "B2B-2026-0042 (example)" } },
            { l: { ko: "품목 · 수량", en: "Item · qty" }, v: { ko: "K-뷰티 세럼 · 3,000 pcs", en: "K-beauty serum · 3,000 pcs" } },
            { l: { ko: "목적국", en: "Destination" }, v: { ko: "인도네시아 · 자카르타", en: "Indonesia · Jakarta" } },
            { l: { ko: "안전거래 4단계", en: "Safe trade" }, v: { ko: "적용 — KYB · 30/40/30 · 검품 · TRACE", en: "Applied — KYB · 30/40/30 · inspection · TRACE" }, ok: true },
            { l: { ko: "1차 회신", en: "First reply" }, v: { ko: "한국 영업시간 30분 이내", en: "Within 30 min, Korean business hours" } }
          ],
          checks: [
            { ko: "품목·SKU·수량, 목적지 항만", en: "Item, SKU, quantity and destination port" },
            { ko: "목적국 필수 인증·서류 (예: BPOM, CoA, CFS)", en: "Destination certificates and documents (e.g. BPOM, CoA, CFS)" },
            { ko: "희망 납기와 목표 단가 (있으면)", en: "Target delivery date and price, if any" },
            { ko: "안전거래 4단계 적용 여부 — 기본 체크", en: "Safe trade applied — ticked by default" }
          ],
          duration: { ko: "즉시 — 웹 폼 또는 PANC 카드(AI MCP)로 24시간 접수", en: "Instant — web form or the PANC card (AI MCP), 24/7" },
          who: { ko: "없음 — 접수는 자동. 회원 로그인 시 내 계정 문의 내역에 귀속", en: "None — automatic intake; linked to your account inquiry history when signed in" }
        },
        {
          t: { ko: "AI 규제·공급사 분석", en: "AI regulation & supplier analysis" },
          s: { ko: "목적국 관세·필수 인증 판별 + 검증된 한국 제조사 후보 매칭", en: "Destination tariff and certificates + matched Korean manufacturer candidates" },
          time: { ko: "즉시 ~ 2시간", en: "Now – 2 h" },
          screenHead: { ko: "AI 분석 리포트 · ANALYSIS", en: "AI ANALYSIS · report" },
          rows: [
            { l: { ko: "목적국 관세", en: "Tariff" }, v: { ko: "인도네시아 MFN 10% → FTA 0% 검토", en: "Indonesia MFN 10% → FTA 0% under review" } },
            { l: { ko: "필수 인증", en: "Certificates" }, v: { ko: "BPOM 등록 · 할랄(BPJPH) 확인 필요", en: "BPOM registration · halal (BPJPH) check needed" } },
            { l: { ko: "한국 제조사 후보", en: "Korean makers" }, v: { ko: "3곳 — 화장품 GMP 보유", en: "3 candidates — cosmetics GMP held" } },
            { l: { ko: "확인 불가 항목", en: "Unverified" }, v: { ko: "'미확인'으로 표시해 그대로 전달", en: "Marked 'not confirmed' and passed on as is" } }
          ],
          checks: [
            { ko: "HS 코드별 관세율·FTA 특혜 여부", en: "Tariff rate by HS code and FTA preference" },
            { ko: "목적국 필수 인증 (BPOM·FDA·CPNP·PMDA 등)", en: "Destination certificates (BPOM, FDA, CPNP, PMDA …)" },
            { ko: "업종·MOQ·인증 보유 여부로 제조사 후보 매칭", en: "Candidates matched by industry, MOQ and certificates held" },
            { ko: "확인하지 못한 항목은 '미확인'으로 남김", en: "Anything unchecked stays marked 'not confirmed'" }
          ],
          duration: { ko: "즉시 ~ 2시간 (1차 회신 30분 이내 · 견적·검토 회신 영업일 24시간 이내)", en: "Now – 2 h (first reply within 30 min; quote and review within 24h business day)" },
          who: { ko: "AI 분석 → 담당 본부장(유진서) 검토·확정", en: "AI analysis → reviewed and confirmed by the desk head (Jinseo Yoo)" },
          link: { href: "./trade/", text: { ko: "수입 수요·관세 직접 조회 →", en: "Check import demand and tariffs →" } }
        },
        {
          t: { ko: "NCNDA 체결 & 공급사 실사(KYB) 리포트", en: "NCNDA signed & supplier KYB report" },
          s: { ko: "우회거래 금지·기밀유지 서명 후 사업자·공장·도메인 확인서 전달", en: "Non-circumvention and confidentiality signed, then legal entity, factory and domain checks delivered" },
          time: { ko: "1~2 영업일", en: "1–2 business days" },
          screenHead: { ko: "NCNDA · KYB 리포트 · SUPPLIER CHECK", en: "NCNDA · SUPPLIER CHECK · KYB report" },
          rows: [
            { l: { ko: "NCNDA", en: "NCNDA" }, v: { ko: "체결 — 우회거래 금지 24개월 · 기밀유지", en: "Signed — no circumvention 24 months · confidentiality" }, ok: true },
            { l: { ko: "GLEIF 법인", en: "GLEIF entity" }, v: { ko: "LEI … · 상태 ACTIVE", en: "LEI … · status ACTIVE" }, ok: true },
            { l: { ko: "공장", en: "Factory" }, v: { ko: "경기 오산 · 건물 면적 2,840㎡ (Overture)", en: "Osan, Korea · 2,840 m² building (Overture)" } },
            { l: { ko: "도메인 · SNS", en: "Domain · social" }, v: { ko: "2019 등록 · 공식 SNS 활성", en: "Registered 2019 · official social active" } },
            { l: { ko: "사업자등록증", en: "Registration" }, v: { ko: "법인 정보와 항목별 대조 일치", en: "Matched line by line with the entity record" } }
          ],
          checks: [
            { ko: "NCNDA(우회거래 금지·기밀유지) — 상대 소개 전에 체결", en: "NCNDA (non-circumvention and confidentiality) signed before introduction" },
            { ko: "GLEIF 공개 원장 — 법인명·LEI·등록상태", en: "GLEIF public register — name, LEI, registration status" },
            { ko: "공장 위치와 건물 규모 (Overture Maps)", en: "Factory location and building size (Overture Maps)" },
            { ko: "도메인 등록·웹사이트·SNS 일치", en: "Domain registration, website and social accounts match" },
            { ko: "사업자등록증·현지 법인 서류 대조", en: "Business registration or local company extract checked" },
            { ko: "확인 불가 항목은 '미확인' — 확인 범위만 표시", en: "Unchecked items stay 'not confirmed' — only the checked scope is shown" }
          ],
          duration: { ko: "1~2 영업일 (NCNDA 서명·서류 수령 즉시 착수)", en: "1–2 business days (started on NCNDA signature and receipt of documents)" },
          who: { ko: "양측 서명 — NCNDA 체결 후 보고서 전달. 후보 선택과 거래 결정은 바이어", en: "Both sides sign the NCNDA, then the report is delivered; choosing a candidate is the buyer's call" },
          link: { href: "./trade/", text: { ko: "법인 실존 조회 →", en: "Check a legal entity →" } }
        },
        {
          t: { ko: "소량 파일럿 PI & 30/40/30 결제", en: "Pilot PI & 30/40/30 payment" },
          s: { ko: "계약금 30% — 에스크로 또는 지정계좌 납부", en: "30% deposit — to escrow or the designated account" },
          time: { ko: "1~3 영업일", en: "1–3 business days" },
          screenHead: { ko: "PROFORMA INVOICE · 표준 PI", en: "PROFORMA INVOICE · standard PI" },
          rows: [
            { l: { ko: "파일럿", en: "Pilot" }, v: { ko: "300 pcs · FOB 부산 (예시)", en: "300 pcs · FOB Busan (example)" } },
            { l: { ko: "정산 일정", en: "Schedule" }, v: { ko: "30% 계약금 / 40% 검품 후 / 30% 도착 후", en: "30% deposit / 40% after inspection / 30% on arrival" }, ok: true },
            { l: { ko: "표준 조항", en: "Clauses" }, v: { ko: "제13조의2 4단계 안전거래 조항 삽입", en: "Article 13-2 four-step safe-trade clauses inserted" } },
            { l: { ko: "상태", en: "Status" }, v: { ko: "양측 대표 서명 후 발효 · TRACE 시작", en: "Effective on both signatures · TRACE opens" } }
          ],
          checks: [
            { ko: "PI 표준 조항 제13조의2 — 파일럿·분할 정산·검품·TRACE", en: "Article 13-2 clauses — pilot, staged payment, inspection, TRACE" },
            { ko: "인코텀즈·선적항·납기 명시", en: "Incoterms, port of loading and lead time stated" },
            { ko: "30% 계약금은 KYB 확인·계좌 서면+유선 확인 후", en: "30% deposit after KYB and written + voice confirmation of bank details" },
            { ko: "에스크로 또는 지정계좌 — AIDODO는 자금을 보관하지 않음", en: "Escrow or designated account — AIDODO does not hold funds" }
          ],
          duration: { ko: "1~3 영업일 (협의·서명)", en: "1–3 business days (negotiation and signature)" },
          who: { ko: "바이어 대표 서명 + 제조사 대표 승인(PPR) — 양측 서명 전에는 발효되지 않음", en: "Buyer's principal signs + manufacturer's approval (PPR) — not effective until both sign" },
          link: { href: "/terms.html#art13-2", text: { ko: "제13조의2 표준 조항 →", en: "Article 13-2 standard clauses →" } }
        },
        {
          t: { ko: "선적 전 검품(SGS 등) → 수령·TRACE 완료", en: "Pre-shipment inspection (SGS …) → arrival · TRACE complete" },
          s: { ko: "사진·성적서 확인 후 중도금 40% → 도착 후 잔금 30%", en: "Photos and report checked → 40% → 30% on arrival" },
          time: { ko: "4~8주", en: "4–8 weeks" },
          screenHead: { ko: "검품 · 선적 · 도착 · INSPECTION TO TRACE", en: "INSPECTION TO TRACE · inspection, shipment, arrival" },
          rows: [
            { l: { ko: "검품 성적서", en: "Inspection" }, v: { ko: "수량·포장·라벨·배치 일치 — PASS · 사진 18장", en: "Quantity, packing, label, batch match — PASS · 18 photos" }, ok: true },
            { l: { ko: "선적", en: "Shipment" }, v: { ko: "B/L No. … · 부산 → 자카르타", en: "B/L No. … · Busan → Jakarta" } },
            { l: { ko: "중도금 40%", en: "40% before shipment" }, v: { ko: "검품 성적서 확인 후 지급", en: "Paid after the inspection report is checked" } },
            { l: { ko: "잔금 30%", en: "30% on arrival" }, v: { ko: "도착·수량·품질 확인 후 · TRACE 최종 기록", en: "After arrival, quantity and quality check · TRACE closed" } }
          ],
          checks: [
            { ko: "선적 전 제3자 검품 (SGS·Intertek·CCIC) — 사진·성적서", en: "Third-party pre-shipment inspection (SGS, Intertek, CCIC) — photos and report" },
            { ko: "검품 통과 후 중도금 40%", en: "40% once the inspection has passed" },
            { ko: "도착·수량·품질 확인 후 잔금 30%", en: "30% after arrival and quantity-quality confirmation" },
            { ko: "TRACE 기록 양측 열람 — 수정은 새 항목으로 추가", en: "Both sides read the same TRACE — corrections added as new entries" }
          ],
          duration: { ko: "검품 1~2일 · 선적 2~5주 · 도착 후 잔금 (총 4~8주)", en: "Inspection 1–2 days · transit 2–5 weeks · balance on arrival (4–8 weeks in all)" },
          who: { ko: "제3자 검품기관 성적서 → 바이어 확인 → 단계별 지급", en: "Third-party inspection report → buyer confirms → payment at each stage" }
        }
      ]
    },
    seller: {
      steps: [
        {
          t: { ko: "인콰이어리 수신 & GLEIF 실존 확인", en: "Inquiry received & GLEIF existence check" },
          s: { ko: "AI가 바이어 수요를 정리하고 법인 상태·사업장·사기 위험을 조회", en: "AI summarises the buyer's demand and checks legal status, site and fraud risk" },
          time: { ko: "30분 이내 ~ 2시간", en: "≤ 30 min – 2 h" },
          screenHead: { ko: "바이어 인콰이어리 · GLEIF CHECK", en: "BUYER INQUIRY · GLEIF CHECK" },
          rows: [
            { l: { ko: "바이어", en: "Buyer" }, v: { ko: "인도네시아 · K-뷰티 세럼 3,000 pcs", en: "Indonesia · K-beauty serum 3,000 pcs" } },
            { l: { ko: "희망 인증 · 납기", en: "Certificates · lead time" }, v: { ko: "BPOM · 할랄(BPJPH) · 8주 · 목표 단가 제시", en: "BPOM · halal (BPJPH) · 8 weeks · target price given" } },
            { l: { ko: "GLEIF 법인", en: "GLEIF entity" }, v: { ko: "상태 ACTIVE · LEI …", en: "Status ACTIVE · LEI …" }, ok: true },
            { l: { ko: "주의 점검", en: "Caution check" }, v: { ko: "도메인·연락처 일치 · 사기 패턴 없음", en: "Domain and contacts match · no fraud pattern" } },
            { l: { ko: "예외 시", en: "If a check fails" }, v: { ko: "LEI 미조회·등록상태 비정상 → '주의·미확인' 경고", en: "No LEI or abnormal status → 'caution · not confirmed' flag" } }
          ],
          checks: [
            { ko: "품목·수량·목적국, 희망 인증·납기·목표 단가", en: "Item, quantity, destination, wanted certificates, lead time and target price" },
            { ko: "GLEIF 공개 원장 — 법인 상태 ACTIVE / LAPSED", en: "GLEIF public register — legal status ACTIVE / LAPSED" },
            { ko: "사업장 주소·규모, 도메인·연락처 일치", en: "Business site address and size, domain and contact details match" },
            { ko: "조회 실패·비정상은 '주의·미확인'으로 분리 표시", en: "Lookup failures and abnormal status shown separately as 'caution · not confirmed'" },
            { ko: "수락 / 보류 응답 — 한국 영업시간 30분 내 알림", en: "Accept or hold — alerted within 30 minutes in Korean business hours" }
          ],
          duration: { ko: "접수 즉시 ~ 2시간 (알림은 한국 영업시간 30분 이내)", en: "Immediately – 2 h (alert within 30 minutes in Korean business hours)" },
          who: { ko: "AI 조회 → 담당자 확인. '주의' 표시가 있으면 대표 보고", en: "AI lookup → desk review; a 'caution' flag goes up to the principal" },
          link: { href: "./trade/", text: { ko: "법인 실존 조회 →", en: "Check a legal entity →" } }
        },
        {
          t: { ko: "공급 서류·생산 준비 확인 & NCNDA 체결", en: "Supply documents & production readiness — NCNDA signed" },
          s: { ko: "사업자등록증·공장·인증·MOQ·리드타임 확인 후 NCNDA 서명", en: "Registration, factory, certificates, MOQ and lead time checked, then the NCNDA is signed" },
          time: { ko: "1~2 영업일", en: "1–2 business days" },
          screenHead: { ko: "공급 준비 · NCNDA · READINESS", en: "SUPPLY READINESS · NCNDA" },
          rows: [
            { l: { ko: "사업자등록증", en: "Registration" }, v: { ko: "상호·주소·대표·업종 대조 일치", en: "Name, address, representative and industry matched" }, ok: true },
            { l: { ko: "공장 · 생산", en: "Factory · production" }, v: { ko: "가동 라인 · 실제 MOQ · 리드타임 서면 확인", en: "Running lines · real MOQ and lead time confirmed in writing" } },
            { l: { ko: "수출 서류", en: "Export documents" }, v: { ko: "CoA · SDS · CFS · 시험성적서 · 원산지증명", en: "CoA · SDS · CFS · test reports · certificate of origin" } },
            { l: { ko: "NCNDA", en: "NCNDA" }, v: { ko: "체결 — 우회거래 금지 24개월 · 기밀유지 (서명 후 바이어 정보 제공)", en: "Signed — no circumvention 24 months · confidentiality (buyer details after signature)" }, ok: true }
          ],
          checks: [
            { ko: "사업자등록증·공장 주소·보유 인증서", en: "Business registration, factory address and certificates held" },
            { ko: "실제 MOQ·생산 능력·리드타임 — 서면 확인", en: "Real MOQ, production capacity and lead time confirmed in writing" },
            { ko: "수출 서류(CoA·SDS·CFS·시험성적서·원산지증명)", en: "Export documents (CoA, SDS, CFS, test reports, certificate of origin)" },
            { ko: "NCNDA(우회거래 금지·기밀유지) — 가견적·소개 전에 서명", en: "NCNDA (non-circumvention and confidentiality) signed before the draft PI and introduction" },
            { ko: "확인하지 못한 항목은 '미확인'으로 표기", en: "Anything unchecked stays marked 'not confirmed'" }
          ],
          duration: { ko: "1~2 영업일 (서류 수령 즉시 착수)", en: "1–2 business days (started as soon as documents arrive)" },
          who: { ko: "제조사 담당자 — 서류 제출과 NCNDA 서명. 확인 못한 항목은 대표 보고", en: "The manufacturer's contact submits documents and signs the NCNDA; unchecked items go to the principal" },
          link: { href: "./safety/", text: { ko: "NCNDA · 4단계 안전거래 기준 →", en: "NCNDA · four-step safe-trade standard →" } }
        },
        {
          t: { ko: "AI 가견적(PI) 초안 생성", en: "AI draft PI generated" },
          s: { ko: "출고가·물류·수수료(또는 순마진 50:50)·안전거래 조항 자동 삽입", en: "Ex-works price, freight, fee (or 50:50 net margin), safe-trade clauses inserted" },
          time: { ko: "즉시", en: "Instant" },
          screenHead: { ko: "PI 초안 · DRAFT PI", en: "DRAFT PI · provisional" },
          rows: [
            { l: { ko: "출고가", en: "Ex-works" }, v: { ko: "제조사 출고가 · FOB 부산 · MOQ", en: "Manufacturer ex-works · FOB Busan · MOQ" } },
            { l: { ko: "물류 · 수수료", en: "Freight · fee" }, v: { ko: "분리 표기 — 또는 순마진 50:50", en: "Shown separately — or 50:50 net margin" } },
            { l: { ko: "표준 조항", en: "Clauses" }, v: { ko: "제13조의2 안전거래 · 우회거래 금지", en: "Article 13-2 safe trade · no direct dealing" } },
            { l: { ko: "상태", en: "Status" }, v: { ko: "DRAFT — 대표 승인 대기", en: "DRAFT — awaiting principal approval" } }
          ],
          checks: [
            { ko: "출고가·MOQ·리드타임", en: "Ex-works price, MOQ and lead time" },
            { ko: "물류·수수료 또는 순마진 50:50 구조 분리 표기", en: "Freight and fee, or the 50:50 net-margin structure, shown separately" },
            { ko: "제13조의2 안전거래·우회거래 금지 조항 자동 삽입", en: "Article 13-2 safe-trade and no-direct-dealing clauses inserted" },
            { ko: "상태는 DRAFT — 승인 전 단가·출고 확정 불가", en: "Status DRAFT — no price or release is fixed before approval" }
          ],
          duration: { ko: "즉시 (초안) — 검토는 영업일 1일 이내", en: "Instant (draft) — reviewed within one business day" },
          who: { ko: "아직 아무도 확정하지 않음 — 다음 단계 대표 승인 전까지 초안", en: "Nobody has confirmed yet — a draft until the principal approves in the next step" },
          link: { href: "/terms.html#art13-2", text: { ko: "제13조의2 표준 조항 →", en: "Article 13-2 standard clauses →" } }
        },
        {
          t: { ko: "대표님 최종 승인(PPR)", en: "Principal's final approval (PPR)" },
          s: { ko: "사람 승인 없이는 단가·출고 확정 불가", en: "No unit price or release without a person's approval" },
          time: { ko: "대표 확인 시까지", en: "Until the principal reviews" },
          screenHead: { ko: "대표 승인 카드 · APPROVAL (PPR)", en: "APPROVAL (PPR) · principal card" },
          rows: [
            { l: { ko: "대표 승인 카드", en: "Approval card" }, v: { ko: "합의 항목 7 · 보류 4 (예시)", en: "7 agreed · 4 held (example)" } },
            { l: { ko: "자동 확정 불가", en: "Never auto-confirmed" }, v: { ko: "단가·MOQ·납기·독점·외상 변경", en: "Price, MOQ, lead time, exclusivity, credit changes" } },
            { l: { ko: "승인 시", en: "On approval" }, v: { ko: "확정 PI 발행 · TRACE 기록", en: "Confirmed PI issued · TRACE entry" }, ok: true },
            { l: { ko: "거절·수정 시", en: "On hold or change" }, v: { ko: "AI가 대안을 담아 바이어 측에 회신", en: "AI replies to the buyer side with the alternative" } }
          ],
          checks: [
            { ko: "승인 대상: 단가·MOQ·납기·계약·PI 서명", en: "Approved here: price, MOQ, lead time, contract, PI signature" },
            { ko: "보류 사유가 붙은 항목 확인", en: "Held items with the reason attached" },
            { ko: "승인·보류·거절 모두 기록으로 남음 (Process · Permission · Record)", en: "Approval, hold and refusal all recorded (Process · Permission · Record)" },
            { ko: "대표 승인 전 외부 발송 차단", en: "External sending is blocked until the principal approves" }
          ],
          duration: { ko: "대표 확인 시까지 — 알림 1건으로 올림", en: "Until the principal reviews — raised as a single alert" },
          who: { ko: "제조사 대표 — 사람 승인 없이는 단가·출고 확정 불가", en: "The manufacturer's principal — no price or release without a person's approval" }
        },
        {
          t: { ko: "파일럿 선적 · 대금 수령 · TRACE 기록", en: "Pilot shipment · payment · TRACE record" },
          s: { ko: "30/40/30 분할 정산 및 수정 이력 영구 기록", en: "30/40/30 staged settlement and a permanent revision history" },
          time: { ko: "4~8주", en: "4–8 weeks" },
          screenHead: { ko: "선적 · 정산 · TRACE", en: "SHIPMENT · SETTLEMENT · TRACE" },
          rows: [
            { l: { ko: "입금 ①", en: "Payment ①" }, v: { ko: "30% 계약금 확인 → 생산 시작", en: "30% deposit confirmed → production starts" }, ok: true },
            { l: { ko: "검품 · 선적", en: "Inspection · shipment" }, v: { ko: "성적서 통과 → 선적 → 입금 ② 40%", en: "Report passed → shipment → payment ② 40%" } },
            { l: { ko: "도착 · 잔금", en: "Arrival · balance" }, v: { ko: "도착 확인 → 입금 ③ 30%", en: "Arrival confirmed → payment ③ 30%" } },
            { l: { ko: "TRACE", en: "TRACE" }, v: { ko: "수정 이력 append-only 영구 보존", en: "Revision history kept append-only, for good" } }
          ],
          checks: [
            { ko: "30% 계약금 입금 후 생산 시작", en: "Production starts after the 30% deposit" },
            { ko: "제3자 검품 통과 후 40%", en: "40% after the third-party inspection passes" },
            { ko: "도착·수량·품질 확인 후 30%", en: "30% after arrival and quantity-quality confirmation" },
            { ko: "모든 변경 이력은 새 항목으로 추가 — 덮어쓰지 않음", en: "Every change is added as a new entry — never overwritten" }
          ],
          duration: { ko: "검품 1~2일 · 선적 2~5주 · 도착 후 잔금 (총 4~8주)", en: "Inspection 1–2 days · transit 2–5 weeks · balance on arrival (4–8 weeks in all)" },
          who: { ko: "제3자 검품기관 성적서 → 선적 → 단계별 입금 확인", en: "Third-party inspection report → shipment → payment confirmed at each stage" }
        }
      ]
    }
  };

  var state = { side: "buyer", step: 0, trackerShown: false, trackerRole: "Global buyer" };

  function lang() {
    return document.documentElement.lang === "en" ? "en" : "ko";
  }

  function esc(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  function pad2(n) {
    return n < 10 ? "0" + n : "" + n;
  }

  function cap(s) {
    return s.charAt(0).toUpperCase() + s.slice(1);
  }

  function stepsEl(side) { return document.getElementById("wfSteps" + cap(side)); }
  function detailEl(side) { return document.getElementById("wfDetail" + cap(side)); }
  function panelEl(side) { return document.getElementById("wfPanel" + cap(side)); }
  function tabEl(side) { return document.getElementById("wfTab" + cap(side)); }

  function stepsHtml(side) {
    var lg = lang();
    return DATA[side].steps.map(function (st, i) {
      var on = state.side === side && state.step === i;
      return '<li role="presentation">' +
        '<button type="button" class="wf-step" role="tab" id="wf-' + side + '-step-' + (i + 1) + '"' +
        ' aria-selected="' + (on ? "true" : "false") + '"' +
        ' aria-controls="wfDetail' + cap(side) + '"' +
        ' tabindex="' + (on ? "0" : "-1") + '"' +
        ' data-wf-step="' + i + '">' +
          '<span class="wf-step-top">' +
            '<span class="wf-step-n" aria-hidden="true">' + pad2(i + 1) + '</span>' +
            '<span class="wf-step-time">' + esc(st.time[lg]) + '</span>' +
          '</span>' +
          '<span class="wf-step-t">' + esc(st.t[lg]) + '</span>' +
          '<span class="wf-step-s">' + esc(st.s[lg]) + '</span>' +
        '</button></li>';
    }).join("");
  }

  function detailHtml(side, i) {
    var lg = lang();
    var st = DATA[side].steps[i];
    var rows = st.rows.map(function (r) {
      return '<div class="wf-srow' + (r.ok ? " is-ok" : "") + '">' +
        '<span>' + esc(r.l[lg]) + '</span><b>' + esc(r.v[lg]) + '</b></div>';
    }).join("");
    var checks = st.checks.map(function (c) {
      return '<li>' + esc(c[lg]) + '</li>';
    }).join("");
    var link = st.link
      ? '<a class="wf-link" href="' + st.link.href + '">' + esc(st.link.text[lg]) + '</a>'
      : "";
    return '' +
      '<div class="wf-detail-head">' +
        '<div>' +
          '<p class="wf-detail-k">STEP ' + (i + 1) + ' / 5 · ' + esc(UI.flow[side][lg]) + '</p>' +
          '<h3>' + esc(st.t[lg]) + '</h3>' +
        '</div>' +
      '</div>' +
      '<div class="wf-detail-grid">' +
        '<div class="wf-col wf-col--screen">' +
          '<p class="wf-k">' + esc(UI.screen[lg]) + '</p>' +
          '<div class="wf-screen">' +
            '<div class="wf-screen-bar"><i></i><i></i><i></i><span>' + esc(st.screenHead[lg]) + '</span></div>' +
            '<div class="wf-screen-body">' + rows + '</div>' +
          '</div>' +
        '</div>' +
        '<div class="wf-col wf-col--check">' +
          '<p class="wf-k">' + esc(UI.check[lg]) + '</p>' +
          '<ul class="wf-check">' + checks + '</ul>' +
          link +
        '</div>' +
        '<div class="wf-col wf-col--meta">' +
          '<div class="wf-meta"><p class="wf-k">' + esc(UI.duration[lg]) + '</p>' +
            '<p class="wf-meta-v">' + esc(st.duration[lg]) + '</p></div>' +
          '<div class="wf-meta"><p class="wf-k">' + esc(UI.who[lg]) + '</p>' +
            '<p class="wf-meta-v">' + esc(st.who[lg]) + '</p></div>' +
        '</div>' +
      '</div>';
  }

  function paintSide(side) {
    var sEl = stepsEl(side), dEl = detailEl(side);
    if (!sEl || !dEl) return;
    sEl.setAttribute("aria-label", UI.stepsAria[side][lang()]);
    sEl.innerHTML = stepsHtml(side);
    dEl.innerHTML = detailHtml(side, state.step);
    dEl.setAttribute("aria-labelledby", "wf-" + side + "-step-" + (state.step + 1));
  }

  function paintRoles() {
    ["buyer", "seller"].forEach(function (side) {
      var tab = tabEl(side), panel = panelEl(side);
      if (tab) {
        tab.setAttribute("aria-selected", state.side === side ? "true" : "false");
        tab.setAttribute("tabindex", state.side === side ? "0" : "-1");
      }
      if (panel) panel.hidden = state.side !== side;
    });
  }

  function paintAll() {
    paintRoles();
    paintSide("buyer");
    paintSide("seller");
  }

  function selectSide(side) {
    if (side !== "buyer" && side !== "seller") return;
    state.side = side;
    state.step = 0;
    paintAll();
  }

  function selectStep(i) {
    var n = DATA[state.side].steps.length;
    state.step = ((i % n) + n) % n;
    paintSide(state.side);
  }

  /* ---------- tracker (shown inside the inquiry result panel) ---------- */

  function trackerSide(role) {
    return /manufacturer|supplier/i.test(String(role || "")) ? "seller" : "buyer";
  }

  function renderTracker(role) {
    var box = document.getElementById("wfTrack");
    if (!box) return;
    if (role) state.trackerRole = role;
    var side = trackerSide(state.trackerRole);
    var lg = lang();
    var steps = TRACK[side];

    var bars = steps.map(function (_, i) {
      return '<i class="' + (i === 0 ? "is-done" : i === 1 ? "is-now" : "") + '"></i>';
    }).join("");

    var items = steps.map(function (st, i) {
      var cls = i === 0 ? " is-done" : i === 1 ? " is-now" : "";
      var dot = i === 0 ? "&#10003;" : String(i + 1);
      var label = i === 0 ? UI.stDone[lg] : i === 1 ? UI.stNow[lg] : UI.stWait[lg];
      return '<li class="wf-tstep' + cls + '"' + (i === 1 ? ' aria-current="step"' : "") + '>' +
        '<span class="wf-dot" aria-hidden="true">' + dot + '</span>' +
        '<span class="wf-tx"><b>' + esc(st.t[lg]) + '</b>' +
          '<span class="wf-tx-d">' + esc(st.d[lg]) + '</span></span>' +
        '<span class="wf-tstate">' + esc(label) + '</span></li>';
    }).join("");

    var next = NEXT.map(function (n) { return '<li>' + esc(n[lg]) + '</li>'; }).join("");

    var vt = lg === "ko"
      ? "1단계 완료 · 2단계 진행 중 · 전체 5단계"
      : "Step 1 done · step 2 in progress · 5 steps in all";

    box.innerHTML =
      '<div class="wf-track-head">' +
        '<div>' +
          '<p class="wf-track-k">' + esc(UI.trackK[lg]) + '</p>' +
          '<p class="wf-track-t">' + esc(UI.trackT[lg]) + '</p>' +
        '</div>' +
        '<span class="wf-track-side">' + esc(UI.side[side][lg]) + '</span>' +
      '</div>' +
      '<div class="wf-bar" role="progressbar" aria-valuemin="1" aria-valuemax="5" aria-valuenow="2" aria-valuetext="' + esc(vt) + '">' + bars + '</div>' +
      '<ol class="wf-track-list">' + items + '</ol>' +
      '<div class="wf-next">' +
        '<p class="wf-next-k">' + esc(UI.nextK[lg]) + '</p>' +
        '<ul>' + next + '</ul>' +
      '</div>' +
      '<p class="wf-track-note">' + esc(UI.note[lg]) + '</p>';

    box.hidden = false;
    state.trackerShown = true;
  }

  /* ---------- wiring ---------- */

  function init() {
    var sec = document.getElementById("workflow");
    if (!sec) return;

    paintAll();

    sec.addEventListener("click", function (e) {
      var roleBtn = e.target.closest ? e.target.closest("[data-wf-role]") : null;
      if (roleBtn) { selectSide(roleBtn.getAttribute("data-wf-role")); return; }
      var stepBtn = e.target.closest ? e.target.closest(".wf-step") : null;
      if (stepBtn) { selectStep(parseInt(stepBtn.getAttribute("data-wf-step"), 10) || 0); }
    });

    sec.addEventListener("keydown", function (e) {
      var key = e.key;
      if (key !== "ArrowLeft" && key !== "ArrowRight" && key !== "ArrowUp" && key !== "ArrowDown") return;
      var isPrev = key === "ArrowLeft" || key === "ArrowUp";

      var roleBtn = e.target.closest ? e.target.closest("[data-wf-role]") : null;
      if (roleBtn) {
        e.preventDefault();
        var sides = ["buyer", "seller"];
        var cur = sides.indexOf(roleBtn.getAttribute("data-wf-role"));
        var nextSide = sides[(cur + (isPrev ? sides.length - 1 : 1)) % sides.length];
        selectSide(nextSide);
        var nt = tabEl(nextSide);
        if (nt) nt.focus();
        return;
      }

      var stepBtn = e.target.closest ? e.target.closest(".wf-step") : null;
      if (stepBtn) {
        e.preventDefault();
        selectStep(state.step + (isPrev ? -1 : 1));
        var nb = document.getElementById("wf-" + state.side + "-step-" + (state.step + 1));
        if (nb) nb.focus();
      }
    });

    document.addEventListener("b2b:lang", function () {
      paintAll();
      if (state.trackerShown) renderTracker();
    });
  }

  window.AIDODO_WF = { renderTracker: renderTracker, selectSide: selectSide, selectStep: selectStep };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
