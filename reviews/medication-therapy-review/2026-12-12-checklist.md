# Review record: medication-therapy-review

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: all files; the upstream diff matches CHANGES.md (patient/carer section, statin row, promo link; notices present). The CHANGES.md "Original" link is repo@commit rather than the folder path, which is cosmetic. R23 handling is good.
Blockers: none.
Proposed changes:
1. `references/worked-example.md`, Reconciliation line: `11 on record · 9 actually taking` → `11 on record · 10 of them actually taken (one self-stopped), plus 1 OTC not on any list`. Reason: the brief's own facts give 10 (11 minus the stopped statin; the ward-stopped item and the halved item are still taken). "9" is a self-contradicting example.
2. Same file, "Discussed with patient": replace `Declined to stop the halved antihypertensive entirely — wants the dizziness discussed with the GP first, which is recorded and reasonable.` with `Prefers to stay on the halved antihypertensive dose until the dizziness is discussed with the GP, which is recorded and reasonable.` Reason: no recommendation proposed stopping it (row 4 asks for a review at the dose taken), so "declined to stop" contradicts the table.
Decide: none.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
