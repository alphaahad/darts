# Review record: restaurant-table-manager

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE AS IS
Checked: Read all files. The upstream diff matches CHANGES.md (formula fix, illustrative labels, draft-only SMS, no card numbers, advisory description; notice present); LICENSE is verbatim. I re-checked every corrected figure: 133 covers/$5,985; +17 covers/$750; $540 and $450 no-show costs; about 17% fewer covers. All are right.
Blockers: none
Proposed changes: none (optional: the wait-estimate example in Step 5, item 1, could also be labelled "example only", like the others)
Decide: none

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
