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

## 2026-12-21 - Batch 012 and the QA incident

- **Batch 012**: 500 candidates selected (see `candidates/batch-012/`); 187 approved
  and live after QA, 201 awaiting sign-off, 112 dropped or rejected.
- **Incident**: a wave of Batch 012 approvals went live before QA finished. QA of the
  236 pre-QA approvals found about 45 failures and 55 fixable skills; 89 skills were
  pulled from the live list and set back to `awaiting-sign-off` (log in
  `reviews/` and the batch README). Nine skills were rejected outright and delisted
  where hosted: offensive-initial-access, offensive-dependency-confusion,
  using-offensive-claude, hunt-race-condition, hunt-dispatch, red-team, and the
  unhosted ssrf-oob, offensive-ai-security, offensive-exploit-dev-course
  (`reviews/rejected/`).
- **Rule: offensive security (R20)**, decided by the maintainer: skills whose main
  content is attack technique (initial access, exploitation, exploit development,
  attack orchestration) are rejected even when framed for authorised engagements.
  Defensive, triage, hardening and reporting skills stay. Recorded in SAFETY.md 6.
- **Rule: network through the agent's own tools (Class C)**, decided by the
  maintainer: Class C if the skill makes the agent change remote state, publish, or
  act with the user's logins or credentials (API keys, tokens, a logged-in CLI such
  as `gh`, or a user-installed MCP server acting on an account). Read-only built-in
  web search/fetch stays Class A; code examples for the user's own application do not
  count. Recorded in SAFETY.md 4. Re-grading 90 flagged approved Class A skills moved
  38 to C and 6 to B (all now awaiting sign-off); 46 stayed A. The 24 Cloudflare
  skills that embedded a `gh issue create` feedback step had that step removed
  (user creates the issue) and were kept A.
- **Scan reports backfilled**: 1,115 approved skills had no saved scan report; each
  now has `reviews/<id>/2026-12-21-scan.json`. The backfill surfaced 4 hard failures:
  i18n-localization (literal bidi controls in a pseudo-localization test script,
  fixed by writing them as escapes) and three skills with a code file over 1,500
  lines (api-design-reviewer, incident-commander, stock-analysis), which were
  pulled back to await a maintainer exception or split.
- **Repository state**: 2,888 skill folders; 2,569 approved (A 2,290, B 196, C 83);
  319 awaiting sign-off (A 122, B 36, C 161).
- **Phase 2.1 process hardening**: CI now also runs `check_batch_records.py`
  (batch.json count matches README rows; every candidate accounted for),
  `batch_progress.py check` (a clustered batch must record every cluster in
  `clusters-done.json`; Batch 012 has all 22 clusters recorded), and
  `source_concentration.py --check`.
- **Phase 2.2 queue triage**: `reviews/BC-QUEUE-2026-12-21.md` lists the 197
  awaiting Class B/C skills (36 B, 161 C); all have checklists and scan reports,
  none has a sandbox report yet.
- **Phase 2.3 source concentration**: `source_concentration.py` sets the going-
  forward cap at 15% of approved skills per upstream repo. Current stock above
  the cap is grandfathered at its 2026-12-21 count and may not grow:
  mohitagw15856/pm-claude-skills 1,282 (49.9%), alirezarezvani/claude-skills 370
  (14.4%), anthropics/knowledge-work-plugins 209, K-Dense-AI/scientific-agent-skills
  118, alphaahad/darts 98. The next batch directs role-gap slots to underweight
  markets (science-eng, built, services, public).
- **Phase 2.4 licence audit**: 5% random sample (123 of 2,461 approved
  licence-based skills) passed after fixing `soc2-audit-prep` (added author URL,
  rewrote CHANGES.md to the standard table) and `i-have-adhd` (CHANGES.md table
  format). All 98 own-work records have pinned commits. Report:
  `reviews/LICENCE-AUDIT-2026-12-21.md`.
- **Phase 2.5 first pass (machine-assisted, pending human spot-check)**:
  `audit_r23.py` scanned 465 approved health/legal/finance skills for
  not-professional-advice boundary wording: 319 have it, 146 need a human R23
  read (`reviews/R23-AUDIT-2026-12-21.md`). `find_duplicates.py` found 6
  near-duplicate description pairs (`reviews/DUPLICATES-2026-12-21.md`).
  `score_usefulness.py` scored all 2,569 approved skills on the rubric
  trigger clarity + non-overlap + testability (average 2.94; 5 scored 0-1 for
  spot-check: market-research, product-research, seo-ai-visibility, smb-router,
  stripe-docs; report `reviews/USEFULNESS-2026-12-21.md`).
