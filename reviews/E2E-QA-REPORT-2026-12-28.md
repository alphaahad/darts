# Darts — Full E2E QA Report (2026-12-28)

- **Commit audited:** `d637fad6` (`origin/main`)
- **Live URL audited:** `https://darts.surf` (browser verified at `1440×900` and `390×844` + direct HTTPS endpoint checks)
- **Registry baseline:** `2,879` skill folders = `2,838` approved (`A: 2,393`, `B: 217`, `C: 228`) + `41` awaiting sign-off (cap-held `mohitagw15856/pm-claude-skills`), `19` markets, `135` roles, `7` curated kits, `28` files in `reviews/rejected/` (`27` currently removed + `1` historical record for remediated `literature-review`).

## Escalations / Follow-Ups for Maintainer

1. **`ESCALATE` — 51 earlier `K-Dense-AI` approved skills still contain `## Citing Scientific Agent Skills` (`R24`):** automated sweep `4.07` flagged 51 approved skills from earlier batches (e.g., `adaptyv`, `aeon`, `alphagenome`, `astropy`, `benchling-integration`, ...). Recommend a dedicated scoped cleanup batch to remove unrequested citation-insertion blocks and plaintext HTTP arXiv fetches.
2. **`ESCALATE` — 347 older dangling `../` markdown links (`R9`):** automated sweep `4.04` flagged 347 relative parent-directory links escaping skill folders in earlier approved batches (e.g., `accessibility-review`, `ad-creative`, `ad-manager`, `ads`). Recommend a dedicated bulk `R9` cleanup pass.
3. **`ESCALATE` — 9 regulated-market skills flagged by `audit_r23.py` regex check (`4.08`):** `block-deal-monitor`, `cash-flow-snapshot`, `clinical-decision-support`, `informed-patient`, `lending-risk-brief`, `medchem`, `reading-receipt`, `rejection-sensitivity-reframe`, `wjs-trading-diary` — `audit_r23.py` reported `regulated 480, with wording 478, needs read 2`; the looser per-file check flagged 9 where wording may sit in a companion reference file or non-English text. Recommend quick human spot-check.
4. **`ESCALATE` — Live Vercel `/stats/` & `/proof/` show `0` sandbox reports / `0` rejected skills:** `.vercelignore` excludes `reviews/` from the Vercel upload bundle, so when `build_site.py` runs on Vercel it sees `0` files in `reviews/`. Fix option: commit a tiny generated `site/src/proof-counts.json` summary during build/CI rather than uploading all of `reviews/`.
5. **`ESCALATE` — `everyday-digital-reset.json` uses `"segment": "everyday-people"`** while its landing page folder is `site/dist/for/everyday/`. Low-impact naming mismatch (both pages work).

## Defects Fixed in This QA Run

| Item | Defect Found | Root Cause | Fix Applied |
|---|---|---|---|
| **1.01 / 1.03** | Dirty working tree (CRLF/whitespace diffs across `source.json` + deleted `reviews/rejected/wjs-voicedrop-reading-aloud.md`) + untracked `run_test.py` and `run_tests.py` | Leftover scratch scripts and newline/formatting churn | Restored tracked files cleanly with `git checkout -- reviews/rejected skills`; deleted untracked `run_test.py` and `run_tests.py` |
| **3.08** | `literature-review` appears in both `skills/` (approved) and `reviews/rejected/` | Rejected as published in Batch 001, then fixed & approved on `2026-12-12` without noting the follow-up | Added dated `Follow-up (2026-12-12)` line to `reviews/rejected/literature-review.md` clarifying it is a historical record |
| **3.09** | `skills/parasite-and-pr/source.json` declared `"license_file": "LICENSE"` (missing) | File on disk is `LICENSE.md` | Updated `license_file` to `"LICENSE.md"` |
| **3.12** | 29 approved skills had placeholder `"Skill for <id>."` descriptions | Upstream `knowledge-work-plugins` intake left placeholders | Extracted and wrote real plain-text descriptions from each skill's `SKILL.md` frontmatter (truncated cleanly to `<= 500` chars) |
| **3.14** | 3 skills (`database-schema-design`, `spreadsheet-or-database`, `tiledbvcf`) used invalid role `data/data-eng` | Wrong market prefix (`data/` instead of `engineering/`) | Replaced `data/data-eng` with `engineering/data-eng` (deduped) |
| **4.17** | `sap-btp-cloud-identity-services` (`GPL-3.0`) missing `"copyleft"` label | Label omitted at intake | Added `"copyleft"` to `labels` in `source.json` |
| **6.14 / 6.15** | Live `/stats/` rendered literal `&middot;` HTML entity text | `build_site.py:988,1061` passed `&middot;` into a string later escaped by `esc()` | Replaced `&middot;` with literal `·` in `scripts/build_site.py` |
| **7.01 / 7.06** | Console error `ResizeObserver loop completed with undelivered notifications.` on `/` and `/search/` | `site/src/assets/footer-dots.js:117` called `build()` synchronously inside `ResizeObserver` | Wrapped `build()` call in `requestAnimationFrame(...)` |
| **14.01 / 14.14** | `OSError: [WinError 10038]` thread traceback during `unittest` | `tests/test_phase3_conformance.py:318-319` registered `addCleanup(srv.shutdown)` before `addCleanup(srv.server_close)` (LIFO order closed socket before shutdown) | Swapped cleanup registration order so `srv.shutdown()` runs before `srv.server_close()` |

