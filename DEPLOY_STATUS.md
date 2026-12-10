# b2b.aidodo.kr — build & deployment status (2026-12-11)

## Live now (preview)

- **https://aidodo.kr/b2b/** — HTTP 200, EN/KO toggle, RFQ form verified in a browser
- **https://aidodo.kr/b2b/#ko** — opens directly in Korean
- Deployed as the folder `b2b/` in the existing `bitcard1-art/aidodo-lino` repository (commit `8659ee6`), so it is served by the same GitHub Pages site that serves `aidodo.kr`.

## Why not a separate repository (as planned)

`bitcard1-art/b2b-aidodo` could not be created. The GitHub connection used here can push to the
existing repositories (admin on `aidodo-lino`) but cannot create a new repository:

- `gh repo create bitcard1-art/b2b-aidodo --public` → `GraphQL: Resource not accessible by integration (createRepository)`
- `POST /user/repos` → `403 Resource not accessible by integration`

Publishing under the already agreed interim path (`aidodo.kr/b2b/`, the option the user chose between
in the 2026-12-11 01:40 conversation) keeps the site live and testable in the meantime.

## To finish on b2b.aidodo.kr

1. **Create the empty public repo** (2 clicks, by the user):
   https://github.com/new → Owner `bitcard1-art` → name `b2b-aidodo` → Public → **without** README/license → Create.
   (Or grant the Pickle GitHub App "Administration" repository permission, which allows repository creation.)
2. **Push the prepared repo** — `work/b2b-aidodo/` is already a git repository with a commit and no remote:
   ```
   cd work/b2b-aidodo
   git remote add origin https://github.com/bitcard1-art/b2b-aidodo.git
   git push -u origin main
   gh api -X POST /repos/bitcard1-art/b2b-aidodo/pages -f "source[branch]=main" -f "source[path]=/"
   ```
3. **DNS at the aidodo.kr host**:
   | Type | Host | Value | TTL |
   |---|---|---|---|
   | CNAME | `b2b` | `bitcard1-art.github.io` | default |
4. Rename `CNAME.pending` → `CNAME` in the new repo (content `b2b.aidodo.kr`), then set
   Settings → Pages → Custom domain → `b2b.aidodo.kr`, and enable **Enforce HTTPS** once the certificate is issued.
5. Optionally remove the interim copy: `git rm -r b2b && git commit -m "remove interim /b2b/ preview"`.

## Known follow-ups

- **Email delivery (Resend)**: the form validates, builds the structured summary, offers copy,
  `mailto:bitcard1@gmail.com`, and the PANC card link. Real submission needs either a Supabase
  Edge Function / form endpoint (set `ENDPOINT` in the inline script — the handler already POSTs
  `{role, company, name, email, market, category, quantity, message, at}`) or a Resend relay.
- **Supabase**: a table for inquiries (`id, created_at, role, company, name, email, market, category, quantity, message, source, ua`) plus the same endpoint.
- **Sender address**: `bitcard1@gmail.com` is used as the fallback. Once `@aidodo.kr` is verified in
  Resend, switch the visible address to `b2b@aidodo.kr` (or `trade@aidodo.kr`).
- **OG image**: `assets/og-b2b.jpg` is referenced as `https://b2b.aidodo.kr/assets/og-b2b.jpg`, so it
  resolves only after step 3–4. At `/b2b/` it is reachable at `/b2b/assets/og-b2b.jpg`.
- Content: no FOB price, no MOQ figure and no supplier name is published anywhere on the page, as required.
