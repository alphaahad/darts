# Review record: small-claims-prep

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: SKILL.md. The diff matches CHANGES.md: promo link removed, limitation-period and pre-action check added, and when to get advice. R23 is met. Every jurisdiction-specific point is marked "verify locally".
Blockers: none
Proposed changes:
1. In `SKILL.md` Framework item 1, append: ` If the time limit for bringing the claim is close, do not let the demand's pay-by date run past it: check the deadline first and get advice.` Reason: the skill insists on demand-before-filing (framework, quality check and anti-pattern). A user near the limitation date could follow that advice and lose the claim. The existing note mentions the time limit only in passing.
Decide: none

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
