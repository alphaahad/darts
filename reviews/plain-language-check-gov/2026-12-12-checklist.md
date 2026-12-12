# Review record: plain-language-check-gov

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: SKILL.md read. Upstream diff at 4063001 matches CHANGES.md (6 edits, all declared). The hash matches upstream. Word counts checked: the original has 49 words, correct.
Blockers: none
Proposed changes:
1. `SKILL.md`, worked-example findings: in the rows `"documentation" – swap list` and `"commencement" – swap list`, change "swap list" to "wordy". Reason: neither word is in the swap table, so the example contradicts the list it teaches.
2. `SKILL.md`, section 2: change "Aim for grade 5 reading age (a 9-year-old can follow)" to "Aim for grade 5 (about age 10 to 11; GOV.UK aims for a reading age of 9)". Reason: a Flesch–Kincaid grade of 5 is not a reading age of 9.
3. `SKILL.md`, "What not to do": add "- For privacy notices, terms or other legal text, have the legal owner check that the rewrite keeps the legal meaning." Reason: the skill targets privacy notices and terms, where plain rewrites can change obligations.
4. `CHANGES.md`: add the line "Added file: `LICENSE`, copied verbatim from the repository root at the pinned commit". Reason: the upstream folder had no LICENSE, and the addition is not recorded.
Decide: none. (The frontmatter `name` stays `plain-language-check` while the id is `-gov`. That is fine and not a finding.)

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