- **Open for next run**: the 197-skill B/C sandbox queue needs Docker or the
  manual `sandbox.yml` dispatch (no Docker on the maintainer's machine yet);
  the 146 R23 candidates need human reads; the 6 duplicate pairs and 5 low
  usefulness scores need merge/differentiate or improve decisions.

## 2026-12-21 (later) - Phase 3: API, MCP v3, signing, CLI, kits

- **R23 boundary notes applied**: all 146 flagged regulated skills got a short
  not-professional-advice block at the top of `SKILL.md`, a `CHANGES.md` entry
  and a fresh scan record; `audit_r23.py` now reports 465/465 with wording.
- **MCP v3 (`api/mcp.py`, version 3.0.0)**: `find_dart` supports structured
  filters (`market`, `role`, `risk_class`, `licence`, `network`) with `query`
  optional; clientInfo is logged only as an aggregate event, never stored.
  `server.json` added at the repository root for MCP registry metadata.
- **Public API v1 (`api/v1.py`)**: read-only JSON endpoints `/api/v1`,
  `/api/v1/skills`, `/api/v1/skills/{id}`, `/api/v1/markets`, `/api/v1/export`
  (rewrites in `vercel.json`); every skill carries credit fields, responses
  state the credit obligation, rate limit 120 requests/min per IP. Docs at
  `/developers/`.
- **Health endpoint (`api/health.py`)**: service, version and time for uptime
  checks.
- **Signing and provenance (`scripts/sign_registry.py`, `keys/`, `signatures/`)**:
  approved skills are signed with RSASSA-PKCS1-v1_5 + SHA-256 (2048-bit RSA)
  over id, risk class and content hash. The private key lives outside the
  repository (`~/.darts-signing/private-key.json`); only the public key and the
  signatures are committed and served.
- **CLI (`cli/darts.py`)**: single-file stdlib Python tool with `search`,
  `install` (verifies signature and content hash before copying) and `verify`.
  No npm or pip package.
- **Site additions**: `/proof/` (proof sheet with review, rejection and sandbox
  numbers), `/stats/`, `/policy/` with `class-a-only.json`, `no-network.json`,
  `permissive-licences.json`; `/clients/` setup snippets for ten clients;
  `/kits/` with the first kit `security-review-starter`; `/for/security-teams/`
  landing page; `/signatures/<id>.json` and `/keys/`.
- **CI**: checks now compile `cli/`, run all unit tests, verify a registry
  signature and build the site; over 2,700 internal links checked locally with
  zero broken.
- **Batch 012 re-grade queue**: 44 approved skills re-classed B/C on 2026-12-21;
  the 197-skill awaiting B/C queue is being run through `sandbox.yml` in batches
  by `sandbox_queue.py` (results recorded under `reviews/<id>/2026-12-21-sandbox-report.md`).

## 2026-12-21 (later) - README and FLOW.md kept current by rule

- **Rule: README.md and FLOW.md are generated where they can be.** The README
  status block comes from `scripts/check_readme.py --write` and FLOW.md from
  `scripts/build_flow.py`; CI (`checks.yml`) fails on a stale block, a broken
  README link or a missing layout path, and CONTRIBUTING states the rule. The
  README was rewritten on 2026-12-21 because its status line still said 1,018
  approved skills; the layout and roadmap now list the Phase 3 pieces (API,
  MCP v3, CLI, signing, kits, policy packs, proof and stats).

## 2026-12-21 (later) - Phase 4 shared assets: kits and landing pages

- Five more kits (all Class A, all approved skills): `everyday-digital-reset`,
  `finding-work`, `teacher-week`, `running-a-charity` and `smb-cash-flow`,
  each with a rendered page and `dart-kit-<id>.zip` including per-skill credit
  sheets and a `KIT.txt`.
- Five segment landing pages: `/for/everyday/`, `/for/job-seekers/`,
  `/for/teachers/`, `/for/nonprofits/` and `/for/small-business/`, each
  linking its kit, policy packs and verification instructions.

## 2026-12-27 - Class B/C second reviews completed (197/197) & 147 approved

- **Independent second-pass safety reviews completed (`670d95c8`)**: finished
  the remaining 147/197 Class B/C second reviews (`reviews/<id>/2026-12-27-second-review.md`).
  Rejected and removed 7 unfixable skills (`mpp-stripe-client`, `deepseek-usage`,
  `wjs-voicedrop-reading-aloud`, `nextjs-on-cloudflare`, `cloud-uploader`,
  `slack-notifications-setup`, `rag-eval`), bringing total rejection records to 26.
- **Security & policy fixes applied (`670d95c8`)**: hardened `docx`/`pptx` OOXML
  XML parsers (`SAFE_XML_PARSER`) and `pptx/scripts/add_slide.py` filename
  validation (`SECURITY.md`-safe notices in `CHANGES.md`), fixed `R23`/`R24`/
  `R11`/`R13`/`R16`/`R21`/`R9`, HTTPS-only, and SSRF guards across Wave 1 and
  Chunks 6–10.
- **Maintainer sign-off (`6c964470`)**: approved 147 ready Class B/C skills
  (`2,569 -> 2,716` approved), regenerated `.claude-plugin/marketplace.json`,
  and signed all 2,716 approved skills in `signatures/registry.json`.
  41 `mohitagw15856/pm-claude-skills` B/C skills remain in `awaiting-sign-off`
  under the `1,282` grandfathering cap (`scripts/source_concentration.py --check`),
  alongside 2 `R10` >1,500-line scripts queued for splitting (`api-design-reviewer`,
  `incident-commander`) and 122 Class A awaiting skills (165 awaiting total).
- **Decisions**: keep Anthropic `partner-built` `LICENSE` files verbatim per
  `CREDITS.md` (document stray lines 205–212), split the 2 `R10` scripts and fix
  208 malformed Apache-2.0 `copyright` + 7 Stripe `>-` descriptions in the next
  scoped cleanup run.

## 2026-12-27 - Metadata and R10 close-out chunk

- **7 Stripe descriptions repaired**: `source.json` descriptions that held the
  literal `>-` YAML folded-scalar marker now hold the plain-text description
  from each skill's `SKILL.md` frontmatter (truncated to <=500 characters to
  match the schema and the other Stripe records).
