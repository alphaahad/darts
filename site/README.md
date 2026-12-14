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
- `site/src/templates/*.html`: hand-written page templates (`string.Template`, `$name` placeholders; write `$$` for a literal dollar sign).
- `site/src/assets/`: `site.css`, `site.js` and the favicon, copied as they are.

Only skills with `review.status` `approved` are public. Everything read from a skill is HTML-escaped, and only `http(s)` links are written.

## Rules for the site

- No trackers, analytics, cookies or third-party network requests. A strict Content Security Policy in every page allows only the site's own files (`'self'`).
- Self-hosted SIL-OFL WOFF2 fonts only (`Plus Jakarta Sans` + `JetBrains Mono` in `site/src/assets/fonts/`).
- Accessibility: WCAG 2.2 AA contrast, keyboard use, 44px targets, reduced motion and reduced transparency respected.
- Never claim a one-click install: the install steps describe what users actually do.
- The design direction is **Swiss Atelier**: crisp architectural bone white surfaces with deep carbon spec cards, tactile calibrated motion, concentric target reticle + flight card hero, and surgical bullseye vermilion accents.
