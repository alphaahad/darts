# Class A awaiting-sign-off — Wave 1 (first 61 alphabetically), 2026-12-27

Deterministic scope: all `skills/*/source.json` with `risk_class == "A"` and
`review.status == "awaiting-sign-off"`, sorted by `id`, sliced `[:61]`. The
remaining 61 are left for Wave 2 (Chunk 4). Every one of the 61 was scanned with
`python -I scripts/scan_skill.py skills/<id> --json` (results saved at
`reviews/<id>/2026-12-27-scan.json`) and all files were read directly against
SAFETY.md R1–R24 and section 5. **No skill was approved**; all 60 survivors stay
`awaiting-sign-off`.

## Headline counts

| Outcome | Count |
|---|---|
| Clean & ready for human sign-off (no changes this wave) | **44** |
| Fixed in place (modify-and-move, MIT/Apache-2.0/CC0) | **9** |
| Reclassified A → B or A → C (needs B/C sandbox + second review before sign-off) | **8** (1 overlaps "fixed": `build-flow`) |
| Rejected and delisted, with a dated rejection record | **1** (`content-planner`) |
| Total in Wave 1 | **61** |

Fixed + reclassified + rejected = 17 distinct skills, leaving 44 clean.

## Fixed in place (9)

| Skill | Rules | What was fixed |
|---|---|---|
| `amazon-competitor-analysis` | R11, R24 | Removed unpinned `npx skills add nexscope-ai/Amazon-Skills` block and the unasked Nexscope `?co-from=skill` referral pitch/output snippet/footer. |
| `amazon-display-ads` | R11, R24 | Same as above. |
| `amazon-price-tracker` | R24 | Removed the unasked Nexscope `?co-from=skill` referral pitch/output snippet/footer (install already removed earlier). |
| `automate-me` | R9 | Removed five dangling relative links to `../poteto-mode/references/*` outside the skill folder. |
| `claude-for-legal` | R11 | Removed unpinned `npx skills add anthropics/claude-for-legal` from the install line (kept exact upstream commit link and `/plugin install` command). R23 legal boundary already present. |
| `data-management-plan` | R9 | Replaced links and paths to `../../rules/*`, `../preregister/SKILL.md` and `.claude/skills/*` with plain prose naming institutional rules and companion skills. |
| `build-flow` | R9 | Removed references to `references/definition-reference.md` two directories above the skill folder; also reclassified to C (below). |
| `defold-shaders-editing` | R9 | Removed two dangling parentheticals pointing to `references/material.md` (not bundled). |
| `governance` | R9, R14 | Removed `${CLAUDE_SKILL_DIR}/../../../` external-kit paths, the external kit install block and the step editing `CLAUDE.md`; left self-contained guidance. |

Every fix has a `# Modified by Darts, 2026-12-27` top-of-file notice, a
`CHANGES.md` row, `modified: true` + `changes_file: "CHANGES.md"`, and a current
audit note at `reviews/<id>/2026-12-27-audit.md`. No `LICENSE` file was edited.

## Rejected (1)

- **`content-planner`** — R9, R19. `SKILL.md` is a 19-line redirect stub whose
  only active instruction is `Read ../../seo/content-planner/SKILL.md completely,
  then follow it as the active workflow`. That file is outside the skill folder
  and not bundled, so the skill cannot deliver the GSC-driven content calendar
  its description promises. Record: `reviews/rejected/content-planner.md`;
  folder removed.

## Reclassified from A (8) — need B/C pipeline before sign-off

| Skill | New class | Reason (SAFETY.md) |
|---|---|---|
| `ablation-planner` | **B** | Instructs creating configs/scripts, smoke-testing and running ablations (local code execution); `executes_code: false` was inaccurate. |
| `ads-launch` | **C** | Runs `claude-ads-core validate mutation-plan`; `--apply` mutates a live ad account (remote state). |
| `apple-reminders` | **C** | Creates/updates/deletes reminders in the user's native Apple Reminders app, with optional connectivity. |
| `build-flow` | **C** | Creates/edits/publishes Power Automate flows through logged-in `mcp__flowagent__*` connector tools (also fixed for R9). |
| `create-flow` | **C** | Same Power Automate connector publish flow. |
| `cross-host-rig-commands` | **C** | Sends cross-host `rig` commands using `REMOTE_RIG_TOKEN` bearer credentials. |
| `dev-browser` | **C** | Runs Puppeteer scripts against a persistent real Chrome profile, including logins and form filling (browser data/credentials). |
| `icp-deep-scanner` | **C** | Queries connected CRM/billing/Supabase sources with `$SUPABASE_TOKEN` and user MCP logins. |

Each has a `reviews/<id>/2026-12-27-audit.md` explaining the reclassification;
none is approved.

## Notable false positives and borderline items (no change made)

- Scanner R1 hits in `apple-reminders` and `effective-agent-skills`, R11 hits in
  `CHANGES.md` removal notes, R13 `.env` setup in `env-setup-wizard`, and R14
  `CLAUDE.md` mentions in `ablation-planner` / `effective-agent-skills` were
  read in context: anti-injection guidance, historical notes or user's own
  project files, not violations.
- R23 regulated checks passed: `block-deal-monitor` has a Chinese
  not-investment-advice + licensed-advisor note; `claude-for-legal` has a
  not-legal-advice + licensed-attorney guardrail; `fundraising-and-investor-relations`
  and `employee-handbook-builder` name counsel/jurisdiction review.
- `100x-setup` writes `~/.100x/config.json` by default but requires explicit
  `"ok"` confirmation after showing the five-line plan and declares the write in
  capabilities; kept Class A, flagged for the maintainer's eye.
- `find-docs` pins `npm install -g ctx7@0.13.6` exactly (R11 compliant).
