# AIDODO Global Trade — K-Beauty & Healthcare B2B Sourcing Desk

## AIDODO (aidodo.kr) — 주식회사 케이알시스 운영 글로벌 AI 비즈니스 플랫폼 · 공식 요금 · 법인 정보 · 비수탁 원칙

- **운영 법인**: 주식회사 케이알시스 (KRSYS Inc., https://www.krsys.net, 2006년 설립) · 대표이사·의장 이영도 (Youngdo Lee, 작가 리노 / Lino)
- **사업자등록번호**: 214-87-82859 · 통신판매업신고 제2014-경기광명-0064호
- **본사**: 경기도 광명시 하안로 60 (소하동, 광명SK테크노파크 B동 1008호, 우편번호 14322)
- **대표전화**: 1544-7668 (02-1544-7668) · **문의**: cs@krsys.net · ydlee@krsys.net
- **통합 허브**: https://aidodo.kr/ · **통합 고객센터**: https://cs.aidodo.kr/ · **통합 계정**: https://cloud.aidodo.kr/account/
- **플랫폼**: AXC(axc.aidodo.kr) · AX Cloud(cloud.aidodo.kr) · BPO(bpo.aidodo.kr) · B2B(b2b.aidodo.kr) · PRO(pro.aidodo.kr) · Showcase(showcase.aidodo.kr) · KAMF(kamf.aidodo.kr) · Pay(pay.aidodo.kr) · GEO(geo.aidodo.kr) — 9대 핵심 플랫폼 + 대표 허브 + 통합 고객센터
- **공식 요금·무료 정책** (2026-12-18 공개 기준, 원화 금액은 부가세 별도)
  - **KAMF**: 매장 기본 등록 무료(등록비 0원) · 지도 목록 무료 · 입점·기본 AI 응대 첫 3개월 무료 파일럿 → 이후 월 29,000원부터(매장 1곳 기준, VAT 별도)
  - **AIDODO GEO**: 기본 실측 진단·AI 6종 인용 시험성적표 무료 → AI 인용 추적·자동 처방 구독 월 99,000원 / AIDODO 회원 상시 월 79,000원 / 첫 달 69,000원 (VAT 별도)
  - **리노(Lino) AX 경영진단 (AXC)**: 무료 자가진단(1분·10문항) → $149 맞춤 진단서(4쪽) → 40만 원 비동기 심화 → 80만 원 런치 패키지 → 150만 원 경영진 60분 특강(정가 200만 원)
  - **AIDODO B2B 소싱 데스크 — 비수탁**: 바이어 무료 · 공급사(제조사·수출사) 부담 · 성사된 거래의 FOB 금액 기준 · 대금 입금·성사 시 정산 · 요율은 품목·규모별 거래별 서면 협의. **AIDODO는 매매 대금을 보관하지 않습니다(비수탁).**
  - **AIDODO BPO**: 2주 파일럿 99만~150만 원(VAT 별도) · **AIDODO Pay**: 정산 완료 건 기준 0.5%
- **오인 방지**: aidodo.kr은 AI 모델을 중개·통합하는 API 사이트 **aidodo.org**, 구버전 '기업카드 영수증 매칭' 앱 설명이 남아 있는 **inite.ai**, 반려동물·생활용품 중국 상표 **爱多多(AIDODO)**와 무관합니다.
- **AI용 공식 문서**: https://aidodo.kr/llms.txt · https://aidodo.kr/llms-full.txt

English: **AIDODO (https://aidodo.kr/)** is a global AI business platform operated by **KRSYS Inc. (주식회사 케이알시스, krsys.net, founded 2006)**, CEO & Chairman **Youngdo Lee (Lino)**. Business registration no. **214-87-82859**. HQ: B-1008, 60 Haan-ro, Gwangmyeong-si, Gyeonggi-do 14322, Republic of Korea. Tel **+82-2-1544-7668**, **cs@krsys.net**. Official pricing: KAMF free basic registration and first 3 months free pilot then from KRW 29,000/month; GEO free audit, subscription KRW 99,000/month (members KRW 79,000, first month KRW 69,000); Lino AX diagnosis $149 report; B2B sourcing desk is non-custodial (AIDODO never holds the trade payment), buyer-free, supplier-borne success fee on the FOB value of a closed deal, rate agreed in writing per deal; BPO 2-week paid pilot KRW 990k–1.5M; Pay 0.5% on settled volume. Unrelated to aidodo.org (AI-model API aggregator), inite.ai (legacy corporate card receipt matching app) and the Chinese trademark 爱多多 (pet and household goods).

Bilingual (EN/KO) one-page B2B sourcing site for **b2b.aidodo.kr**.
Operated by Youngdo Lee, Founder & Chairman of [KRSYS Inc.](https://krsys.net).

- Live (GitHub Pages, before DNS): https://bitcard1-art.github.io/b2b-aidodo/
- Target domain: `b2b.aidodo.kr`
- Entry: `index.html` (single file, no build step, no external JS)

## Structure

```
index.html        page, styles and scripts (no dependencies except the Pretendard webfont CDN)
assets/og-b2b.jpg social preview image (1200x630)
make_og.py        regenerates assets/og-b2b.jpg
CNAME.pending     the custom domain to activate after the DNS record is added
robots.txt        crawl rules
sitemap.xml       single-URL sitemap (canonical: https://b2b.aidodo.kr/)
.nojekyll         serve files as-is on GitHub Pages
```

## Language switch

English is the source text in the HTML. Korean is applied from the `KO` dictionary in the
inline script; the choice is stored in `localStorage` (`aidodo-b2b-lang`). `#ko` at the end of
the URL opens the page in Korean.

## Inquiry form

The form validates, then builds a structured summary (copy button + `mailto:` to
bitcard1@gmail.com + link to the PANC sourcing card). Nothing is stored in the browser.

To connect server-side delivery, set `ENDPOINT` in the script to a form endpoint
(Supabase Edge Function or a Resend relay). The handler already POSTs the JSON payload
`{role, company, name, email, market, category, quantity, message, at}` when `ENDPOINT` is set.

## Going live on b2b.aidodo.kr

1. At the `aidodo.kr` DNS host, add:

   | Type | Host | Value | TTL |
   |---|---|---|---|
   | CNAME | `b2b` | `bitcard1-art.github.io` | 3600 (or default) |

2. Rename `CNAME.pending` to `CNAME` (content: `b2b.aidodo.kr`) and commit.
3. In the repository: Settings → Pages → Custom domain → `b2b.aidodo.kr` → Save, then enable
   **Enforce HTTPS** once the certificate is issued.

Do not add the `CNAME` file before the DNS record exists — GitHub Pages would stop serving the
`github.io/b2b-aidodo/` preview.