- **208 Apache-2.0 copyright fields repaired**: clause 1 of the licence
  (`"Licensor" shall mean the copyright owner...`) was replaced with the
  explicit filled-in `Copyright ...` line from the `END OF TERMS AND CONDITIONS`
  appendix where present (39 skills), or `null` where the appendix is still
  the `[yyyy] [name of copyright owner]` placeholder (169 skills). `authors`
  and every `LICENSE` file were left untouched; 148 licence files carry stray
  trailing text after the boilerplate and are left verbatim as required by
  CREDITS.md.
- **2 R10 scripts split with no behaviour change**: `api_scorecard.py`
  (1,670 -> 1,471 lines) now imports `scorecard_models.py` and
  `scorecard_reports.py`; `pir_generator.py` (1,638 -> 1,354 lines) now imports
  `pir_reference_data.py`. Both skills were modified under MIT with top-of-file
  notices and `CHANGES.md` rows, `modified: true`, and remain
  `awaiting-sign-off` for human sign-off.

## 2026-12-27 - Class A queue Wave 1 (first 61 alphabetically)

- Scanned and read all 61 awaiting-sign-off Class A skills against SAFETY.md
  R1–R24 and section 5 (`reviews/CLASS-A-WAVE1-2026-12-27.md`, fresh scans at
  `reviews/<id>/2026-12-27-scan.json`).
- **44 clean** and ready for human sign-off; **9 fixed in place** (R9/R11/R24:
  three Nexscope promo/unpinned-install skills, `automate-me`, `claude-for-legal`,
  `data-management-plan`, `build-flow`, `defold-shaders-editing`, `governance`);
  **8 reclassified** (1 `ablation-planner` → B, 7 → C:
  `ads-launch`, `apple-reminders`, `build-flow`, `create-flow`,
  `cross-host-rig-commands`, `dev-browser`, `icp-deep-scanner`); **1 rejected**
  (`content-planner`, R9/R19 redirect stub, `reviews/rejected/content-planner.md`).
- All 60 survivors remain `awaiting-sign-off`; no skill was self-approved.

## 2026-12-27 - 54 approvals & Phase 2.5 decisions applied

- **Maintainer sign-off**: approved 52 Wave-1 Class A skills + 2 `R10`-split B/C
  skills (`api-design-reviewer`, `incident-commander`), raising approved count
  from 2,716 to **2,770** (marketplace and `signatures/registry.json` updated).
- **Phase 2.5 duplicates & usefulness (`reviews/PHASE2.5-TRIAGE-2026-12-27.md`)**:
  - Restored frontmatter descriptions on the 4 `research-ops` skills
    (`market-research`, `product-research`, `clinical-research`, `research-finance`).
  - Kept `getsentry-doc-coauthoring` as an attributed derivative of
    Anthropic's `doc-coauthoring` (`inspired_by` + clean description).
  - Added trigger descriptions and `## Output format` / `## Example output`
    sections to `seo-ai-visibility`, `smb-router`, and `stripe-docs` (`1/3 -> 3/3`).

## 2026-12-27 - Class A queue Wave 2 (remaining 61)

- Scanned and read all 61 remaining awaiting-sign-off Class A skills against
  SAFETY.md R1–R24 and section 5 (`reviews/CLASS-A-WAVE2-2026-12-27.md`, fresh
  scans at `reviews/<id>/2026-12-27-scan.json`). This completes the first-pass
  audit of all 122 Class A awaiting-sign-off skills across Waves 1 and 2.
- **44 clean** and ready for human sign-off; **10 fixed in place** (R9/R11/R23/R24:
  `legal-work-plugin`, `no-comments`, `patent-novelty-check`, `pm-skill-creator`,
  `prior-art-search`, `product-launch-strategy`, `prompt-guard`, `recon`,
  `researchers-journalism`, `wjs-trading-diary`); **9 reclassified** (1 `B`:
  `prompt-guard`; 8 `C`: `manage-desktop-flows`, `obsidian-cli`, `open-pr`,
  `openclaw-session-cleaner`, `recon`, `session-brain`, `wjs-trading-diary`,
  `writing-hive-skills`); **1 rejected** (`stock-analysis`, 4 hard R10 failures,
  `reviews/rejected/stock-analysis.md`).
