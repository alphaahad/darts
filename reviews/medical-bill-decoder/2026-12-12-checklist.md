# Review record: medical-bill-decoder

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: all files; the upstream diff matches CHANGES.md exactly (SKILL.md and worked-example.md, both with notices). The worked-example arithmetic is right (1,240+580+95+210+215 = 2,340), and the 96372 fix is correct. R23 disclaimer and referral are present.
Blockers: none.
Proposed changes:
1. `SKILL.md`, Output Format item 1: replace `what's disputable, and a realistic target number.` with `what's disputable, and what stays unknown until the provider or insurer responds (give no target number or range).` Reason: the preparer removed the invented outcome range from the worked example, but the template still asks for a "realistic target number". That contradicts the corrected example and the anti-pattern "Do not promise outcomes".
Decide: none.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
