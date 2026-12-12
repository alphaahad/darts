# Review record: resume

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: Read all files. The upstream diff matches CHANGES.md (invent-details instruction replaced with placeholders; PDF claim and promo link removed; notice present); LICENSE is verbatim. The pasted-text-as-data line is upstream. The no-fabrication fix is the right call for a document sent to third parties.
Blockers: none
Proposed changes:
1. `SKILL.md`, Inputs: "(rough notes fine; the skill quantifies them)" should become "(rough notes fine; the skill turns them into accomplishment bullets)". The leftover wording contradicts the new "never invent a number" rule.
Decide: none

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
