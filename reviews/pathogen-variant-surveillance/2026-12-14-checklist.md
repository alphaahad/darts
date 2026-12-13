# Review record: pathogen-variant-surveillance

Standard: SAFETY.md v1.2. Risk class: C. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass review and fixes completed on 2026-12-14).

## First-pass review & fixes applied
Verdict: NEEDS-FIXES -> READY FOR SIGN-OFF
Reason: Stdlib LAPIS pathogen surveillance client with strong descriptive-only scope; needs R24 removal and explicit R23 consultation note.
Fixes applied:
- Remove unasked R24 'Citing Scientific Agent Skills' block from SKILL.md (lines 168-183).
- Add explicit R23 instruction telling the agent to state when qualified public-health/clinical professionals should be consulted.

## Automated scan
`python -I scripts/scan_skill.py skills/pathogen-variant-surveillance --json`: `hard_failures = 0`, `content_sha256 = 29df8c1a76012d303102f4e398dad2fafb430a99f1d8b76c4da561893b49a854`.

## Limits of this review
- Class C: GitHub Actions sandbox run (`scripts/sandbox_run.py`) is pending before sign-off.
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the prepared skill folder after fixes.
