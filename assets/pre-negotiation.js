/* AIDODO Global Trade — AI pre-negotiation (PANC × AI) simulator.
   Hub page only: b2b.aidodo.kr/#pre-negotiation.

   English and Korean are both carried in the data below, so the panel can be
   re-rendered when the hub's KO/EN switch is used (the hub dispatches a
   "b2b:lang" event from its apply()).

   Every figure on this panel is illustrative. Nothing here is a quote, an
   offer or a partner relationship. */
(function () {
  "use strict";

  var root = document.getElementById("pnLab");
  if (!root) return;

  var tabsEl = document.getElementById("pnTabs");
  var partiesEl = document.getElementById("pnParties");
  var controlsEl = document.getElementById("pnControls");
  var logEl = document.getElementById("pnLog");
  var docEl = document.getElementById("pnDoc");
  var replayBtn = document.getElementById("pnReplay");

  var reduceMotion = false;
  try {
    reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  } catch (e) {}

  var lang = document.documentElement.getAttribute("lang") === "ko" ? "ko" : "en";

  /* ---------- text helpers ---------- */
  function bi(en, ko) { return { en: en, ko: ko }; }
  function t(en, ko) { return lang === "ko" ? ko : en; }
  function L(o) {
    if (!o) return "";
    return lang === "ko" ? (o.ko || o.en || "") : (o.en || o.ko || "");
  }
  function commas(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ","); }
  function usd(cents) { return "$" + (cents / 100).toFixed(2); }
  function krw(n) { return "\u20A9" + commas(n); }
  function pad(n) { return n < 10 ? "0" + n : "" + n; }

  var TAG = {
    agree: bi("agreed", "합의"),
    adjust: bi("adjusted", "조정"),
    hold: bi("held", "보류"),
    refuse: bi("refused", "거절")
  };

  /* ============================================================
     Case 1 — K-beauty / supplement export sourcing
     ============================================================ */
  function runKB(s) {
    var qty = +s.qty, price = +s.price, lead = +s.lead;
    var fullReq = s.ship === "full";
    var tier = qty >= 20000 ? "vol" : (qty >= 5000 ? "std" : "trial");
    var list = { trial: 319, std: 295, vol: 272 }[tier];
    /* PPR internal minimum. Used for the decision only — never printed to the
       buyer-supplier log or the agreed page (Defect 1). */
    var floor = { trial: 305, std: 288, vol: 268 }[tier];
    var nextList = { trial: 295, std: 272, vol: 0 }[tier];
    var nextQty = { trial: "5,000", std: "20,000", vol: "" }[tier];
    var q = commas(qty), p = usd(price), li = usd(list);
    var gapList = Math.round((1 - price / list) * 100);
    var log = [], agreed = [], held = [];

    log.push({
      who: "sys", text: bi(
        "Session opened — buyer AI \u2194 Korean manufacturer PANC. Both sides have registered their terms; no human is in the thread.",
        "세션 시작 — 바이어 AI \u2194 한국 제조사 PANC. 양쪽 조건 등록 완료, 대화에 사람 없음.")
    });

    log.push({
      who: "b", text: bi(
        "Terms registered: " + q + " pcs per SKU, target FOB " + p + ", " + lead + " weeks, destination EU, " + (fullReq ? "full delivery by the deadline (no split)" : "split shipment allowed") + ". Refusal line: deposit above 30%, and any MOQ above the quantity asked.",
        "조건 등록: SKU당 " + q + "개, 희망 FOB " + p + ", " + lead + "주, 목적지 EU, " + (fullReq ? "전량 납기 필수(분할 불가)" : "분할 선적 허용") + ". 거절선: 선금 30% 초과, 요청 수량을 넘는 MOQ.")
    });

    log.push({
      who: "s", text: {
        trial: bi("3,000 pcs sits under our 5,000 MOQ — a one-off trial line only: quote " + li + ", 8% over the standard price.",
                  "3,000개는 MOQ 5,000 미달 — 1회 한정 파일럿 라인만 가능합니다. 제시 단가 " + li + ", 표준가 대비 +8%."),
        std: bi("5,000 pcs meets the standard MOQ. Quote " + li + ", standard lead time 45 days.",
                "5,000개는 표준 MOQ 충족입니다. 제시 단가 " + li + ", 표준 리드타임 45일."),
        vol: bi("20,000 pcs is the container tier. Quote " + li + ", 45 days from the price snapshot date.",
                "20,000개는 컨테이너 구간입니다. 제시 단가 " + li + ", 단가표 기준일로부터 45일.")
      }[tier]
    });

    /* unit price — the buyer never sees the internal minimum, only the quote */
    if (price >= floor) {
      var agreedPrice = Math.min(price, list);
      log.push({
        who: "b", text: bi("Target " + p + " against your quote " + li + ". Accept the quote and close the price item.",
                           "희망 " + p + " / 제시 단가 " + li + ". 제시 단가로 수락하고 단가 항목을 닫습니다.")
      });
      log.push({
        who: "s", tag: "agree", text: bi("Accepted at " + usd(agreedPrice) + " FOB per unit on " + q + " pcs.",
                                          usd(agreedPrice) + " FOB, " + q + "개로 수락합니다.")
      });
      agreed.push({ k: bi("Unit price", "단가"), v: bi(usd(agreedPrice) + " FOB per unit", usd(agreedPrice) + " FOB / 개") });
    } else if (price >= floor * 0.9) {
      log.push({
        who: "b", text: bi("Target " + p + " is " + gapList + "% under the quote " + li + ". Does another quantity tier reach it?",
                           "희망 " + p + "은 제시 단가 " + li + "보다 " + gapList + "% 낮습니다. 다른 수량 구간이면 가능합니까?")
      });
      log.push({
        who: "s", tag: "adjust", text: nextList
          ? bi("Not at this quantity. At " + nextQty + " pcs the quote is " + usd(nextList) + "; at " + q + " pcs, " + p + " is under our internal minimum for this tier — a quantity change or the principal's review is needed.",
               "이 수량에서는 불가합니다. " + nextQty + "개 구간이면 " + usd(nextList) + "까지 제시 가능합니다. " + q + "개 구간에서 " + p + "은 내부 최저 기준 미달 — 수량 구간 변경 또는 대표 검토가 필요합니다.")
          : bi("The quote at this quantity is " + li + ". " + p + " is under our internal minimum — a quantity change or the principal's review is needed.",
               "이 구간 제시 단가는 " + li + "입니다. " + p + "은 내부 최저 기준 미달 — 수량 변경 또는 대표 검토가 필요합니다.")
      });
      log.push({
        who: "b", tag: "hold", text: bi("Price goes to the principal; quantity stays as asked.",
                                        "단가를 대표 판단으로 올리고, 수량은 그대로 둡니다.")
      });
      held.push({
        k: bi("Unit price", "단가"),
        v: bi("asked " + p + " — quote " + li + (nextList ? " / " + nextQty + " pcs " + usd(nextList) : ""),
              "희망 " + p + " — 제시 단가 " + li + (nextList ? " / " + nextQty + "개 " + usd(nextList) : "")),
        why: bi("Under the internal minimum for this tier. Principal: move the quantity tier, or review the price.",
                "내부 최저 기준 미달. 대표 판단: 수량 구간 변경 또는 단가 검토.")
      });
    } else {
      log.push({
        who: "b", text: bi("Target " + p + " is " + gapList + "% under the quote " + li + ".", "희망 " + p + "은 제시 단가 " + li + "보다 " + gapList + "% 낮습니다.")
      });
      log.push({
        who: "s", tag: "refuse", text: bi("Refused. No tier reaches " + p + "; the lowest quote is $2.72 at 20,000 pcs. We do not invent a price to keep the file open.",
                                          "거절합니다. 어느 구간에서도 " + p + "은 불가하며, 최저 제시 단가는 20,000개 구간 $2.72입니다. 건을 살리려고 없는 단가를 만들지 않습니다.")
      });
      held.push({
        k: bi("Unit price", "단가"), v: bi("asked " + p + " — refused", "희망 " + p + " — 거절"),
        why: bi("Under every tier's quote. Only a different quantity or specification reopens it.", "모든 구간 제시 단가 미달. 수량이나 사양이 달라져야 다시 열립니다.")
      });
    }

    /* lead time — the buyer's PPR decides whether a split is acceptable (Defect 2) */
    if (lead <= 4) {
      log.push({ who: "b", text: bi("Required date: 4 weeks, " + (fullReq ? "the full " + q + " pcs in one delivery." : "a split is acceptable."),
                                     "희망 납기: 4주, " + (fullReq ? q + "개 전량 일괄." : "분할 가능.")) });
      log.push({
        who: "s", tag: "hold", text: fullReq
          ? bi("Not on the standard line — material and filling take 45 days. 4 weeks exists only as an air split of 3,000 pcs at +$0.18 per unit, and the other 2,000 would land at week 6. Full delivery by week 4 is not a line we run.",
               "표준 라인에서는 불가합니다 — 소재·충전 45일. 4주는 3,000개 한정 항공 분할, 개당 +$0.18로만 가능하고 나머지 2,000개는 6주차에 들어옵니다. 4주 전량 납기는 돌릴 수 있는 라인이 없습니다.")
          : bi("Not on the standard line — material and filling take 45 days. 4 weeks works only as an air split of 3,000 pcs at +$0.18 per unit; the premium is the principal's call.",
               "표준 라인에서는 불가합니다 — 소재·충전 45일. 4주는 3,000개 한정 항공 분할, 개당 +$0.18일 때만 가능하며 할증은 대표 판단입니다.")
      });
      held.push({
        k: bi("Lead time", "납기"),
        v: fullReq ? bi("4 weeks — full delivery, not feasible", "4주 — 전량 필수, 불가")
                   : bi("4 weeks — air split of 3,000 pcs only", "4주 — 3,000개 항공 분할만 가능"),
        why: fullReq ? bi("45-day standard line; no line delivers the full quantity in 4 weeks. Principal: re-plan, or the buyer takes the split.",
                           "표준 45일. 4주에 전량을 내보내는 라인이 없음 — 대표 판단: 납기 재조율 또는 바이어가 분할 수용.")
                     : bi("+$0.18 per unit on 3,000 pcs; the extra freight is the principal's call.", "3,000개 한정 개당 +$0.18. 추가 운임은 대표 판단.")
      });
    } else if (lead <= 6) {
      if (fullReq) {
        log.push({ who: "b", text: bi("6 weeks, full quantity in one delivery — no split accepted.", "6주, 전량 납기 — 분할 선적 불가.") });
        log.push({
          who: "s", tag: "hold", text: bi("The standard line is 45 days, so 6 weeks exists only as 60% at week 4 and 40% at week 8. With full delivery required the AIs do not agree it — it goes to the principal for a lead-time re-plan.",
                                          "표준 라인이 45일이라 6주는 4주차 60%·8주차 40% 분할로만 가능합니다. 전량 필수 조건에서는 AI가 합의하지 않고 대표 승인·납기 재조율로 올립니다.")
        });
        held.push({
          k: bi("Lead time", "납기"), v: bi("6 weeks — full delivery required, not feasible", "6주 — 전량 필수, 불가"),
          why: bi("45-day standard line. Principal: re-plan the lead time, or the buyer takes the split.", "표준 45일. 대표 판단: 납기 재조율 또는 바이어가 분할 수용.")
        });
      } else {
        log.push({
          who: "s", tag: "adjust", text: bi("45 days is standard. To land inside 6 weeks: 60% at week 4, 40% at week 8 — one PO, two shipments.",
                                            "표준은 45일입니다. 6주 안에 넣으려면 1차 60% 4주차, 2차 40% 8주차 — PO 하나, 선적 두 번.")
        });
        log.push({ who: "b", tag: "agree", text: bi("Split shipment accepted — 60% at week 4, 40% at week 8.", "분할 선적 수락 — 4주차 60%, 8주차 40%.") });
        agreed.push({ k: bi("Lead time", "납기"), v: bi("6 weeks — 60% week 4, 40% week 8", "6주 — 4주차 60%, 8주차 40%") });
      }
    } else {
      log.push({ who: "s", tag: "agree", text: bi("8 weeks sits inside the 45-day standard line; the full quantity ships together.", "8주는 45일 표준 라인 안에 들어옵니다. 전량 일괄 선적입니다.") });
      agreed.push({ k: bi("Lead time", "납기"), v: bi("8 weeks — standard 45-day line", "8주 — 표준 45일 라인") });
    }

    /* quantity */
    if (tier === "trial") {
      held.push({
        k: bi("Quantity", "수량"), v: bi("3,000 pcs — trial line", "3,000개 — 파일럿 라인"),
        why: bi("Under the 5,000 MOQ: +8% unit price and a 50% deposit. Needs the principal.", "MOQ 5,000 미달: 단가 +8%, 선금 50%. 대표 확인 필요.")
      });
    } else {
      agreed.push({ k: bi("Quantity", "수량"), v: bi(q + " pcs per SKU", "SKU당 " + q + "개") });
    }

    /* documents and fixed items */
    log.push({
      who: "s", tag: "agree", text: bi("Documents: full INCI, batch CoA, SDS, CFS and ISO 22716. CPNP and the Responsible Person stay in the buyer's name — the desk does not act as RP.",
                                        "서류: 전성분, 배치 CoA, SDS, CFS, ISO 22716 제공. CPNP와 책임자(RP)는 바이어 명의 — 데스크가 RP를 대신하지 않습니다.")
    });
    agreed.push({ k: bi("Documents", "서류"), v: bi("INCI · batch CoA · SDS · CFS · ISO 22716", "전성분 · 배치 CoA · SDS · CFS · ISO 22716") });
    agreed.push({ k: bi("Registration holder", "등록 명의"), v: bi("EU CPNP / RP · US FDA — buyer's name, not the desk", "EU CPNP / RP · 미국 FDA — 바이어 명의, 데스크 대행 없음") });
    agreed.push({ k: bi("Incoterms", "인코텀즈"), v: bi("FOB Busan", "FOB 부산") });
    agreed.push({
      k: bi("Payment", "결제"),
      v: tier === "trial" ? bi("T/T 50% deposit / 50% before shipment", "T/T 50% 선금 / 50% 선적 전")
                          : bi("T/T 30% deposit / 70% before shipment", "T/T 30% 선금 / 70% 선적 전")
    });
    agreed.push({ k: bi("NCNDA", "NCNDA"), v: bi("One page · 24 months after introduction", "1장 · 소개 후 24개월") });

    log.push({ who: "b", text: bi("EU exclusivity for 12 months and 60-day credit are in our terms.", "EU 12개월 독점과 60일 여신을 조건에 넣었습니다.") });
    log.push({
      who: "s", tag: "hold", text: bi("Exclusivity and credit sit outside both AIs' authority. Held for the principal, with the reason written on the page.",
                                       "독점과 여신은 두 AI의 권한 밖입니다. 이유를 붙여 대표 승인 항목으로 올립니다.")
    });
    held.push({ k: bi("Exclusivity", "독점"), v: bi("EU 12 months", "EU 12개월"), why: bi("Principal approval item — never decided by the desk.", "대표 승인 항목 — 데스크가 결정하지 않습니다.") });
    held.push({ k: bi("Credit", "여신"), v: bi("60 days", "60일"), why: bi("Outside the standing trade terms; principal approval.", "표준 거래 조건 밖. 대표 승인.") });

    log.push({
      who: "sys", text: bi("One agreed page generated — " + agreed.length + " agreed · " + held.length + " held or refused · no price invented.",
                           "합의안 1장 생성 — 합의 " + agreed.length + "건 · 보류·거절 " + held.length + "건 · 만들어 낸 단가 없음.")
    });

    return { log: log, agreed: agreed, held: held };
  }

  /* ============================================================
     Case 2 — local venue / agency partnership (group guests)
     ============================================================ */
  function runAG(s) {
    var pax = +s.pax, fee = +s.fee, slot = +s.slot;
    var cap = pax >= 150 ? 22 : (pax >= 60 ? 20 : 18);
    var log = [], agreed = [], held = [];

    log.push({
      who: "sys", text: bi(
        "Session opened — travel agency AI \u2194 venue PANC (spa, Nha Trang). Group guests, fixed slots, one pickup point.",
        "세션 시작 — 여행사 에이전시 AI \u2194 매장 PANC(나트랑 스파). 단체 송객, 고정 슬롯, 픽업 1곳.")
    });

    log.push({
      who: "b", text: bi(
        "Terms registered: " + pax + " guests per month, agency commission " + fee + "%, preferred slot " + pad(slot) + ":00, pickup within 3 km. Refusal line: any charge to the guest above the published menu price.",
        "조건 등록: 월 " + pax + "명, 에이전시 수수료 " + fee + "%, 희망 " + pad(slot) + ":00, 3km 내 픽업. 거절선: 게스트에게 게시 가격을 넘는 추가 청구 없음.")
    });

    log.push({
      who: "s", text: bi(
        "Received. 60-minute course VND 700,000 per guest, no surcharge on the guest. Commission cap at this volume: " + cap + "%. Pickup free, one return trip within 3 km.",
        "접수. 60분 코스 게스트당 VND 700,000, 게스트 추가금 없음. 이 물량의 수수료 상한 " + cap + "%. 픽업은 3km 내 왕복 1회 무료.")
    });

    /* commission */
    if (fee <= cap) {
      log.push({ who: "b", tag: "agree", text: bi(fee + "% is inside the cap. Commission item closed.", fee + "%는 상한 안쪽입니다. 수수료 항목 종료.") });
      agreed.push({ k: bi("Commission", "수수료"), v: bi(fee + "% of the menu price", "게시 가격의 " + fee + "%") });
    } else if (fee <= cap + 3) {
      log.push({ who: "b", text: bi(fee + "% is above the cap of " + cap + "%.", fee + "%는 상한 " + cap + "%를 넘습니다.") });
      log.push({
        who: "s", tag: "adjust", text: bi("The venue holds at " + cap + "% at this volume. Above that only the principal can move it.",
                                          "이 물량에서 매장은 " + cap + "%가 한계입니다. 그 위는 대표만 결정할 수 있습니다.")
      });
      held.push({
        k: bi("Commission", "수수료"), v: bi("asked " + fee + "% — venue cap " + cap + "%", "희망 " + fee + "% — 매장 상한 " + cap + "%"),
        why: bi("Principal decides whether to go above the venue cap.", "매장 상한 초과 여부는 대표 판단.")
      });
    } else {
      log.push({
        who: "s", tag: "refuse", text: bi("Refused. The venue's ceiling is " + cap + "% at this volume; " + fee + "% would put the course under cost. We do not promise a rate the venue has not agreed.",
                                          "거절합니다. 이 물량의 매장 상한은 " + cap + "%이며, " + fee + "%는 코스 원가를 밑돕니다. 매장이 동의하지 않은 요율을 약속하지 않습니다.")
      });
      held.push({
        k: bi("Commission", "수수료"), v: bi("asked " + fee + "% — refused", "희망 " + fee + "% — 거절"),
        why: bi("Above the venue ceiling at this volume.", "이 물량의 매장 상한 초과.")
      });
    }

    /* volume */
    if (pax >= 150) {
      log.push({
        who: "b", text: bi("150 guests a month needs two slots a day.", "월 150명이면 하루 두 슬롯이 필요합니다.")
      });
      log.push({
        who: "s", tag: "hold", text: bi("Two therapists today, six guests at a time. 150 a month needs four therapists and a second room — the venue has to confirm staffing before this is agreed.",
                                        "지금은 테라피스트 2명, 1회 6명입니다. 월 150명은 테라피스트 4명과 방 하나가 더 필요합니다. 인력 확정 전에는 합의할 수 없습니다.")
      });
      held.push({
        k: bi("Volume", "물량"), v: bi("150 guests per month", "월 150명"),
        why: bi("Needs 4 therapists and a second room; venue confirmation pending.", "테라피스트 4명·방 1개 추가 필요. 매장 확정 대기.")
      });
    } else if (pax >= 60) {
      log.push({
        who: "s", tag: "adjust", text: bi("For 60 a month we hold one fixed slot a week — 15 guests, same weekday, booked 14 days ahead.",
                                          "월 60명이면 주 1회 고정 슬롯을 잡습니다 — 15명, 같은 요일, 14일 전 예약.")
      });
      log.push({ who: "b", tag: "agree", text: bi("Fixed weekday accepted.", "요일 고정 수락.") });
      agreed.push({ k: bi("Volume", "물량"), v: bi("60 guests per month — 15 a week, fixed weekday", "월 60명 — 주 15명, 요일 고정") });
    } else {
      log.push({ who: "s", tag: "agree", text: bi("20 guests a month fits the open slots; no fixed weekday needed.", "월 20명은 빈 슬롯에 들어갑니다. 요일 고정 없이 가능합니다.") });
      agreed.push({ k: bi("Volume", "물량"), v: bi("20 guests per month — open slots", "월 20명 — 자유 슬롯") });
    }

    /* slot */
    if (slot >= 18) {
      log.push({ who: "b", text: bi("Preferred slot " + pad(slot) + ":00.", "희망 " + pad(slot) + ":00.") });
      log.push({
        who: "s", tag: "hold", text: bi("17:00–19:00 is the venue's own peak. A group cannot be guaranteed there; 16:00 works, or 18:00 with a 4-week advance booking.",
                                        "17~19시는 매장 자체 성수기입니다. 단체를 그 시간에 확정할 수 없습니다. 16시는 가능하고, 18시는 4주 전 예약이면 가능합니다.")
      });
      held.push({
        k: bi("Time slot", "시간대"), v: bi("18:00 — peak, not confirmed", "18:00 — 성수기, 미확정"),
        why: bi("16:00 alternative, or 18:00 with 4-week advance booking.", "16시 대안, 또는 4주 전 예약 시 18시.")
      });
    } else {
      log.push({ who: "s", tag: "agree", text: bi(pad(slot) + ":00 is open for a group; two therapists, six guests at a time.", pad(slot) + ":00 슬롯은 단체 가능합니다. 테라피스트 2명, 1회 6명.") });
      agreed.push({ k: bi("Time slot", "시간대"), v: bi(pad(slot) + ":00 — 6 guests per turn", pad(slot) + ":00 — 1회 6명") });
    }

    /* fixed items */
    agreed.push({ k: bi("Menu price", "게시 가격"), v: bi("VND 700,000 per guest — no surcharge to the guest", "게스트당 VND 700,000 — 게스트 추가금 없음") });
    agreed.push({ k: bi("Pickup", "픽업"), v: bi("One return trip within 3 km", "3km 내 왕복 1회") });
    agreed.push({ k: bi("Settlement", "정산"), v: bi("Paid on site — the desk holds no funds", "현장 결제 — 데스크는 자금을 보관하지 않음") });
    agreed.push({ k: bi("No-show", "노쇼"), v: bi("Free cancellation 24 hours ahead; 50% same day", "24시간 전 무료 취소, 당일 50%") });
    agreed.push({ k: bi("Guest note", "게스트 안내"), v: bi("English and Korean one-pager", "영문·국문 안내 1장") });

    log.push({ who: "b", text: bi("Six months of area exclusivity and 30-day settlement are in our terms.", "6개월 지역 독점과 30일 후불 정산을 조건에 넣었습니다.") });
    log.push({
      who: "s", tag: "hold", text: bi("Exclusivity and deferred settlement are principal items — the venue AI cannot grant either.",
                                       "독점과 후불 정산은 대표 항목입니다. 매장 AI가 결정할 수 없습니다.")
    });
    held.push({ k: bi("Exclusivity", "독점"), v: bi("Area exclusivity, 6 months", "지역 독점 6개월"), why: bi("Principal approval item.", "대표 승인 항목.") });
    held.push({ k: bi("Settlement", "정산"), v: bi("30-day deferred", "30일 후불"), why: bi("Outside the standing terms; principal approval.", "표준 조건 밖. 대표 승인.") });

    log.push({
      who: "sys", text: bi("One agreed page generated — " + agreed.length + " agreed · " + held.length + " held or refused · no rate promised on the venue's behalf.",
                           "합의안 1장 생성 — 합의 " + agreed.length + "건 · 보류·거절 " + held.length + "건 · 매장 대신 약속한 요율 없음.")
    });

    return { log: log, agreed: agreed, held: held };
  }

  /* ============================================================
     Case 3 — semiconductor parts RFQ (drawing-based)
     ============================================================ */
  function runSEMI(s) {
    var qty = +s.qty, price = +s.price, lead = +s.lead;
    var fullReq = s.ship === "full";
    var tier = qty >= 10000 ? "vol" : (qty >= 2000 ? "std" : "low");
    var list = { low: 8900, std: 7600, vol: 7100 }[tier];
    /* PPR internal minimum — decision input only, never printed (Defect 1). */
    var floor = { low: 8900, std: 7400, vol: 6950 }[tier];
    var nextList = { low: 7600, std: 7100, vol: 0 }[tier];
    var nextQty = { low: "2,000", std: "10,000", vol: "" }[tier];
    var q = commas(qty), p = krw(price), li = krw(list);
    var gapList = Math.round((1 - price / list) * 100);
    var log = [], agreed = [], held = [];

    log.push({
      who: "sys", text: bi(
        "Session opened — equipment maker's procurement AI \u2194 machining and assembly PANC. Quotation basis: drawing Rev.C plus 3D model.",
        "세션 시작 — 장비 제조사 구매 AI \u2194 정밀가공·조립 PANC. 견적 기준: 도면 Rev.C와 3D 모델.")
    });

    log.push({
      who: "b", text: bi(
        "Terms registered: " + q + " pcs per year, target " + p + " per unit, " + lead + " weeks from PO, drawing Rev.C, " + (fullReq ? "full quantity by the deadline (no split)" : "split shipment allowed") + ". Refusal line: any part shipped without a dimensional report.",
        "조건 등록: 연 " + q + "개, 희망 " + p + " / 개, PO 후 " + lead + "주, 도면 Rev.C, " + (fullReq ? "전량 납기 필수(분할 불가)" : "분할 선적 허용") + ". 거절선: 치수 성적서 없는 출하 불가.")
    });

    log.push({
      who: "s", text: {
        low: bi("500 pcs is under our 1,000 MOQ. It runs as a prototype batch: tooling and set-up " + krw(1200000) + " once, " + li + " per unit, 4 weeks.",
                "500개는 MOQ 1,000 미달입니다. 시제품 배치로만 가능: 공구·셋업 " + krw(1200000) + " 1회, 개당 " + li + ", 4주."),
        std: bi("2,000 pcs meets the MOQ. Quote " + li + " per unit; material 4 weeks, machining 2.",
                "2,000개는 MOQ 충족입니다. 제시 단가 " + li + " / 개, 소재 4주 + 가공 2주."),
        vol: bi("10,000 pcs is the annual tier. Quote " + li + ", 10 weeks, shipped in four batches.",
                "10,000개는 연간 구간입니다. 제시 단가 " + li + ", 10주, 4회 분할 출하.")
      }[tier]
    });

    /* unit price */
    if (price >= floor) {
      var agreedPrice = Math.min(price, list);
      log.push({ who: "b", text: bi("Target " + p + " against your quote " + li + ". Accept the quote and close the price item.", "희망 " + p + " / 제시 단가 " + li + ". 제시 단가로 수락하고 단가 항목을 닫습니다.") });
      log.push({ who: "s", tag: "agree", text: bi("Accepted at " + krw(agreedPrice) + " per unit on " + q + " pcs.", krw(agreedPrice) + " / 개, " + q + "개로 수락합니다.") });
      agreed.push({ k: bi("Unit price", "단가"), v: bi(krw(agreedPrice) + " per unit", krw(agreedPrice) + " / 개") });
    } else if (price >= floor * 0.92) {
      log.push({ who: "b", text: bi("Target " + p + " is " + gapList + "% under the quote " + li + ". Does another tier reach it?", "희망 " + p + "은 제시 단가 " + li + "보다 " + gapList + "% 낮습니다. 다른 구간이면 가능합니까?") });
      log.push({
        who: "s", tag: "adjust", text: (nextList
          ? bi("Not at this quantity; at " + nextQty + " pcs the quote is " + krw(nextList) + ". Material is 61% of the price — a 0.2 mm tolerance relaxation on two features would lower it, but " + p + " is under our internal minimum. That is a design decision for the principal and the drawing owner, not the desk.",
               "이 수량에서는 불가하며, " + nextQty + "개 구간이면 " + krw(nextList) + "까지 제시 가능합니다. 원가의 61%가 소재입니다. 도면 두 곳의 공차를 0.2mm 완화하면 낮출 여지가 있지만 " + p + "은 내부 최저 기준 미달 — 설계 판단이라 대표와 도면 소유자 승인 항목입니다.")
          : bi("The quote at this quantity is " + li + ". Material is 61% of the price — a 0.2 mm tolerance relaxation on two features would lower it, but " + p + " is under our internal minimum. That is a design decision for the principal and the drawing owner, not the desk.",
               "이 구간 제시 단가는 " + li + "입니다. 원가의 61%가 소재입니다. 도면 두 곳의 공차를 0.2mm 완화하면 낮출 여지가 있지만 " + p + "은 내부 최저 기준 미달 — 설계 판단이라 대표와 도면 소유자 승인 항목입니다."))
      });
      held.push({
        k: bi("Unit price", "단가"),
        v: bi("asked " + p + " — quote " + li + (nextList ? " / " + nextQty + " pcs " + krw(nextList) : ""),
              "희망 " + p + " — 제시 단가 " + li + (nextList ? " / " + nextQty + "개 " + krw(nextList) : "")),
        why: bi("Under the internal minimum. The 0.2 mm relaxation on two features is a design decision — principal and drawing owner sign it.",
                "내부 최저 기준 미달. 두 곳 공차 0.2mm 완화는 설계 판단 — 대표와 도면 소유자가 승인.")
      });
    } else {
      log.push({ who: "b", text: bi("Target " + p + " is " + gapList + "% under the quote " + li + ".", "희망 " + p + "은 제시 단가 " + li + "보다 " + gapList + "% 낮습니다.") });
      log.push({
        who: "s", tag: "refuse", text: nextList
          ? bi("Refused. At " + q + " pcs the quote is " + li + " (tooling and set-up included); " + p + " is under cost. From " + nextQty + " pcs we can quote " + krw(nextList) + ". No counter at " + p + ".",
               "거절합니다. " + q + "개 구간 제시 단가는 " + li + "(공구·셋업 포함)이며 " + p + "은 원가 이하입니다. " + nextQty + "개부터 " + krw(nextList) + "까지 제시 가능합니다. " + p + "에 대한 역제안은 없습니다.")
          : bi("Refused. The quote at this quantity is " + li + "; " + p + " is under cost. No counter at " + p + ".",
               "거절합니다. 이 구간 제시 단가는 " + li + "이며 " + p + "은 원가 이하입니다. " + p + "에 대한 역제안은 없습니다.")
      });
      held.push({
        k: bi("Unit price", "단가"), v: bi("asked " + p + " — refused", "희망 " + p + " — 거절"),
        why: bi("Under every tier's quote. Volume or tolerance is the only route.", "모든 구간 제시 단가 미달. 수량 또는 공차가 유일한 경로.")
      });
    }

    /* lead time — split shipment is the buyer's PPR condition (Defect 2) */
    if (lead <= 4) {
      log.push({ who: "b", text: bi("4 weeks from PO, " + (fullReq ? "the full quantity in one delivery." : "a split is acceptable."),
                                     "PO 후 4주, " + (fullReq ? "전량 일괄." : "분할 가능.")) });
      log.push({
        who: "s", tag: "hold", text: fullReq
          ? bi("Material alone is 4 weeks on the standard route, so 4 weeks covers only 60% with expedited material — " + krw(180000) + " per batch extra — and the balance lands at week 6. Full delivery by week 4 is not a schedule we run.",
               "표준 경로에서 소재만 4주입니다. 4주에는 특급 소재(배치당 " + krw(180000) + " 추가)로 1차 60%까지이고 나머지는 6주차입니다. 4주 전량 납기는 돌릴 수 있는 일정이 없습니다.")
          : bi("Material alone is 4 weeks. With expedited material — " + krw(180000) + " per batch extra — 60% lands at week 4 and 40% at week 6; the premium is the principal's call.",
               "소재만 4주입니다. 특급 소재(배치당 " + krw(180000) + " 추가)면 1차 60% 4주차, 2차 40% 6주차가 가능하며 할증은 대표 판단입니다.")
      });
      held.push({
        k: bi("Lead time", "납기"),
        v: fullReq ? bi("4 weeks — full delivery, not feasible", "4주 — 전량 필수, 불가")
                   : bi("4 weeks — 60% week 4, 40% week 6 with expedited material", "4주 — 특급 소재로 1차 60% 4주차, 2차 40% 6주차"),
        why: bi(krw(180000) + " per batch extra; the premium and the line reservation are the principal's call.", "배치당 " + krw(180000) + " 추가. 할증과 라인 확보는 대표 판단.")
      });
    } else if (lead <= 6) {
      if (fullReq) {
        log.push({ who: "b", text: bi("6 weeks, full quantity in one delivery — no split accepted.", "6주, 전량 납기 — 분할 선적 불가.") });
        log.push({
          who: "s", tag: "hold", text: bi("Material 4 weeks plus machining 2 means week 6 carries about 60% of the lot, with the rest at week 8. Full delivery by week 6 needs the machining line reserved ahead — that is outside the AIs' authority, so it goes to the principal.",
                                          "소재 4주 + 가공 2주라 6주차에는 60% 정도까지이고 나머지는 8주차입니다. 6주 전량은 가공 라인을 미리 잡아야 해서 두 AI의 권한 밖 — 대표 승인·납기 재조율로 올립니다.")
        });
        held.push({
          k: bi("Lead time", "납기"), v: bi("6 weeks — full delivery required, not feasible", "6주 — 전량 필수, 불가"),
          why: bi("Week 6 carries 60%; the balance is week 8. Principal: reserve line capacity, or the buyer takes the split.", "6주차 60%, 나머지 8주차. 대표 판단: 라인 확보 또는 바이어가 분할 수용.")
        });
      } else {
        log.push({ who: "s", tag: "agree", text: bi("6 weeks: 60% at week 6 after material and first machining, 40% at week 8 — one PO, two shipments.", "6주: 소재·1차 가공 후 1차 60% 6주차, 2차 40% 8주차 — PO 하나, 출하 두 번.") });
        log.push({ who: "b", tag: "agree", text: bi("Split shipment accepted.", "분할 선적 수락.") });
        agreed.push({ k: bi("Lead time", "납기"), v: bi("6 weeks — 60% week 6, 40% week 8", "6주 — 1차 60% 6주차, 2차 40% 8주차") });
      }
    } else {
      if (fullReq) {
        log.push({ who: "s", tag: "agree", text: bi("10 weeks covers the full quantity in one release — the four-batch pattern is not needed.", "10주면 전량 일괄 출하가 가능합니다. 4회 분할은 필요 없습니다.") });
        agreed.push({ k: bi("Lead time", "납기"), v: bi("10 weeks — full quantity, one release", "10주 — 전량 일괄") });
      } else {
        log.push({ who: "s", tag: "agree", text: bi("10 weeks allows the four-batch release pattern.", "10주면 4회 분할 출하 일정이 가능합니다.") });
        agreed.push({ k: bi("Lead time", "납기"), v: bi("10 weeks — four batches", "10주 — 4회 분할") });
      }
    }

    if (tier === "low") {
      held.push({
        k: bi("Quantity", "수량"), v: bi("500 pcs — prototype batch", "500개 — 시제품 배치"),
        why: bi("Under the 1,000 MOQ: " + krw(1200000) + " tooling once, 4 weeks. Principal decides.", "MOQ 1,000 미달: 공구·셋업 " + krw(1200000) + " 1회, 4주. 대표 판단.")
      });
    } else {
      agreed.push({ k: bi("Quantity", "수량"), v: bi(q + " pcs per year", "연 " + q + "개") });
    }

    log.push({
      who: "s", tag: "agree", text: bi("With each batch: dimensional report, material certificate, FAI on the first article. Drawings travel under the 24-month NCNDA only.",
                                        "배치마다 치수 성적서·재질 증명·초물 FAI를 첨부합니다. 도면은 24개월 NCNDA 아래에서만 오갑니다.")
    });
    agreed.push({ k: bi("Quality documents", "품질 서류"), v: bi("Dimensional report · material certificate · FAI", "치수 성적서 · 재질 증명 · FAI") });
    agreed.push({ k: bi("Drawing basis", "도면 기준"), v: bi("Rev.C + 3D model", "Rev.C + 3D 모델") });
    agreed.push({ k: bi("Incoterms", "인코텀즈"), v: bi("FOB Busan", "FOB 부산") });
    agreed.push({ k: bi("NCNDA", "NCNDA"), v: bi("One page · 24 months · drawings only inside it", "1장 · 24개월 · 도면은 그 안에서만") });

    log.push({ who: "b", text: bi("12-month exclusivity on the EOL replacement and 90-day credit are in our terms.", "EOL 대체품 12개월 독점과 90일 여신을 조건에 넣었습니다.") });
    log.push({
      who: "s", tag: "hold", text: bi("Exclusivity and credit are principal items; nothing here is agreed by the AIs.", "독점과 여신은 대표 항목입니다. AI가 합의하지 않습니다.")
    });
    held.push({ k: bi("Exclusivity", "독점"), v: bi("EOL replacement, 12 months", "EOL 대체품 12개월"), why: bi("Principal approval item.", "대표 승인 항목.") });
    held.push({ k: bi("Credit", "여신"), v: bi("90 days", "90일"), why: bi("Beyond 60 days — principal approval by rule.", "60일 초과 — 원칙상 대표 승인.") });

    log.push({
      who: "sys", text: bi("One agreed page generated — " + agreed.length + " agreed · " + held.length + " held or refused · drawing still under NCNDA.",
                           "합의안 1장 생성 — 합의 " + agreed.length + "건 · 보류·거절 " + held.length + "건 · 도면은 여전히 NCNDA 아래.")
    });

    return { log: log, agreed: agreed, held: held };
  }

  /* ============================================================
     Cases
     ============================================================ */
  var CASES = [
    {
      id: "kbeauty", code: "KB",
      tab: bi("K-Beauty & supplement export sourcing", "K-뷰티·건기식 수출 소싱"),
      tabSub: bi("Overseas buyer AI \u2194 Korean manufacturer PANC", "해외 바이어 AI \u2194 한국 제조사 PANC"),
      title: bi("K-beauty export sourcing — one agreed page", "K-뷰티 수출 소싱 — 합의안 1장"),
      buyer: { name: bi("Buyer AI", "바이어 AI"), detail: bi("EU importer · derma line", "EU 수입사 · 더마 라인") },
      seller: { name: bi("Manufacturer PANC", "제조사 PANC"), detail: bi("Korean OEM · cosmetics", "한국 OEM · 화장품") },
      controls: [
        { key: "qty", label: bi("Quantity per SKU", "SKU당 수량"), options: [
          { v: "3000", label: bi("3,000 pcs — trial line", "3,000개 — 테스트 라인") },
          { v: "5000", label: bi("5,000 pcs — standard MOQ", "5,000개 — 표준 MOQ") },
          { v: "20000", label: bi("20,000 pcs — container", "20,000개 — 컨테이너") }
        ] },
        { key: "price", label: bi("Target FOB price / unit", "희망 FOB 단가 / 개"), options: [
          { v: "210", label: bi("USD 2.10", "USD 2.10") },
          { v: "260", label: bi("USD 2.60", "USD 2.60") },
          { v: "295", label: bi("USD 2.95", "USD 2.95") }
        ] },
        { key: "lead", label: bi("Required lead time", "희망 납기"), options: [
          { v: "4", label: bi("4 weeks", "4주") },
          { v: "6", label: bi("6 weeks", "6주") },
          { v: "8", label: bi("8 weeks", "8주") }
        ] },
        {
          key: "ship", type: "seg",
          label: bi("Buyer PPR · delivery condition", "바이어 PPR · 납기 조건"),
          hint: bi("Decides the 6-week case: a split can be agreed; full delivery cannot and is held for the principal.",
                   "6주 이하에서 갈립니다 — 분할이면 합의, 전량 필수면 생산이 불가해 대표 보류로 올라갑니다."),
          options: [
            { v: "split", label: bi("Split shipment allowed", "분할 선적 허용") },
            { v: "full", label: bi("Full delivery by deadline", "전량 납기 필수") }
          ]
        }
      ],
      initial: { qty: "5000", price: "260", lead: "6", ship: "split" },
      run: runKB
    },
    {
      id: "venue", code: "AG",
      tab: bi("Local venue & agency partnership", "현지 매장·에이전시 제휴"),
      tabSub: bi("Travel agency AI \u2194 venue PANC · group guests", "여행사 에이전시 PANC \u2194 매장 PANC · 단체 송객"),
      title: bi("Group guests, one venue — one agreed page", "단체 송객, 매장 한 곳 — 합의안 1장"),
      buyer: { name: bi("Agency AI", "에이전시 AI"), detail: bi("Travel agency · group bookings", "여행사 · 단체 예약") },
      seller: { name: bi("Venue PANC", "매장 PANC"), detail: bi("Spa · Nha Trang", "스파 · 나트랑") },
      controls: [
        { key: "pax", label: bi("Guests per month", "월 송객 인원"), options: [
          { v: "20", label: bi("20 guests", "20명") },
          { v: "60", label: bi("60 guests", "60명") },
          { v: "150", label: bi("150 guests", "150명") }
        ] },
        { key: "fee", label: bi("Agency commission", "에이전시 수수료"), options: [
          { v: "15", label: bi("15%", "15%") },
          { v: "20", label: bi("20%", "20%") },
          { v: "25", label: bi("25%", "25%") }
        ] },
        { key: "slot", label: bi("Preferred time slot", "희망 시간대"), options: [
          { v: "10", label: bi("10:00", "10:00") },
          { v: "14", label: bi("14:00", "14:00") },
          { v: "18", label: bi("18:00", "18:00") }
        ] }
      ],
      initial: { pax: "60", fee: "20", slot: "14" },
      run: runAG
    },
    {
      id: "parts", code: "SP",
      tab: bi("Semiconductor parts RFQ", "반도체 부품·소재 견적"),
      tabSub: bi("Procurement AI \u2194 machining PANC · drawing Rev.C", "구매 AI \u2194 가공 PANC · 도면 Rev.C"),
      title: bi("Drawing Rev.C, quoted — one agreed page", "도면 Rev.C 견적 — 합의안 1장"),
      buyer: { name: bi("Procurement AI", "구매 AI"), detail: bi("Equipment maker · Korea", "장비 제조사 · 한국") },
      seller: { name: bi("Parts PANC", "부품·가공 PANC"), detail: bi("Precision machining · assembly", "정밀가공 · 조립") },
      controls: [
        { key: "qty", label: bi("Quantity per year", "연간 수량"), options: [
          { v: "500", label: bi("500 pcs — prototype", "500개 — 시제품") },
          { v: "2000", label: bi("2,000 pcs", "2,000개") },
          { v: "10000", label: bi("10,000 pcs — annual tier", "10,000개 — 연간 구간") }
        ] },
        { key: "price", label: bi("Target unit price", "희망 단가"), options: [
          { v: "8400", label: bi("\u20A98,400", "\u20A98,400") },
          { v: "7600", label: bi("\u20A97,600", "\u20A97,600") },
          { v: "6900", label: bi("\u20A96,900", "\u20A96,900") }
        ] },
        { key: "lead", label: bi("Lead time from PO", "PO 후 납기"), options: [
          { v: "4", label: bi("4 weeks", "4주") },
          { v: "6", label: bi("6 weeks", "6주") },
          { v: "10", label: bi("10 weeks", "10주") }
        ] },
        {
          key: "ship", type: "seg",
          label: bi("Buyer PPR · delivery condition", "바이어 PPR · 납기 조건"),
          hint: bi("Decides the short deadlines: a split can be agreed; full delivery inside 6 weeks is held for the principal.",
                   "짧은 납기에서 갈립니다 — 분할이면 합의, 6주 내 전량은 대표 보류로 올라갑니다."),
          options: [
            { v: "split", label: bi("Split shipment allowed", "분할 선적 허용") },
            { v: "full", label: bi("Full delivery by deadline", "전량 납기 필수") }
          ]
        }
      ],
      initial: { qty: "2000", price: "7600", lead: "6", ship: "split" },
      run: runSEMI
    }
  ];

  /* ============================================================
     State
     ============================================================ */
  var current = 0;
  var stateByCase = {};
  var timers = [];
  var animateNext = !reduceMotion;
  var started = false;

  function selOf(c) {
    if (!stateByCase[c.id]) {
      var st = {};
      Object.keys(c.initial).forEach(function (k) { st[k] = c.initial[k]; });
      stateByCase[c.id] = st;
    }
    return stateByCase[c.id];
  }

  function clearTimers() {
    timers.forEach(function (id) { clearTimeout(id); });
    timers = [];
  }

  /* ---------- small DOM helpers ---------- */
  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  }

  /* ---------- tabs ---------- */
  function renderTabs() {
    tabsEl.innerHTML = "";
    CASES.forEach(function (c, i) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "pn-tab";
      b.setAttribute("role", "tab");
      b.setAttribute("aria-selected", i === current ? "true" : "false");
      b.appendChild(el("span", "pn-tab-n", t("Case", "사례") + " 0" + (i + 1)));
      b.appendChild(el("span", "pn-tab-t", L(c.tab)));
      b.appendChild(el("span", "pn-tab-s", L(c.tabSub)));
      b.addEventListener("click", function () {
        if (i === current) return;
        current = i;
        animateNext = !reduceMotion;
        paint();
      });
      tabsEl.appendChild(b);
    });
  }

  /* ---------- parties ---------- */
  function partyEl(p, side) {
    var wrap = el("div", "pn-party pn-party--" + side);
    wrap.appendChild(el("b", null, L(p.name)));
    wrap.appendChild(el("span", null, L(p.detail)));
    return wrap;
  }

  function renderParties(c) {
    partiesEl.innerHTML = "";
    partiesEl.appendChild(partyEl(c.buyer, "b"));
    partiesEl.appendChild(el("span", "pn-vs", "AI \u21C4 AI"));
    partiesEl.appendChild(partyEl(c.seller, "s"));
  }

  /* ---------- controls ---------- */
  function renderControls(c, sel) {
    controlsEl.innerHTML = "";
    c.controls.forEach(function (ctl) {
      var seg = ctl.type === "seg";
      var wrap = el("div", "pn-ctl" + (seg ? " pn-ctl--seg" : ""));
      var id = "pn_" + c.id + "_" + ctl.key;

      if (seg) {
        /* two-way PPR switch: radios styled as a segmented control */
        var cap = el("span", "pn-ctl-lab", L(ctl.label));
        cap.id = id + "_lab";
        var grp = el("div", "pn-seg");
        grp.setAttribute("role", "radiogroup");
        grp.setAttribute("aria-labelledby", cap.id);
        ctl.options.forEach(function (o) {
          var bid = id + "_" + o.v;
          var input = document.createElement("input");
          input.type = "radio";
          input.name = id;
          input.id = bid;
          input.value = o.v;
          input.checked = String(sel[ctl.key]) === String(o.v);
          var lb = document.createElement("label");
          lb.setAttribute("for", bid);
          lb.textContent = L(o.label);
          input.addEventListener("change", function () {
            if (!input.checked) return;
            sel[ctl.key] = o.v;
            animateNext = !reduceMotion;
            paint();
          });
          grp.appendChild(input);
          grp.appendChild(lb);
        });
        wrap.appendChild(cap);
        wrap.appendChild(grp);
        if (ctl.hint) wrap.appendChild(el("p", "pn-ctl-hint", L(ctl.hint)));
        controlsEl.appendChild(wrap);
        return;
      }

      var lab = el("label", null, L(ctl.label));
      lab.setAttribute("for", id);
      var s = document.createElement("select");
      s.id = id;
      ctl.options.forEach(function (o) {
        var op = document.createElement("option");
        op.value = o.v;
        op.textContent = L(o.label);
        if (String(o.v) === String(sel[ctl.key])) op.selected = true;
        s.appendChild(op);
      });
      s.addEventListener("change", function () {
        sel[ctl.key] = s.value;
        animateNext = !reduceMotion;
        paint();
      });
      wrap.appendChild(lab);
      wrap.appendChild(s);
      controlsEl.appendChild(wrap);
    });
  }

  /* ---------- log ---------- */
  function renderLog(lines, animate) {
    clearTimers();
    logEl.innerHTML = "";
    var step = animate ? 90 : 0;
    lines.forEach(function (line, i) {
      var li = document.createElement("li");
      li.className = "pn-line";
      var who = el("span", "pn-who pn-who--" + line.who,
        line.who === "b" ? t("BUYER", "바이어") : line.who === "s" ? t("SUPPLIER", "공급사") : t("SESSION", "세션"));
      var txt = el("span", "pn-txt", L(line.text));
      if (line.tag) {
        txt.appendChild(document.createTextNode(" "));
        txt.appendChild(el("span", "pn-tag pn-tag--" + line.tag, L(TAG[line.tag])));
      }
      li.appendChild(who);
      li.appendChild(txt);
      logEl.appendChild(li);
      if (step) {
        timers.push(setTimeout(function () { li.classList.add("is-in"); }, 40 + i * step));
      } else {
        li.classList.add("is-in");
      }
    });
    logEl.scrollTop = 0;
  }

  /* ---------- deterministic hash over the English thread ---------- */
  function hashStr(str) {
    var h1 = 0x811c9dc5, h2 = 0x9e3779b9, i, c;
    for (i = 0; i < str.length; i++) {
      c = str.charCodeAt(i);
      h1 = ((h1 ^ c) * 0x01000193) >>> 0;
      h2 = ((h2 ^ c) * 0x85ebca6b) >>> 0;
    }
    return (("00000000" + h1.toString(16)).slice(-8) + ("00000000" + h2.toString(16)).slice(-8)).toUpperCase();
  }

  function fmtStamp(d) {
    var off = -d.getTimezoneOffset() / 60;
    return d.getFullYear() + "-" + pad(d.getMonth() + 1) + "-" + pad(d.getDate()) + " " +
      pad(d.getHours()) + ":" + pad(d.getMinutes()) + " (UTC" + (off >= 0 ? "+" : "") + off + ")";
  }

  /* ---------- agreement one-pager ---------- */
  function renderDoc(c, sel, res) {
    var seed = c.id + "|" + JSON.stringify(sel) + "|" + res.log.map(function (l) { return l.text.en || ""; }).join("|");
    var h = hashStr(seed);
    var now = new Date();
    var docNo = "PN-" + String(now.getFullYear()).slice(2) + pad(now.getMonth() + 1) + pad(now.getDate()) + "-" + c.code + "-" + h.slice(0, 4);

    docEl.innerHTML = "";

    var head = el("div", "pn-doc-head");
    var headL = el("div", "pn-doc-head-l");
    headL.appendChild(el("p", "pn-doc-kicker", t("For the principal · AI pre-negotiation", "대표님 승인 요청 · AI 사전 조율")));
    headL.appendChild(el("h3", null, L(c.title)));
    headL.appendChild(el("p", "pn-doc-meta",
      docNo + " · " + fmtStamp(now) + " · " + L(c.buyer.name) + " \u2194 " + L(c.seller.name) +
      " · " + t(res.log.length + " log lines · 0 human interventions", "로그 " + res.log.length + "줄 · 사람 개입 0")));
    head.appendChild(headL);
    head.appendChild(el("span", "pn-doc-badge", t("Awaiting both principals", "양쪽 대표 승인 대기")));
    docEl.appendChild(head);

    var cols = el("div", "pn-doc-cols");

    function sec(title, count, mod, rows, isHeld) {
      var s = el("section", "pn-doc-sec" + (mod ? " pn-doc-sec--" + mod : ""));
      var hd = el("h4", null, null);
      hd.appendChild(el("i", isHeld ? "warn" : "ok"));
      hd.appendChild(document.createTextNode(title + " "));
      hd.appendChild(el("span", null, String(count)));
      s.appendChild(hd);
      var dl = document.createElement("dl");
      rows.forEach(function (r) {
        var row = document.createElement("div");
        row.appendChild(el("dt", null, L(r.k)));
        var dd = document.createElement("dd");
        dd.appendChild(document.createTextNode(L(r.v)));
        if (r.why) dd.appendChild(el("em", null, L(r.why)));
        row.appendChild(dd);
        dl.appendChild(row);
      });
      s.appendChild(dl);
      return s;
    }

    cols.appendChild(sec(t("Agreed items", "합의 항목"), res.agreed.length, "", res.agreed, false));
    cols.appendChild(sec(t("Held & refused", "보류·거절 항목"), res.held.length, "held", res.held, true));
    docEl.appendChild(cols);

    var trace = el("div", "pn-doc-trace");
    trace.appendChild(el("span", "pn-trace-k", "TRACE"));
    trace.appendChild(el("code", null, docNo + " · SHA " + h));
    trace.appendChild(el("span", "pn-trace-note", t(
      "Hash computed in this page from the visible thread. In a real file every line is written to the TRACE log.",
      "이 화면에 보이는 대화로 계산한 값입니다. 실제 건에서는 모든 줄이 TRACE 기록에 남습니다.")));
    docEl.appendChild(trace);

    docEl.appendChild(el("p", "pn-doc-sign", t(
      "The decision stays with a person: both principals approve, then — and only then — do contract and proforma invoice follow.",
      "결정은 사람 몫입니다. 양쪽 대표가 승인해야 그다음에 계약과 프로포마 인보이스로 넘어갑니다.")));
  }

  /* ---------- paint ---------- */
  function paint() {
    var c = CASES[current];
    var sel = selOf(c);
    renderTabs();
    renderParties(c);
    renderControls(c, sel);
    var res = c.run(sel);
    renderLog(res.log, animateNext);
    renderDoc(c, sel, res);
    animateNext = false;
  }

  /* ---------- events ---------- */
  document.addEventListener("b2b:lang", function (e) {
    var next = (e && e.detail && e.detail.lang) || document.documentElement.getAttribute("lang") || "en";
    lang = next === "ko" ? "ko" : "en";
    paint();
  });

  if (replayBtn) {
    replayBtn.addEventListener("click", function () {
      animateNext = !reduceMotion;
      paint();
    });
  }

  /* ---------- first run: on first sight of the panel ---------- */
  function start() {
    if (started) return;
    started = true;
    paint();
  }

  if ("IntersectionObserver" in window && !reduceMotion) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          io.disconnect();
          start();
        }
      });
    }, { rootMargin: "0px 0px -15% 0px", threshold: 0.05 });
    io.observe(root);
    // Safety net: render anyway if the observer never fires.
    timers.push(setTimeout(start, 2500));
  } else {
    start();
  }
})();