- All 60 survivors remain `awaiting-sign-off`; no skill was self-approved.

## 2026-12-27 - 51 Wave-2 Class A approvals (2,821 approved)

- **Maintainer sign-off**: approved all 51 remaining Wave-2 Class A skills
  (44 clean + 7 Class-A fixed), raising approved count from 2,770 to **2,821**
  (marketplace, `signatures/registry.json`, `README.md`, and `site/dist` updated).
  Class A awaiting-sign-off queue is now **0**.

## 2026-12-27 - Phase 3 conformance + research-ops R13 audit

- **Phase 3 MCP/API/CLI conformance**: added 	ests/test_phase3_conformance.py
  exercising remote MCP JSON-RPC (initialize, 	ools/list, 	ools/call with
  structured filters, get_dart, list_fields), API v1 credit fields/filters,
  and CLI search/install/erify against signatures/registry.json across
  5 client configs (claude-desktop, claude-code, cursor, scode-copilot,
  ntigravity). All 81 tests pass with zero ResourceWarnings.
- **research-ops R13 audit**: made ~/.config/research-ops/ strictly opt-in
  via RESEARCH_OPS_GLOBAL_CONFIG=1 in config_loader.py for market-research,
  product-research, clinical-research, and 
esearch-finance, and aligned
  source.json filesystem/persistence declarations.

## 2026-12-27 - Phase 4: M7 Regulated-Professions Kit + landing page

- Created kits/regulated-professions.json (7 Class A skills from finance,
  legal, and health, all with verified R23 boundary wording) and
  site/src/templates/for-regulated-professions.html (/for/regulated-professions/
  landing page + dart-kit-regulated-professions.zip).

## 2026-12-27 - Phase 5 Automation & Low-Touch Monitoring Scripts

- **check_stale_reviews.py**: scans `skills/*/source.json` for approved skills whose `review.next_review_due` is past due (>60 days) or due within 30 days; prints clean summary (`--json` and `--check` flags). Exits 0 when clean, 1 when stale found; safe for CI.
- **monthly_report.py**: generates concise markdown status report (approved counts by risk class/market, awaiting queue, rejection count, due re-reviews, kit count, signature coverage) to stdout or `--out <path>`.
- All verification checks pass: `--json` and `--check` flags work correctly; report generates valid markdown; zero `ResourceWarning`s (stdlib Python, offline-safe).
- Unit tests added in `tests/test_phase5_automation.py` (8 tests covering both scripts with mocked fixture dirs and real `--json` smoke test).

## 2026-12-27 - 17 reclassified B/C skills reviewed, fixed, and approved (2,838 approved)

- Completed independent second-pass safety reviews for all 17 Wave-1/Wave-2 skills reclassified from Class A to B/C (`reviews/<id>/2026-12-27-second-review.md`): 13 clean (`ads-launch`, `apple-reminders`, `build-flow`, `cross-host-rig-commands`, `dev-browser`, `icp-deep-scanner`, `manage-desktop-flows`, `obsidian-cli`, `openclaw-session-cleaner`, `recon`, `session-brain`, `wjs-trading-diary`, `writing-hive-skills`) and 4 fixed (`ablation-planner`, `create-flow`, `open-pr`, `prompt-guard`).
- Recorded instruction-only `PARTIAL` sandbox reports (`reviews/<id>/2026-12-27-sandbox-report.md`) and approved all 17 after maintainer sign-off (`2,821 -> 2,838` approved; marketplace and `signatures/registry.json` updated). Only the 41 cap-held `mohitagw15856/pm-claude-skills` B/C skills remain in `awaiting-sign-off`.

## 2026-12-27 - Phase 5 Automation & Low-Touch Monitoring Scripts

- **check_stale_reviews.py**: scans `skills/*/source.json` for approved skills whose `review.next_review_due` is past due (>60 days) or due within 30 days; prints clean summary (`--json` and `--check` flags). Exits 0 when clean, 1 when stale found; safe for CI.
- **monthly_report.py**: generates concise markdown status report (approved counts by risk class/market, awaiting queue, rejection count, due re-reviews, kit count, signature coverage) to stdout or `--out <path>`.
- All verification checks pass: `--json` and `--check` flags work correctly; report generates valid markdown; zero `ResourceWarning`s (stdlib Python, offline-safe).
- Unit tests added in `tests/test_phase5_automation.py` (8 tests covering both scripts with mocked fixture dirs and real `--json` smoke test).

## Phase 5 Scheduled Monitoring Workflows & /stats/ Audit

