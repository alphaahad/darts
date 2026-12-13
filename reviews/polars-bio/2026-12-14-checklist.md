# Review record: polars-bio

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass review and fixes completed on 2026-12-14).

## First-pass review & fixes applied
Verdict: NEEDS-FIXES -> READY FOR SIGN-OFF
Reason: Instructions-only genomic interval/DataFrame guide with pinned dependencies; only needs R24 removal.
Fixes applied:
- Remove unasked R24 'Citing Scientific Agent Skills' block from SKILL.md (lines 211-226).

## Automated scan
`python -I scripts/scan_skill.py skills/polars-bio --json`: `hard_failures = 0`, `content_sha256 = ec53385a703d47e88ab4d94b86e0d77cf87c954131711adbdd0349f44d1f1e04`.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the prepared skill folder after fixes.
