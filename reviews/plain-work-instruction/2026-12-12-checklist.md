# Review record: plain-work-instruction

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES (credit only; the content is strong: never invent numbers, gaps marked `[CHECK]`, lock-off as its own step, draft until approved)
Checked: SKILL.md, references/layout.md and source.json read. The hash matches the local files.
Blockers: none
Proposed changes:
1. `source.json` → `authors`: same as occasion-speech-helper (named human, plus the "Written with AI assistance, reviewed by [name]" line).
Decide: the named author (same question as above).

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