- Added .github/workflows/monthly-monitor.yml for scheduled Phase 5 monitoring (monthly cron + workflow_dispatch)
- Added 	est_workflow_and_osv unit test validating workflow structure and check_osv.py CLI behavior
- Audited /stats/ live counts (2,838 approved, 2,393/217/228 risk mix, 7 kits, 27 rejections) and confirmed zero-tracker wording
- All deterministic checks verified exit 0

## 2026-12-28 - Full 246-item E2E QA audit & fixes

- Executed the 15-domain, 246-item E2E QA audit across the repo, registry, all `2,838` RSA signatures (`bad=0`), static site build, API/MCP/CLI, CI workflows, and live `https://darts.surf` (desktop `1440×900` + mobile `390×844` browser QA). Full scorecard: `reviews/E2E-QA-REPORT-2026-12-28.md` (**228 PASS · 13 FIXED · 5 ESCALATE · 0 BLOCKED**).
- Fixed: dirty working tree & stray root test scripts (`run_test.py`, `run_tests.py`); `parasite-and-pr` `license_file` (`LICENSE` -> `LICENSE.md`); 29 placeholder `"Skill for <id>."` descriptions populated from frontmatter; 3 invalid `data/data-eng` roles -> `engineering/data-eng`; `sap-btp-cloud-identity-services` missing `copyleft` label; `literature-review` historical rejection follow-up note; `/stats/` literal `&middot;` escaping bug in `scripts/build_site.py`; `ResizeObserver` loop console error in `site/src/assets/footer-dots.js`; and `WinError 10038` cleanup order in `tests/test_phase3_conformance.py`.
- Escalated for future scoped passes: 51 earlier `K-Dense-AI` `R24` citation blocks, 347 earlier `R9` dangling relative links, 9 `R23` regex spot-checks, `.vercelignore` hiding `reviews/` counts on live `/stats/` & `/proof/`, and `everyday-digital-reset.json` `"segment": "everyday-people"` naming.

## 2026-12-28 - All 5 QA escalations resolved

- **Escalation 1 (`R24`):** audited all 51 regex hits; 43 were existing `Modified by Darts` removal notices and **8** actual `## Citing Scientific Agent Skills` blocks were removed (`0` remaining).
- **Escalation 2 (`R9`):** converted all **347** dangling out-of-folder `../` markdown links across **201** skills to plain text (`CHANGES.md` + top notice + `modified: true`; `0` ND-licence skips).
- **Escalation 3 (`R23`):** verified all 9 flagged regulated-market skills already carry non-advice / qualified-professional boundary wording (English or Chinese).
- **Escalation 4 (live `/stats/` & `/proof/` counts):** added `site/src/proof-counts.json` (`494` sandbox reports, `248` clean / `213` review / `33` unrecorded, `28` rejection records) and updated `scripts/build_site.py` to fall back to it when `reviews/` is excluded by `.vercelignore`.
- **Escalation 5 (kit segment naming):** updated `kits/everyday-digital-reset.json` `"segment"` from `"everyday-people"` to `"everyday"`.
- Kept the **41** `mohitagw15856/pm-claude-skills` Class B/C skills in `awaiting-sign-off` under the `1,282` grandfathering cap.

## 2026-12-28 - Cookieless aggregate analytics & funnels (website, MCP v3, API v1)

- Added zero-dependency cookieless aggregate analytics backed by free-tier Upstash Redis REST (`UPSTASH_REDIS_REST_URL` + `UPSTASH_REDIS_REST_TOKEN`, or `KV_REST_API_URL` + `KV_REST_API_TOKEN` fallback), with graceful no-op when unconfigured.
- New serverless modules: `api/_analytics.py` (allow-listed daily hashes, 90-day TTL, zero IPs/cookies/user IDs/raw search queries), `api/event.py` (`POST /api/event` same-origin beacon honoring `DNT: 1` and `Sec-GPC: 1`), and `api/metrics.py` (`GET /api/metrics?days=7|30`, 60s cached public aggregates and funnel math).
- Instrumented `api/mcp.py` (`initialize` + client name, `tools/list`, `find_dart`, `find_zero`, `get_dart`, `list_fields`, resources, errors, `429`), `api/v1.py` (`index`, `skills`, `skill`, `markets`, `export`, errors, `429`), and `site/src/assets/site.js` (pageviews, domain-only referrer, settled/zero/AI searches without raw text, result/download/copy/outbound clicks).
- Added live 7-day / 30-day KPIs, daily bars, conversion funnels (Website, MCP v3, Kits), and top lists to `/stats/` via `site/src/assets/stats.js` and updated honest privacy copy across `site/src/templates/about.html`, `base.html`, `stats.html`, `site/README.md`, and `AGENTS.md`.
- Added unit tests in `tests/test_analytics.py` (privacy scrubbing, allow-lists, funnel math, graceful no-op).

## 2026-12-28 - Frontend-Only E2E QA Audit & Remediation

