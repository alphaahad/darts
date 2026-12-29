# Darts website

A static site built by `scripts/build_site.py` (Python standard library only, no dependencies).

## Build

From the repository root:

```
python scripts/build_site.py              # public build: approved skills only
python scripts/build_site.py --preview    # also skills awaiting human sign-off, clearly marked
python scripts/build_site.py --sample     # preview, plus batch candidates as sample data
```

The site is written to `site/dist/` (git-ignored). `--preview` falls back to sample data from `candidates/batch-*/batch.json` if fewer than 5 skills are found.

## Preview

```
cd site/dist
python -m http.server 8000 --bind 127.0.0.1
```

Then open http://127.0.0.1:8000/. Search loads `search-index.json`, so it needs a server; opening files directly will not search.

## What goes in

- `skills/*/source.json` and each skill folder: one page per skill, plus `downloads/<id>.zip`. The zip holds the skill folder exactly as reviewed (without `source.json`) and a generated `CREDITS.txt`, as CREDITS.md section 4 requires.
- `taxonomy/taxonomy.json`: market and role pages, and the facet filters.
- `site/src/templates/*.html`: hand-written page templates (`string.Template`, `$name` placeholders; write `$$` for a literal dollar sign). `for-<segment>.html` files become `/for/<segment>/` landing pages.
- `site/src/i18n/<lang>/<segment>.html` + `site/src/i18n/meta.json`: translated starter landing pages (`es`, `fr`, `de`, `hi`, `pt` for `everyday`, `job-seekers`, and `teachers`) rendered to `/for/<segment>/<lang>/` with `<html lang>`, language switcher pills, and `hreflang` alternates. Skill instructions and author credits stay in their reviewed English form.
- `site/src/clients.json`: client setup snippets rendered to `/clients/<id>/`.
- `kits/*.json`: 12 kit definitions rendered to `/kits/<id>/` plus `downloads/dart-kit-<id>.zip`.
- `signatures/registry.json` and `keys/`: copied to `/signatures/<id>.json` and `/keys/` when present.
- Generated pages: `/proof/`, `/stats/`, `/policy/` (with `class-a-only.json`, `no-network.json`, `permissive-licences.json`), `/developers/`, plus SEO/GEO artifacts (`/sitemap.xml` with `<lastmod>`, `/robots.txt`, `/llms.txt`, `/llms-full.txt`, IndexNow key file, JSON-LD structured data, and `og-card.png`).
- `site/src/assets/`: `site.css`, `site.js` and the favicon, copied as they are.

Only skills with `review.status` `approved` are public. Everything read from a skill is HTML-escaped, and only `http(s)` links are written.

## Rules for the site

- No cookies, no third-party trackers, and no IP addresses or user IDs stored. Same-origin cookieless aggregate counts post to `/api/event` (stored in Upstash Redis, 90-day daily buckets, honours DNT/GPC) and are published publicly on `/stats/` via `/api/metrics`. Local search runs entirely in the browser; optional click-to-run AI reranking posts the chosen query and top candidates to `/api/recommend` (Google Gemini, disabled automatically under DNT/GPC, nothing stored by Darts). A strict Content Security Policy in every page allows only the site's own files (`'self'`).
- Self-hosted SIL-OFL WOFF2 fonts only (`Plus Jakarta Sans` + `JetBrains Mono` in `site/src/assets/fonts/`).
- Accessibility: WCAG 2.2 AA contrast, keyboard use, 44px targets, reduced motion and reduced transparency respected.
- Never claim a one-click install: the install steps describe what users actually do.
- The design direction is **Swiss Atelier**: crisp architectural bone white surfaces with deep carbon spec cards, tactile calibrated motion, concentric target reticle + flight card hero, and surgical bullseye vermilion accents.

## Deployment

The site is served from Vercel at https://darts.surf:

- **Static output:** `vercel.json` codifies `"buildCommand": "python3 scripts/build_site.py"` and `"outputDirectory": "site/dist"`, so fresh deployments reproduce cleanly from the repository. `site/src/proof-counts.json` (CI-verified by `scripts/check_proof_counts.py --check`) supplies `/proof/` counts because `.vercelignore` excludes `reviews/`.
- **Serverless functions:** `api/` is deployed as Python serverless functions (`/api/mcp`, `/api/v1`, `/api/health`, `/api/event`, `/api/metrics`, `/api/recommend`, plus shared helpers `_analytics.py` and `_search.py`).
- **Headers and CSP:** `vercel.json` at the repository root carries the security headers and Content Security Policy, plus cache headers for `/downloads/*.zip` and `/assets/*`.
- **Deployment:** via the Vercel git integration, on push to `main`. Nothing is deployed from a local machine.
