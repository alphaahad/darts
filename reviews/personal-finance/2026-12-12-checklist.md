# Review record: personal-finance

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: SKILL.md, NOTICE and LICENSE read. Upstream diff at f444c55 matches CHANGES.md. LICENSE and NOTICE are verbatim. The hash matches upstream. It meets R23: the user-visible disclaimer and the list of when to see a professional are present.
Blockers: none
Proposed changes:
1. `SKILL.md`, "Rules": change "Tax, social insurance and housing-fund rules follow current local regulations." to "Tax, social-insurance, pension and any housing-fund contribution rules depend on the user's country; state that they must be checked locally." Reason: "housing-fund" is a China-specific scheme presented as universal.
2. `SKILL.md`, step 3: append "If no spreadsheet tool is available, give the same sheets as tables (or CSV) and say so." Reason: as written, the skill fails silently on hosts with no Excel tooling.
Decide: none

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