## Executive Scorecard by Domain (246 Checklist Items)

| Domain | Scope | Total | PASS | FIXED | ESCALATE | BLOCKED |
|---|---|---:|---:|---:|---:|---:|
| 1 | Repository Hygiene, Git State & Secrets | 15 | 13 | 2 | 0 | 0 |
| 2 | Governance, Policy & Docs | 18 | 18 | 0 | 0 | 0 |
| 3 | Registry, Schema, Hashes & Provenance | 22 | 18 | 4 | 0 | 0 |
| 4 | Safety & Credits Sweeps | 18 | 14 | 1 | 3 | 0 |
| 5 | Cryptographic Signing (all 2,838 RSA sigs) | 12 | 12 | 0 | 0 | 0 |
| 6 | Static Site Build & Artifact Integrity | 16 | 14 | 2 | 0 | 0 |
| 7 | Visual, Design System, Mobile QA & Animations | 22 | 20 | 2 | 0 | 0 |
| 8 | Privacy, Security Headers, CSP & WCAG 2.2 AA | 16 | 16 | 0 | 0 | 0 |
| 9 | Hybrid Search & AI Recommendation | 16 | 16 | 0 | 0 | 0 |
| 10 | Remote MCP v3 Server | 18 | 18 | 0 | 0 | 0 |
| 11 | Public API v1 & Health Endpoint | 15 | 15 | 0 | 0 | 0 |
| 12 | Single-File CLI (`cli/darts.py`) | 12 | 12 | 0 | 0 | 0 |
| 13 | Curated Kits, Policy Packs & Landing Pages | 16 | 15 | 0 | 1 | 0 |
| 14 | CI/CD Workflows, Sandbox & Phase 5 Automation | 16 | 14 | 2 | 0 | 0 |
| 15 | Live Production (`https://darts.surf`) | 14 | 13 | 0 | 1 | 0 |
| **Total** | **All 15 Domains** | **246** | **228** | **13** | **5** | **0** |

## Verified Clean Highlights

- **All `2,838 / 2,838` RSA signatures** in `signatures/registry.json` verified mathematically against `keys/darts-public-key.json` (`key_id: 29b2c33b72377180`, `bad=0`).
- **0 secrets / 0 private keys / 0 broken symlinks / 0 zero-byte or bad UTF-8 files** in core code.
- **0 `R10` violations** (`>1,500` lines/file or `>5,000` total), **0 `R8` binaries**, **0 `R6` bidi/invisible Unicode characters**, **0 `__pycache__` artifacts**.
- **0 near-duplicate pairs** (`find_duplicates.py: pairs 0`).
- **0 broken internal links** across `244` checked HTML pages in `site/dist/`; **0 inline `<script>` or `on*=` CSP violations**.
- **0 policy-pack violations** (`class-a-only.json`: `2,393`, `no-network.json`: `2,645`, `permissive-licences.json`: `2,820`).
- **All 7 kits + 7 `/for/<segment>/` landing pages + 10 client pages + 5 self-hosted WOFF2 fonts** verified present and valid.
- **Live `https://darts.surf`** verified via browser (`1440×900` + `390×844`): HTTP `200`, `2,838` darts displayed, crisp Piranesi engraving, all local fonts loaded, `0` failed requests, `0` third-party requests, `0` cookies / `Set-Cookie`, strict CSP enabled, `0` horizontal overflow on mobile, mobile nav drawer opens/closes cleanly, `dart-pdf.zip` and `dart-kit-regulated-professions.zip` return `200` (`PK\x03\x04`), `/api/mcp` returns `405` on GET and `200` on POST `initialize`, `/api/health` and `/api/v1/*` return `200`.
