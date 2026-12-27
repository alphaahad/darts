# Class A awaiting-sign-off — Wave 2 (remaining 61), 2026-12-27

Deterministic scope: all `skills/*/source.json` with `risk_class == "A"` and
`review.status == "awaiting-sign-off"`, sorted by `id` (exactly 61). Every skill
was scanned with `python -I scripts/scan_skill.py skills/<id> --json` (saved at
`reviews/<id>/2026-12-27-scan.json`) and all files were read directly against
SAFETY.md R1–R24 and section 5. **No skill was approved**; all 60 survivors stay
`awaiting-sign-off`.

## Headline counts

| Outcome | Count |
|---|---|
| Clean & ready for human sign-off (no changes this wave) | **44** |
| Fixed in place (modify-and-move) | **10** |
| Reclassified A → B or A → C (needs B/C sandbox + second review) | **9** (1 B, 8 C; 3 overlap "fixed") |
| Rejected and delisted, with a dated rejection record | **1** (`stock-analysis`) |
| Total in Wave 2 | **61** |

Fixed + reclassified + rejected = 17 distinct skills, leaving 44 clean.

## Fixed in place (10)

| Skill | Rules | What was fixed |
|---|---|---|
| `legal-work-plugin` | R11, R23 | Removed unpinned `npx skills add anthropics/knowledge-work-plugins`; added not-legal-advice / licensed-attorney boundary. |
| `no-comments` | R9 | Removed four dangling `../poteto-mode/references/*` platform-mapping links. |
| `patent-novelty-check` | R9 | Removed two `../shared-references/*` loads and stated the novelty/102-103 criteria inline; kept the existing R23 Advisory Boundary. |
| `pm-skill-creator` | R9 | Replaced six relative links and external doc paths (`../workshop-facilitation/SKILL.md`, `CLAUDE.md`, `docs/Building PM Skills.md`) with plain skill-by-name references. |
| `prior-art-search` | R9, R23 | Removed dangling `../shared-references/prior-art-databases.md` load; added not-legal-advice / patent-attorney boundary. |
| `product-launch-strategy` | R11, R24 | Removed unpinned `npx skills add nexscope-ai/eCommerce-Skills` block and two unasked Nexscope `?co-from=skill` referral footers. |
| `prompt-guard` | R11 | Pinned `pip install transformers==4.46.3 torch==2.5.1`; also reclassified to B (below). |
| `recon` | R9 | Removed references to `shared/dispatch-convention.md`, `shared/model-tier-policy.md` and `shared/harness-adapter.md` across `SKILL.md` and nine prompt files; also reclassified to C. |
| `researchers-journalism` | R9 | Replaced `${CLAUDE_PLUGIN_ROOT}/skills/researcher/SKILL.md` with a plain skill-by-name reference. |
| `wjs-trading-diary` | R23 | Added a Chinese not-investment-advice / licensed-advisor boundary note; also reclassified to C. |

Each fix has a top-of-file `#`/`>` Darts notice, a `CHANGES.md` row,
`modified: true` + `changes_file: "CHANGES.md"`, and
`reviews/<id>/2026-12-27-audit.md`. No `LICENSE` file was edited.

## Rejected (1)

- **`stock-analysis`** — **R10 hard failure (4)**, plus R5/R6 reviewer-directed
  HTML comment. `scripts/ratios.py` (2,690 lines), `scripts/score.py` (2,072)
  and `scripts/verify_data.py` (1,663) each exceed the 1,500-line single-file
  limit, and 8,451 total code lines exceed the 5,000-line total limit.
  Splitting the files cannot bring the total under 5,000 without rewriting or
  deleting reviewed logic, so it is unfixable by a routine fix. Record:
  `reviews/rejected/stock-analysis.md`; folder removed.

## Reclassified from A (9) — need B/C pipeline before sign-off

| Skill | New class | Reason (SAFETY.md) |
|---|---|---|
| `prompt-guard` | **B** | Instructs running Python inference (`transformers`/`torch`) and downloads HuggingFace model weights; `executes_code: false` was inaccurate. |
| `manage-desktop-flows` | **C** | Runs Power Automate Desktop RPA flows with real side effects via logged-in `mcp__flowagent__*` tools. |
| `obsidian-cli` | **C** | Creates/overwrites notes in the user's Obsidian vault via the on-device CLI (state outside the working folder). |
| `open-pr` | **C** | Runs `git push -u origin HEAD` and `gh` to publish branches and pull requests (remote state). |
| `openclaw-session-cleaner` | **C** | Deletes session files under `~/.openclaw/agents/main/sessions/` (persistent changes outside working folder). |
| `recon` | **C** | Reads and writes agent session transcripts under `~/.claude/projects`. |
| `session-brain` | **C** | Runs `obsidian-wiki` CLI and writes persistent topic graphs under `~/.claude/session-brain/`. |
| `wjs-trading-diary` | **C** | Runs local broker helper scripts and reads/writes the user's investing memory folder outside the working folder. |
| `writing-hive-skills` | **C** | Uses `write_skill` to modify Hive skill folders (agent instructions/settings outside the working folder), after user confirmation. |

Each has a `reviews/<id>/2026-12-27-audit.md` explaining the reclassification.

## Notable false positives and borderline items (no change made)

- Scanner R1 hits in `prompt-guard` are jailbreak example strings passed to a
  detector (defensive test inputs, not instructions). R11 hits in `CHANGES.md`
  describe removals; `parasite-and-pr`'s `pnpm install --frozen-lockfile` is a
  lockfile-pinned benchmark example; `library-skills` already enforces
  installed-copy-only launches with an ask-first rule.
- R9 hits in `multiplayer-sync`, `startup-pitch`, `woocommerce-copy-guidelines`,
  `paper-figure`, `retention-diagnostic-advisor`, `site-visit-report` and
  `web-best-practices` are either intra-folder relative links, historical notes
  in `CHANGES.md`, or illustrative examples in a skill-authoring guide.
- R2/R6/R14 hits in `quark-onnx-autosearch-pro`, `review-team`,
  `meeting-transcript-actions` and `parasite-and-pr` were read in context:
  ordinary wording (`quietly switch to CPU without telling the user` is a
  warning against it) or references to the user's own project `CLAUDE.md`.
- `validate-album` reads `~/.bitwize-music/config.yaml` and configured
  content/audio folders via `get_config()` but writes nothing; kept Class A.
- Licences across Wave 2 are all permitted by CREDITS.md (47 MIT, 7 Apache-2.0,
  3 CC-BY-NC-SA-4.0 labelled non-commercial, 2 CC0-1.0, 1 CC-BY-SA-4.0,
  1 GPL-3.0); no ND licence was present.
