# Review record: copywriting

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE AS IS
Checked:
- All files are identical to upstream @64d38bd (`modified: false` is correct).
- I read all three references and the evals.
- The Profound adaptation is credited in the text, and the Profound repo exists under MIT.
- The skill is strong on not inventing claims.

Blockers: none
Proposed changes:
1. source.json `description`: replace the cut-off text with the full frontmatter description (478 characters).
2. (Optional) source.json `authors[1].name` reads "Profound (skills-marketing-library, MIT; adapted in part, credited in the skill text)". Shorten it to "Profound (skills-marketing-library)" so the credit line renders cleanly. The note belongs in CHANGES.md, which already has it.

Note (no change): the "+81% conversions…" figures cite the author's own book *Founding Marketing*. They are attributed, not inserted into user output, so this is not an R24 problem.
Decide: none

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
