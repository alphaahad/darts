# Review record: performance-review

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: SKILL.md read. Upstream diff at ac1fedc matches CHANGES.md exactly (connectors note only). LICENSE is verbatim, including the stray trailing text that CHANGES.md notes. The hash matches upstream.
Blockers: none
Proposed changes:
1. `SKILL.md`, Calibration template, "Rating Distribution" table: the `Company Target` cells `~15-20%`, `~60-70%`, `~10-15%` → `[company target, if any]`. Reason: these are invented forced-distribution norms presented as the company's target. An agent will copy them into real calibration docs.
2. `SKILL.md`, "Tips": add "5. **Keep it fair and lawful.** Base ratings on documented work. Leave out health, disability, pregnancy or family leave, age, religion and other protected characteristics. Ratings that lead to a performance plan, pay cut or dismissal should go past HR, because employment law differs by country." Reason: this is HR output about real people, with legal consequences. Upstream has no fairness or escalation line.
Decide: the optional HRIS and project-tracker connectors are described in the text, but the capability schema has no field for them. The same applies to 4 other knowledge-work-plugins skills. Accept `network: []`, since the host's connectors make the calls, not the skill?

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
