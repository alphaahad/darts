# Review record: parent-conference-prep

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: SKILL.md read. Upstream diff at 17867dc matches CHANGES.md. The hash matches upstream.
Blockers: none
Proposed changes:
1. `SKILL.md`, "Student privacy": add "If the concern may involve special educational needs, a disability, health or safeguarding, do not suggest a diagnosis. Follow school policy and involve the right staff (for example the SEN coordinator, counsellor or safeguarding lead)." Reason: teachers prepping "behaviour" conversations are the likeliest users to have an agent hint at ADHD and similar diagnoses.
2. `CHANGES.md`: record that `LICENSE` was added from the repository root. The upstream folder had none.
Decide: none

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
