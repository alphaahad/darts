# Review record: deslop

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: all 9 files read. Upstream diff: `references/tropes.md` deleted and 2 links to it removed from SKILL.md. Nothing else differs. LICENSE matches upstream. Checked the stop-slop licence on GitHub (MIT, "Copyright (c) 2025 Hardik Pandya").
Blockers: **`references/examples.md` puts invented numbers and citations into the "After" text, and nothing in the skill tells the agent not to add facts.** The skill targets manuscripts, grant narratives and peer-review responses, so it would teach the agent to fabricate evidence in a user's scientific work:
- Ex. 4 adds "Each additional week of lead time added roughly 15% to the mean WIS". That figure is not in the "Before" text.
- Ex. 9 adds "When Beaulieu-Jones and Greene re-ran 68 papers from the PharmacoGenomics Knowledge Base, only 40% reproduced". This looks misattributed: as far as I know, that paper is about continuous analysis and did not re-run 68 papers.
- Ex. 15 adds "A 15-person sync with no written agenda averages 47 minutes and produces no decisions (Atlassian, 2019)". I could not verify it, and it looks invented.
- Ex. 8 adds facts that are not in the source ("post-COVID influenza dynamics", "each forecaster chose their own training data").

Proposed changes:
1. `SKILL.md`, rule 5 "Be specific": append "Never add facts, numbers, names, dates or citations that are not in the user's text or given by the user. Where a specific is needed and you do not have it, ask, or leave a marked placeholder such as [specific figure] or [citation]." Reason: stops the agent fabricating evidence.
2. `references/examples.md`, examples 4, 8, 9 and 15: replace the invented specifics in the "After" text with placeholders, e.g. Ex. 9 "…catch errors earlier. [Cite a specific reproducibility study and its figure.]", Ex. 15 "…waste time. [Your own figure or source on meeting length.]". Also add a line at the top of the file: "Specifics in these After examples stand in for facts the author already had. Never invent them." Reason: the examples are what the agent copies.
3. `SKILL.md` has been modified (the tropes.md links were removed) but carries no modification notice. Add `Modified by Skilling, 2026-12-12: removed references/tropes.md and links to it (third-party licence unverified). Original: https://github.com/stephenturner/skill-deslop/tree/a906154bef375d9d49ed2ad7da13b2db16f0d3d2`, and the same kind of notice on `examples.md` once change 2 is made. Reason: CREDITS.md section 6.2.
4. `CHANGES.md`: delete "No changes to the author's files." and add table rows for the tropes.md removal and for changes 1–3. Reason: the file currently contradicts itself.
5. Add stop-slop's MIT notice, e.g. `LICENSE-stop-slop` copied from https://github.com/hardikpandya/stop-slop at a pinned commit, and set `notice_file` in source.json. Reason: the README says the phrase lists, structures, examples, rubric and quick checks "draw from" stop-slop. MIT requires its copyright notice to travel with substantial portions.
6. `source.json` `description` is cut off mid-word ("…\"remove"). Replace it with a complete sentence, e.g. "Removes predictable AI writing patterns (filler, formulaic structures, tropes) from prose and scores drafts for directness and authenticity."

Decide:
- tropes.fyi licence. The README says trope patterns are "integrated throughout the other reference files", and SKILL.md rule 3 still lists them. Deleting `tropes.md` therefore does not fully remove tropes.fyi-derived material. Do you accept the remaining material, which is short pattern names and the author's own wording and is arguably not protectable, or do you ask Ossama Hassanein for permission (CREDITS.md section 7)?
- `README.md` (unchanged upstream text) still lists `tropes.md` and has install links. Keep it verbatim, or add a one-line note that tropes.md was removed?

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
