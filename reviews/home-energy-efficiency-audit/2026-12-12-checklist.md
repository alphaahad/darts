# Review record: home-energy-efficiency-audit

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE AS IS
Checked: SKILL.md, LICENSE (identical to grimoire-core root), source.json, CHANGES.md; upstream diff at 8556c2c is fully covered by the five declared rows (verified: label removed, figures/IRA credit/ENERGY STAR citation removed, US scope, hazard + professional-testing notes; ACH50 targets kept but softened to "commonly cited... check your climate zone"). HERS reference (100 = 2006 IECC) is correct. Mentions of energy.gov / ENERGY STAR are pointers to official sources for the user's own question, not promotion.
Blockers: none
Proposed changes: none
Optional: front matter `name: audit-home-energy-efficiency` differs from the folder id. Many skills in the repo do this, so treat it collection-wide rather than here.
Decide: none

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
