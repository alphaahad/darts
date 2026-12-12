# Review record: ab-testing

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE AS IS
Checked: All files are identical to upstream @64d38bd and LICENSE is the root MIT licence. I spot-checked the sample-size table (1%/10%, 3%/20%, 10%/50%, 20%/100%), the duration example (90/10 allocation gives 20 days) and eval 7 (p ≈ 0.117); all are correct. The p-value and confidence-interval wording follows the ASA statement.
Blockers: none
Proposed changes:
1. source.json `description`: replace the cut-off text with the full SKILL.md frontmatter description (318 characters). Reason: the site shows a mid-word cut.
Decide: none

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
