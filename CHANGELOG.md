# Changelog

Changes to Darts's standards and policies. Skill additions and removals are recorded in their own review records.

## 2026-12-28

- **Registry milestone**: crossed **3,014 approved skills** (`19` markets, `135` roles, `0` empty roles), all RSA-2048 signed in `signatures/registry.json`.
- **MCP v3.1.0 & Search v2**: `resources/templates/list`, cursor-paginated `resources/list`, single-round-trip `include_top`, `detail="outline"`/`section` progressive disclosure, and Search v2 thin-market/everyday synonym parity across `api/_search.py` and `site/src/assets/search.js`.
- **Cookieless aggregate analytics**: `api/_analytics.py`, `/api/event`, `/api/metrics`, and `/stats/` dashboard (honours `DNT`/`GPC`, zero cookies/IPs/raw queries).
- **12 curated kits & 15 multilingual starter pages**: expanded from `7` to `12` kits (`solo-founder-launch`, `academic-researcher`, `real-estate-and-trades`, `personal-finance-reset`, `devops-incident-response`) and added `es`/`fr`/`de`/`hi`/`pt` editions at `/for/<segment>/<lang>/` (`site/src/i18n/`).
- **Phase 5 automation**: added weekly read-only upstream drift watch (`scripts/check_upstream_drift.py`, `.github/workflows/upstream-watch.yml`), safe two-step community PR triage bot (`scripts/pr_triage.py`, `pr-skill-triage.yml`, `pr-skill-triage-comment.yml`), `check_stale_reviews.py`, `monthly_report.py`, and `check_live_health.py`.

## 2026-12-21 (later)

- **Public API v1** (`api/v1.py`, `/developers/`): read-only JSON endpoints with
  mandatory credit fields and 120 req/min rate limit.
- **MCP v3**: `find_dart` structured filters (market, role, risk class, licence,
  network); `server.json` metadata; `/api/health`.
- **Signing**: `scripts/sign_registry.py` signs approved skill hashes; public key
  at `keys/darts-public-key.json`, served at `/keys/`.
- **CLI**: `cli/darts.py` (`search`, `install`, `verify`).
- **Site**: `/proof/`, `/stats/`, `/policy/`, `/clients/`, `/kits/`,
  `/for/<segment>/` landing pages.
- **R23 boundary notes** added to 146 regulated skills; all 465 regulated
  approved skills now carry wording.

## 2026-12-12 (later)

- SAFETY.md v1.2: new rule R24 (a skill must not insert promotion, links or citations into the user's work unasked). While there is one maintainer, the second review for Class B/C may be a separate AI run; the named human still signs off.
- CREDITS.md: new "Verified creator" label for official publishers. It is a credit, not a safety pass.
- Schema: `verified-creator` label; review status `awaiting-sign-off`.
- CLAUDE.md: standing rules for sign-off, fixing skills ("modify and move") and the website.

## 2026-12-12

- **SAFETY.md v1.1:** new rule R23 for regulated fields (finance, legal, health): skills must not present themselves as professional advice, and must tell users when to see a qualified professional.
- **Taxonomy v1.0:** 19 markets and 135 roles, plus audience, level, task and tool facets (`taxonomy/taxonomy.json`, `TAXONOMY.md`).
- `source.json` gains a required `categories` block.
- `scripts/scan_skill.py`: first-pass automated scan.
- `candidates/`: first batch of skills found for review.

## 2026-12-11

- **SAFETY.md v1.0 (draft):** first version of the safety standard.
- **CREDITS.md v1.0 (draft):** first version of the credit and licence policy.
- Repository set up: layout, templates, `source.json` schema, issue forms.
