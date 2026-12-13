# Review record: polars

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass review and fixes completed on 2026-12-14).

## First-pass review & fixes applied
Verdict: NEEDS-FIXES -> READY FOR SIGN-OFF
Reason: Instructions-only Polars 1.44.2 DataFrame guide with pinned packages; only needs R24 removal and SPDX license cleanup.
Fixes applied:
- Remove unasked R24 'Citing Scientific Agent Skills' block from SKILL.md (lines 422-437).
- Use SPDX identifier 'MIT' in SKILL.md frontmatter license field.

## Automated scan
`python -I scripts/scan_skill.py skills/polars --json`: `hard_failures = 0`, `content_sha256 = 7b6f2703c87ac482d901c4f0f930d6dfcc70688b6bdffd11807ecfe7d6ec56e4`.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the prepared skill folder after fixes.
