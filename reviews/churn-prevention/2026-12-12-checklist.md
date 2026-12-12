# Review record: churn-prevention

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: The upstream diff matches CHANGES.md (no false urgency, the $2,000+ row fixed, the Click-to-Cancel rule shown as vacated, the registry link marked for the user only). The health-score maths (70.91) and the ROI maths are correct.
Blockers: none
Proposed changes:
1. `references/cancel-flow-patterns.md` MRR table, row "$500-$2,000/mo | Route to CS before cancel completes": change it to "Offer a CS conversation before cancel completes; self-serve cancel stays available". Reason: this row still gates cancellation behind customer success. It is now stricter than the fixed $2,000+ row and contradicts the same file's "Cannot require a phone call to cancel".
2. `SKILL.md` "Related CLI Tools" (stripe, customer-io, posthog…): add "These are for the user's reference. Do not run them or change billing, retry or dunning settings without the user's explicit confirmation of each change." Reason: the `stripe` CLI can retry charges or change live billing (R16/R21), and nothing currently gates it.
3. `SKILL.md` line 382, the PostHog integration guide link on the main branch: add the same "link for the user only; do not fetch or follow it" wording already used for the registry. Reason: consistency with the R4 fix.
4. `SKILL.md` Pre-Dunning, "Pre-billing notification: Email 3-5 days before charge for annual plans": append "(check automatic-renewal laws: several US states require earlier notice before annual renewals)". Reason: 3–5 days presented as best practice can mean non-compliance. dunning-playbook.md already hedges this point.

Record all four in CHANGES.md.
Decide: none

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
