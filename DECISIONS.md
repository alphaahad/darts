# Decisions and updates

A dated log of every significant decision and change in Darts, so the reasoning
behind the repository is never lost. Newest entries at the bottom.

**How to update:** after each run or batch, append an entry with the date, what was
decided or changed, why, and where it can be checked (commit, PR or file). Keep
entries short; link to the detailed record instead of copying it.

---

## 2026-12-11 - Foundations

- **Repository set up**: layout, templates, `source.json` schema and issue forms.
- **SAFETY.md v1.0 (draft) and CREDITS.md v1.0 (draft)** written. Core principles
  fixed from the start: every byte read, declared-then-verified, least privilege,
  pinned not followed, when-in-doubt-reject, same rules for everyone.
- **Why**: a skill is instructions an agent obeys, often with code it runs, so a
  skill collection is a supply chain and needs a published, reviewable standard.

## 2026-12-12 - Standards v1.1 to v1.2, taxonomy, first batches

- **SAFETY v1.1**: rule R23 for regulated markets (finance, legal, health): no
  professional-advice presentation, must point users to a qualified professional.
- **Taxonomy v1.0**: 19 markets, 135 roles, plus audience/level/task/tool facets.
  `source.json` gains a required `categories` block.
- **`scripts/scan_skill.py` first pass** (hidden text, injection phrases, risky shell
  patterns, credential paths, URLs).
- **SAFETY v1.2**: rule R24 (no unasked promotion inserted into the user's work);
  while the project has one maintainer, the second review for Class B/C may be a
  separate AI run, with the named human still signing off; CREDITS gains the
  "verified creator" label; schema gains `awaiting-sign-off`.
- **First 186 skills signed off**; batches 001-003 found and first-pass reviewed.
- **Why**: standards were tightened before volume grew, not after.

## 2026-12-13 to 14 - Scaling to 1,018 approved

- **Batches 004-006 prepared and approved in stages**, moving the catalogue from
  370 to 1,018 approved skills, with sandbox reports for Class B/C (280 reports).
- **Site rebuilt and deployed to Vercel** (darts.surf), Swiss Atelier design,
  approved-only public build, zip downloads with generated CREDITS.txt.
- **Claude Code plugin marketplace manifest** generated from approved skills.

## 2026-12-15 to 16 - Search, analytics, MCP

- **Hybrid search**: local Layer 1 scoring in `site.js` plus Layer 2 Gemini rerank
  through `/api/recommend` (`4ecf047`, fallback chain `4c5cf94`, `b166eae`).
- **Cookieless analytics and structured AI-search logging** (`aa507fb`).
- **Remote MCP server added** (`bc2493a`): `find_dart`, `get_dart`, `list_fields`
  at https://darts.surf/api/mcp.

## 2026-12-16 - Hardening run (PR #2)

- **Full scanner wrapper** `scripts/scan_full.py` around Gitleaks, Semgrep and
  Bandit, with pinned versions and a CI workflow (now manual-only, `40af552`).
- **Schema enforcement**: `scripts/validate_skills.py` plus CI (there was no
  consumer of `source.schema.json` before).
- **MCP v2**: argument validation, CORS, spec-compliant GET/405 and 202
  notifications, protocol negotiation, MCP resources, index-failure resilience,
  in-memory rate limiting, and a 33-test suite.
- **Shared search**: `search.js` extracted from `site.js`, exact Python port in
  `api/_search.py`, 18 fixture parity tests in both languages.
- **Sandbox hardening**: declaration checks for `executes_code` and
  `installs_packages`, canary checks in `/tmp` and `/out`, `--cmd` required.
- **Content hash redefined** to exclude `source.json` (it was self-referential) and
  made cross-platform (CRLF normalized, `987a413`, `a3ab54f`); all 1,021 records
  recomputed and CI-checked.
- **Code of Conduct** (Contributor Covenant 2.1) and site polish (robots.txt,
  sitemap, canonical/OG tags, focus and contrast fixes, smaller hero image).
- **Merged as PR #2** (`b39e146`).
- **Why**: the published guarantees (schema, hashes, scan records) were not yet
  enforced by automation.

## 2026-12-16 - Route to 2,000 skills

- **Goal**: 2,000 approved skills.
- **Cadence**: four batches of 200 (007-010), repeating the proven pipeline.
- **Allocation by role gap, not market quota**: tiered targets per role (fill zero
  roles first, then one, two, three), remainder to the thinnest markets.
- **Class B/C intake capped** (~10 per batch) so the sandbox queue stays bounded;
  sandbox testing and independent second reviews happen at sign-off prep, flagged
  per skill, never presented as approval-ready before that.
- **Original MIT skills allowed** for roles with no licence-clear upstream supply,
  capped at ~10% of a batch.
- **"200" means 200 prepared `awaiting-sign-off`** skills, not raw discoveries.
- **Batch 007 delivered** (`7d16dbc`): 200 prepared; 185 Class A approved
  (`0a6b318`), bringing the total to 1,203.

## 2026-12-18 - Batches 008 and 009

- **Batch 008 delivered** (`4d03965`): 200 prepared; 189 Class A approved
  (`46ac45e`), total 1,392.
- **Batch 009 delivered** (`251b572`): 200 prepared; 188 Class A approved
  (`2764557`), total 1,580.
- **Repository state**: 1,621 skill folders (1,580 approved, 41 awaiting sign-off:
  38 Class B/C across batches 007-009 plus 3 held Office skills).
- **Deployment**: the Vercel git integration did not publish on push during this
  run; production was deployed with `vercel --prod --yes --archive=tgz` and the
  live site was verified (1,580 darts, new skill pages 200, `/api/mcp` GET 405).

## 2026-12-19 - Batch 010

- **Batch 010 delivered**: 200 prepared (180 upstream + 20 original MIT skills);
  classes A 191, B 3, C 6 - the first batch within the B/C cap.
- **Two candidates dropped**: `discover-brand` (needs nine enterprise connectors
  and broad credentials: exceeds Class C) and `template` (no licence file,
  placeholder content). Backfilled with `first-90-days-out` and
  `side-business-setup` from the reserve pool.
- **Cleanup sweep** on 140 skills (promotional lines, dangling external links),
  every change recorded in that skill's CHANGES.md.
- **Repository state**: 1,821 skill folders; 1,580 approved; 241 awaiting sign-off
  (B/C queue from batches 007-010 plus the 3 Office skills).

## 2026-12-19 - Batch 011 (the 2,500 run)

- **Target**: take the collection to 2,500 total skill folders, B/C queue included.
- **Delivered**: 679 prepared (659 upstream at pinned commits + 20 original MIT
  skills); classes A 655, B 5, C 19. Two candidates dropped and backfilled
  (`discover-brand` exceeds Class C; `template` has no licence).
- **Repository state**: exactly 2,500 skill folders; 1,771 approved; 729 awaiting
  sign-off. The maintainer handles the Class B/C queue personally.
- **Cleanup sweep** on 340 skills (promotional lines, dangling external links),
  each change recorded in that skill's CHANGES.md.
- **Supply note**: the known-collection pool is now largely consumed; the next
  batch of this size will need paced GitHub code-search discovery or more
  authored originals.

## Open items

- **Class B/C sandbox queue** (38 skills) and independent second reviews before
  their approval.
- **Agent-behaviour prompt tests** in the sandbox harness (deferred, low priority).
- **Vercel git integration**: investigate why a push to `main` no longer triggers
  a production deployment.