- Executed a dedicated frontend-only E2E QA sweep (`reviews/FE-E2E-QA-REPORT-2026-12-28.md`) across all 23 templates, 5 JS modules, 5 self-hosted fonts, and 4 viewports (`1440px`, `768px`, `390px`, `360px`) in headless Chrome under production `vercel.json` CSP headers.
- Fixed unstyled/overflowing `<pre><code>` blocks across `/clients/*`, `/developers/`, `/about/`, and skill pages with a dark Swiss Atelier code slab (`overflow-x: auto`) plus automatic 44px Copy buttons and clipboard fallback in `site/src/assets/site.js`.
- Fixed long URL overflow on skill pages (`min-width: 0` on `.skill-grid > *`, `overflow-wrap: anywhere`), upgraded mobile tap targets (`.copy`, `[data-clear]`, `.facets button`, `.range-btn`) to `44px` (`2.75rem`), added focus trap + scroll lock to the navigation drawer, added `/kits/` to the drawer and Kits/Clients/Proof/Stats to the footer, hashed all assets in `_asset_version()` (`intro.js`, `hero-mural.jpg`, `favicon.svg` now versioned), polished `/policy/` into `.pack-card` panels, updated `/proof/` sandbox counts (`33 unrecorded`), and replaced `Zero Tracking` in `home.html` with `No Cookies`.
- Added deterministic regression guards in `tests/test_fe_sanity.py` (CSP inline-style/handler ban, `?v=` cache-busting, stale copy/mojibake ban, and critical CSS presence).

## 2026-12-28 - Darts MCP v3.1 Token Efficiency & Full-Screen Navigation

- Replaced the clipped side navigation drawer and left floating card with a full-screen expanding-band navigation overlay (`100vw x 100dvh`, scrollable on short/mobile screens, hover height expansion, full-screen click takeover, bfcache `pageshow` reset).
- Upgraded remote MCP server (`api/mcp.py`, `server.json`) to **v3.1.0** with zero breaking changes:
  - Added `resources/templates/list` (`darts://skills/{id}/{path}`, ~60 tok) and cursor-paginated `resources/list` (50 items/page, eliminating the 359 KB / ~90k-token unpaginated payload).
  - Added `include_top: true` on `find_dart` to return matches + #1 skill's pinned `SKILL.md` (with credit & Class B/C safety notice) in one round-trip (cutting 3 LLM turns to 2).
  - Switched `find_dart` (default `limit=3`, 160-char snippets) and `list_fields` to compact JSON (`separators=(",", ":")`).
  - Added `detail="outline"` and `section="<heading>"` progressive disclosure, redundant YAML frontmatter stripping, 12-entry file manifest cap, and a bounded in-process skill file cache on `get_dart`.
- Documented token-saving MCP usage in `site/src/templates/clients.html` and `developers.html`; added `tests/test_mcp_efficiency.py`.
- Tuned shared search ranking in `api/_search.py` and `site/src/assets/search.js` (damping generic format words like `plan`/`guide`/`checklist` to `0.35x` when domain terms are present, adding `+2.5` per matched specific term, and adding `linkedin`/`distribution`/`grow` synonyms) so `include_top: true` selects sharper #1 matches; updated `tests/search-fixtures.json` and parity tests.

## 2026-12-28 - Batch 013 prepared (176 Class A skills awaiting sign-off) & MCP directory pack

- **Batch 013 discovery & full-file high-reasoning safety reviews**: audited **240** strictly deduplicated original-author candidates across 15 repositories (every file downloaded at its exact 40-hex commit into scratch, scanned with `scan_skill.py`, and read in full across 7 parallel high-reasoning waves against `SAFETY.md v1.2` and `CREDITS.md`).
- **Prepared (`awaiting-sign-off`, Risk Class A)**: **176** standalone Class A skills (`129` clean unmodified, `47` modified with visible top-of-file notices and `CHANGES.md` for `R9`/`R11`/`R14`/`R16`/`R21`/`R23`/`R24`) copied into `skills/` with full `reviews/<id>/2026-12-28-checklist.md` and `2026-12-28-scan.json` records. Zero skills self-approved; approval by human maintainer (`alphaahad`) will raise approved count from `2,838` to **`3,014`**.
- **Deferred / dropped / rejected**: **37** Class B/C candidates deferred out of this Class A batch; **27** dropped or rejected (including `fable-safe-prompt` rejected under `R3`/`R20` for safety-classifier evasion — `reviews/rejected/fable-safe-prompt.md` — and `k-dense-ai-scvi-tools` dropped under `R22` for frontmatter/repo-root licence ambiguity).
- **Release & distribution pack**: added `docs/MCP-DIRECTORY-SUBMISSIONS.md` with copy-paste submission metadata for Official MCP Registry (`mcp-publisher publish`), Smithery, Glama, PulseMCP, and Awesome MCP Servers, plus `v1.0.0` soak/tag checklist.

## 2026-12-28 - Batch 013 sign-off (176 Class A skills approved -> 3,014 live)

