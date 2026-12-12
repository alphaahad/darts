# Review record: personal-budget-planner

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: all 4 skill files read. Upstream diff at f9a456b matches CHANGES.md. I recomputed the corrected example and it is right: $3,320 spent; $2,325, $695 and $780 sum to $3,800; $980 after month 1. The hash matches upstream.
Blockers: none
Proposed changes:
1. `source.json` → `authors[0].name`: `"JayRHa"` → `"Jannik Reinhard (JayRHa)"`. Reason: the LICENSE names Jannik Reinhard as copyright holder, and CREDITS asks for the real author's name.
2. `SKILL.md`, "When to use vs. not": add "Tell the user once, near the start, that this is budgeting education, not licensed financial advice." Reason: the disclaimer is currently for the agent only. personal-finance shows it to the user, and the two should be consistent. This needs a notice and a CHANGES row.
3. `CHANGES.md`: record that `LICENSE` was added from the repository root.
Decide: none

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
