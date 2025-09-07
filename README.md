# Zero‑Touch AI Directory — Vercel & Cloudflare Ready

This repo is ready to deploy to **Vercel** or **Cloudflare Pages** via GitHub Actions.
It also includes a tiny **AI Tools seed** so pages render on first deploy.

## Secrets to set in GitHub → Settings → Secrets and variables → Actions

### Common
- `OPENAI_API_KEY` (optional)
- `AFFILIATE_ID` (your affiliate slug, optional)
- `SITE_BASE_URL` (e.g., `https://yourdomain.com`)

### Vercel (either set all 3, or skip if using Cloudflare)
- `VERCEL_TOKEN`
- `VERCEL_ORG_ID`
- `VERCEL_PROJECT_ID`

### Cloudflare Pages (either set all 3, or skip if using Vercel)
- `CF_API_TOKEN`
- `CF_ACCOUNT_ID`
- `CF_PAGES_PROJECT` (the Pages project name you created, e.g., `ai-directory`)

> The workflow will auto-detect which provider to deploy to based on which secrets are present.

## Quickstart
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python scripts/enrich.py      # uses the included seed at data/items_seed.csv
python scripts/build_index.py
python scripts/sitemap.py
cd site && npm i && npm run build && npm run start
```

## Deploy
Push to GitHub `main` branch. The Action will:
1) Generate data (or you can let the nightly run do it)
2) Build static site
3) Deploy to Vercel **or** Cloudflare Pages (based on configured secrets)

## Notes
- To scrape fresh data nightly, un-comment `python scripts/scrape.py` in the workflow.
- Ads: edit `monetization/ads.txt` and place provider code in `site/components/AdSlot.tsx`.
- Email capture webhook: set `NEWSLETTER_WEBHOOK_URL` env if you use it.
