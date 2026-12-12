# Review record: tax-guide

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: SKILL.md. The diff matches CHANGES.md: US-only scope, user-visible not-tax-advice wording, the "Before you file" section, the corrected claim about itemising, and the no-fetch line on links. LICENSE matches the root. The skill writes `tax-guide-output.md` only after asking, which matches the declared write scope `working-folder`.
Blockers: none
Proposed changes:
1. Routing gap in `SKILL.md` Phase 2. A user who is fully self-employed (`income_type` c), or who has multiple income types (d) with two or fewer 1099s and no complexity flags, matches **no** rule. Under "Self-file with care", add the bullet `` - `income_type` is (c) fully self-employed or (d) multiple types `` and, after the "(If rules conflict...)" line, add `If no rule matches, use Self-file with care.`
2. R24: the workflow table puts the author's site pages into the user's report as steps. Some of them have nothing to do with the user's taxes. (a) Delete the rows "New to Claude Code" (Essentials, How Skills Work) and "Power user" (Architecture Patterns, Starter Templates). (b) In the Phase 3 template section 3, change `Step N: [Action] — [Link to relevant page/skill]` to `Step N: [Action]`, then add one line after the steps: `Optional reading from the skill's author: [matching links]`. Reason: line 168 already says to offer these as optional reading, but the report template still puts them inline.
3. In the document checklist, add a row: `| Other common forms (ask) | 1099-R (pensions, IRA withdrawals), SSA-1099 (Social Security), 1099-G (unemployment, state refund), 1098-T (tuition), 1095-A (Marketplace health insurance), 1099-SA/5498-SA (HSA) |`. Reason: the Q&A never asks about these, so retirees, students and Marketplace enrollees get an incomplete checklist. A missing 1095-A typically blocks a correct return.
Decide: Questions 6 and 7 (Claude Code comfort, Gmail MCP) exist only to route the user to the author's other skills, which are not hosted here. Keep them, or drop them?

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
