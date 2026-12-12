# Review record: occasion-speech-helper

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES (credit only; the content is good and honest: no invented memories, gentle with grief)
Checked: SKILL.md, LICENSE and source.json read. The hash matches the local files.
Blockers: none
Proposed changes:
1. `source.json` → `authors`: name a human author and add the CREDITS.md section 9 line "Written with AI assistance, reviewed by [name]". Reason: section 9 requires own skills to name their human author(s). "Skilling contributors" is not a name.
Decide: who is the named author? They must not be its only reviewer (SAFETY.md section 2.7).

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
