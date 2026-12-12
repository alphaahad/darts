# Review record: sleep-reset-plan

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE AS IS
Checked: SKILL.md. The diff matches CHANGES.md: promo link removed, drowsy-driving line and not-medical-advice line added. The advice is mainstream sleep hygiene (fixed wake time, morning light, an approximately 8-hour caffeine cutoff, and the 20-minute get-up rule). Insomnia and apnea signs are referred to a doctor, and medication is excluded.
Blockers: none
Proposed changes: none
Decide: none

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