- **Maintainer sign-off (`@alphaahad`)**: approved all **176** prepared Batch 013 Class A skills (`129` clean unmodified + `47` modified with `CHANGES.md`), raising the live approved registry from `2,838` to **`3,014`** across `19` markets and `135` roles (**crossing the 3,000+ approved milestone!**).
- Regenerated `.claude-plugin/marketplace.json` (`3,014` skills), RSA-2048 signed all `3,014` approved skills in `signatures/registry.json`, synced `README.md` / `FLOW.md`, verified all CI checks & unit tests, rebuilt `site/dist`, and pushed to `origin main` for live Vercel deployment. Only the `41` cap-held `mohitagw15856/pm-claude-skills` Class B/C skills remain in `awaiting-sign-off`.

## 2026-12-28 - Zero-involvement roadmap build (Drift watch, PR triage bot, 12 kits, 15 i18n pages, Search v2)

- **Upstream drift & security watch (`Horizon 2.2`)**: added read-only `scripts/check_upstream_drift.py` + weekly `.github/workflows/upstream-watch.yml` (ISO week mod 4 rotating slice across all 177 pinned third-party repos, security/CVE/fix regex mapped to pinned paths, 800-call budget, offline unit tests in `tests/test_upstream_drift.py`).
- **Community PR triage bot (`Horizon 3.3`)**: added two-workflow privilege-separated triage (`pr-skill-triage.yml` read-only data inspection + `pr-skill-triage-comment.yml` artifact-only sticky comment) backed by `scripts/pr_triage.py` and `tests/test_pr_triage.py` (schema, hash, scanner, risk class, licence, `CHANGES.md`, `R23`, source cap, protected-file guard, DCO sign-off).
- **5 new curated kits (`7 -> 12`)**: added `solo-founder-launch`, `academic-researcher`, `real-estate-and-trades`, `personal-finance-reset` (`R23`-verified), and `devops-incident-response` in `kits/`, plus `/for/<segment>/` templates and dynamic kit count in `scripts/build_site.py`.
- **Multilingual starter pages (`Horizon 3.2`)**: added `es`, `fr`, `de`, `hi`, `pt` editions of `everyday`, `job-seekers`, and `teachers` (`15` pages at `/for/<segment>/<lang>/` via `site/src/i18n/` and `build_translations()`), `<html lang>`, language switcher pills, `hreflang` alternates, and `tests/test_kits_and_i18n.py`.
- **Search v2 & live health fix (`Horizon 3.4`)**: added `9` fallback synonym groups (`plumber`, `escrow`, `401k`, `taxation`, `dissertation`, `bibliography`, `k8s`, `groceries`, `passport`) to both `api/_search.py` and `site/src/assets/search.js` (`0` zero-result misses on the 41-query battery; `22/22` parity fixtures passing), fixed `scripts/check_live_health.py` to validate both `/api/v1` and `/api/v1/skills`, and synced `docs/AUTOMATION.md`, `docs/README.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `site/README.md`, and `.github/PULL_REQUEST_TEMPLATE.md`.

## 2026-12-29 - Comprehensive 15-Domain E2E QA Audit (228 checks, 6 fixes)

- Executed full 15-domain E2E QA across the repository, `3,055` skill folders (`3,014` approved + `41` awaiting), offline RSA-2048 verification of all `3,014` signatures (`0` invalid, tamper test exit `1`), `3,231` built HTML files (`126,754` internal links, `0` broken), Search v2 (`41/41` queries, `22/22` parity fixtures), live MCP v3.1.0, REST API v1, cookieless analytics, CLI, Phase 5 workflows, `159` unit tests, and live 4-viewport Chrome QA (`1440px`/`768px`/`390px`/`360px`) — documented item-by-item in `reviews/E2E-QA-REPORT-2026-12-29.md`.
- **6 defects found & fixed with regression tests (`tests/test_kits_and_i18n.py`, `tests/test_pr_triage.py`)**:
  1. `scripts/build_site.py`: copy root `server.json` into `site/dist/server.json` so `https://darts.surf/server.json` serves HTTP `200` (was `404`).
  2. `site/src/clients.json` & `scripts/build_site.py`: added `antigravity` client setup page (`/clients/antigravity/`) and dynamic `Remote MCP for 11 clients` nav subtitle.
  3. `site/src/assets/site.css`: removed inherited `max-height: 22rem` on `.search-results-full .result-list` so `/search/` displays full-height results.
  4. `site/src/assets/site.css`: added mobile top padding on `.pre-wrap pre` (`<=680px`) so the floating `Copy` button never overlaps code lines.
  5. `scripts/audit_r23.py`: added Chinese R23 boundary patterns (`482/482` regulated skills matched, `0` false positives on `block-deal-monitor`/`wjs-trading-diary`) and gated writing `reviews/R23-AUDIT-2026-12-21.md` behind `--write`.
  6. `tests/test_pr_triage.py`: captured stdout in `test_main_end_to_end` so `unittest` runs cleanly with `0` warnings and `0` stdout noise.

## 2026-12-30 - Independent peer review fixes (Privacy, OSV monitor, live health, Vercel reproducibility, 41 cap-held retirement)

