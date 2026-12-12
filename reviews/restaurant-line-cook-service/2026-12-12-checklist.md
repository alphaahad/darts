# Review record: restaurant-line-cook-service

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: Read all 7 files. The upstream diff matches CHANGES.md (US-values notes in SKILL.md, playbook and vocabulary; the rest-time wording; notices present); LICENSE is verbatim. I re-derived the worked-example arithmetic (46→50 par, 35% pull, 68 demand, 18 shortfall) and it is correct. The UK 8°C/63°C example is correct.
Blockers: none
Proposed changes:
1. `SKILL.md`, Sources, ServSafe line: "ground meat 155°F/15 sec" should become "ground meat 155°F for 17 sec". The current FDA Food Code (3-401.11) and current ServSafe use 17 seconds.
Decide: none

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
