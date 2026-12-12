# Review record: non-conformance-report-draft

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: SKILL.md, LICENSE, source.json; byte-identical to upstream (only LICENSE added). Note: there is no CHANGES.md, so the "Added file: LICENSE" line other skills carry is missing. That is minor.
Blockers: none.
Proposed changes:
1. `SKILL.md`, "Working from a brief": replace `Infer what is missing, label each inference, and never refuse for missing context; mark anything that cannot be confirmed as unverified.` with `Fill in structure and wording from what is supplied, but never infer requirement values, measured values, sample sizes, quantities, lot numbers, locations or shipment status: leave each as [to confirm] and list it under Assumptions and gaps.` Do the same in Required Inputs: `else infer and label` → `else mark [to confirm]`. Reason: an NCR is a quality record. Inferred measurements or quantities become fabricated record entries that can wrongly release or ship suspect product.
Decide: none.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
