# Review record: interview-prep

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE AS IS
Checked: SKILL.md, LICENSE (Apache-2.0, verbatim), records; byte-identical to upstream. `copyright: null` is acceptable because the Apache text has no copyright line and there is no NOTICE file. The verified-creator label is correct (Anthropic).
Blockers: none.
Proposed changes (optional): 1. In `SKILL.md`, add under the principles: `Do not include questions about protected characteristics (age, family plans, religion, health, nationality and similar); what is unlawful to ask varies by country.` This would make it modified, so it needs CHANGES.md and a notice.
Decide: none.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