- **AI search privacy & opt-in (`/api/recommend`)**: removed automatic background posting of raw search queries in `site/src/assets/site.js`; replaced with an explicit click-to-run **Improve ranking with AI** button (disabled automatically under DNT/GPC). Added server-side DNT/GPC handling, project-scoped Vercel preview origin matching, and `GEMINI_MODEL` env configuration (2-model cap) in `api/recommend.py`. Unified privacy disclosures naming Upstash Redis (90-day cookieless counters) and Google Gemini (opt-in AI rerank) across `about.html`, `stats.html`, `site/README.md`, `AGENTS.md`, and `CLAUDE.md`.
- **Origin hardening (`/api/event`)**: restricted preview origin allowlist from wildcard `*.vercel.app` to project-scoped `^https://(?:darts|skilling)(?:-[a-z0-9-]+)?\.vercel\.app$`.
- **Monthly monitor & workflow SHA pinning**: fixed `.github/workflows/monthly-monitor.yml` OSV exit-code handling (`0=clean`, `1=advisories-found`, `2/other=skipped-offline`, preserving stderr in `osv-summary.txt`), pinned all `@v4` actions (`checkout`, `upload-artifact`, `download-artifact`) to full commit SHAs across all workflows, and quoted dispatch args in `upstream-watch.yml`.
- **Live health & Vercel reproducibility**: rewrote `scripts/check_live_health.py` to validate real offline `api.health.health_payload()` and `api.v1.route()` responses and exit non-zero on errors in `--json` mode; codified `buildCommand` and `outputDirectory` in `vercel.json`; added `scripts/check_proof_counts.py` enforced in `checks.yml`.
- **Source concentration cap resolution (`@alphaahad` decision)**: kept the `15%` cap and cleanly retired the `41` cap-held `mohitagw15856/pm-claude-skills` `awaiting-sign-off` folders from `skills/` (documented in `reviews/RETIRED-CAP-HELD-2026-12-30.md`; historical `reviews/` preserved), clearing `awaiting-sign-off` to **0**.
- **Docs, dynamic counts, `.gitignore` & behavioral tests**: synced `CLAUDE.md`, `docs/AUTOMATION.md`, `site/README.md`, `README.md`; made market/role counts dynamic in `build_site.py` and `stats.html`; added `brag-output/` to `.gitignore`; added behavioral tests in `tests/test_recommend.py`, `tests/test_check_live_health.py`, and `tests/test_analytics.py`.

## 2026-12-30 - Zero-budget SEO, GEO & AEO foundation (Part A)

- **Social preview card (`og:image`)**: generated `1200×630` Swiss Atelier `site/src/assets/og-card.png` and wired `og:image`, `twitter:image`, and `twitter:card="summary_large_image"` into `site/src/templates/base.html`.
- **Schema.org JSON-LD (100% CSP-safe)**: emitted `WebSite` (`SearchAction`) + `Organization` on `/`, `SoftwareApplication` + `BreadcrumbList` on all `3,014` skill pages, `CollectionPage` + `BreadcrumbList` on all `12` kit pages, `HowTo` + `BreadcrumbList` on all `11` client setup pages, and `FAQPage` matching the new AEO FAQ section on `/about/`.
- **GEO / LLM discovery & indexing**: `scripts/build_site.py` now generates `/llms.txt` and `/llms-full.txt`, adds `<lastmod>` dates to `sitemap.xml`, explicitly welcomes AI search crawlers (`OAI-SearchBot`, `PerplexityBot`, `Claude-SearchBot`) in `robots.txt`, and publishes the static IndexNow verification key alongside `scripts/ping_indexnow.py`.
- **Programmatic on-page SEO**: keyword-tuned titles for skill, kit, and client pages, plus automatic **More in `<Role>`** internal cross-links (up to 6 related skills) on every skill page; covered by `tests/test_seo_geo.py`.
- **Distribution & full-site structured data**: updated GitHub repo homepage/description/10 topics (`gh repo edit`), refreshed `docs/MCP-DIRECTORY-SUBMISSIONS.md` to `3,014` skills / `11` clients, added ready-to-paste Show HN / Reddit / Dev.to kit in `docs/LAUNCH-CONTENT-KIT.md`, added `CollectionPage` + `BreadcrumbList` JSON-LD to all `19` market & `135` role pages, and generated an Atom 1.0 feed at `/feed.xml`.

## Open items

- **Directory submissions & `v1.0.0` soak**: submit `server.json` to Official MCP Registry / Glama / Smithery / PulseMCP (see `docs/MCP-DIRECTORY-SUBMISSIONS.md`), observe live `/stats/` + monthly monitor for 30 days, then tag `v1.0.0`.
- **Periodic re-reviews**: monitored automatically on the 1st of each month by `.github/workflows/monthly-monitor.yml`.
- **Agent-behaviour prompt tests** in the sandbox harness (deferred, low priority).
