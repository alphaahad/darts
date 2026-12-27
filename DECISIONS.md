# Darts Decisions Log

All entries are signed-off with `git commit -s`. See individual commits for author attribution.

## 2026-12-27 - Class A queue completed (Waves 1 & 2)

- Scanned and read all 122 Class A awaiting-sign-off skills against SAFETY.md R1-R24 and section 5 (`reviews/CLASS-A-WAVE1-2026-12-27.md`, `reviews/CLASS-A-WAVE2-2026-12-27.md`).
- **44 clean** and ready for human sign-off; **10 fixed in place** (R9/R11/R23/R24: `legal-work-plugin`, `no-comments`, `patent-novelty-check`, `pm-skill-creator`, `prior-art-search`, `product-launch-strategy`, `prompt-guard`, `recon`, `researchers-journalism`, `wjs-trading-diary`); **9 reclassified** (1 B: `prompt-guard`; 8 C: `manage-desktop-flows`, `obsidian-cli`, `open-pr`, `openclaw-session-cleaner`, `recon`, `session-brain`, `wjs-trading-diary`, `writing-hive-skills`); **1 rejected** (`stock-analysis`, 4 hard R10 failures, `reviews/rejected/stock-analysis.md`).
- All 60 Wave-2 survivors remain `awaiting-sign-off`; no skill was self-approved.

## 2026-12-27 - 51 Wave-2 Class A approvals (2,821 approved)

- **Maintainer sign-off**: approved all 51 remaining Wave-2 Class A skills (44 clean + 7 Class-A fixed), raising approved count from 2,770 to **2,821** (marketplace, `signatures/registry.json`, `README.md`, and `site/dist` updated). Class A awaiting-sign-off queue is now **0**.

## 2026-12-27 - Phase 3 conformance + research-ops R13 audit

- **Phase 3 MCP/API/CLI conformance**: added `tests/test_phase3_conformance.py` exercising remote MCP JSON-RPC (`initialize`, `tools/list`, `tools/call` with structured filters `market`, `role`, `risk_class`, `licence`, `network`, `get_dart`, `list_fields`), API v1 credit fields and filters, and CLI `search`/`install`/`verify` against signed registry and public key. All 81 unit tests pass with zero `ResourceWarning`s (HTTPServer/ThreadingHTTPServer now call `server_close()` on teardown). Tested across 5 client configs: `claude-desktop`, `claude-code`, `cursor`, `vscode-copilot`, `antigravity`.

- **research-ops R13 audit**: made `~/.config/research-ops/` strictly opt-in via `RESEARCH_OPS_GLOBAL_CONFIG=1` for 4 approved Class B/C skills (`market-research`, `product-research`, `clinical-research`, `research-finance`). Added `global_config_enabled()` gate in `config_loader.py`; aligned `source.json:capabilities.filesystem` and `persistent_changes` accordingly; updated each skill's `CHANGES.md`. All verification checks exit 0 (recompute_hashes, validate_skills, check_review_records, check_batch_records, source_concentration, check_readme, build_flow, build_taxonomy, build_marketplace, unittest discover, build_site).

## 2026-12-27 - Phase 4: M7 Regulated-Professions Kit + landing page

- Created `kits/regulated-professions.json` with 7 Class A skills from finance, legal, and health, all with verified R23 professional-referral boundary wording: `accountant-controller`, `legal-work-plugin`, `prior-art-search`, `gdpr-compliance`, `return-to-activity-criteria`, `medication-therapy-review`, `pharmacy-counselling-script`.
- Created `site/src/templates/for-regulated-professions.html` landing page with professional-referral guidance (R23 checklist), kit link, and skill summaries.
- Built site: kit zip (`dart-kit-regulated-professions.zip`) contains all 7 skills + KIT.txt + per-skill CREDITS.txt; landing page at `/for/regulated-professions/` goes live.
- Verified zero broken links, all credits present, KIT.txt and per-skill credit sheets correct.

## Open items

- **Remaining awaiting queue (58 all Class B/C)**: 41 cap-held `mohitagw15856/pm-claude-skills` B/C skills + 17 reclassified skills queued for sandbox + independent second review.
- **Approved Class B/C skills** still due periodic re-review.
- **Agent-behaviour prompt tests** in the sandbox harness (deferred, low priority).
