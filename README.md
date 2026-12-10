# AIDODO Global Trade — K-Beauty & Healthcare B2B Sourcing Desk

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
