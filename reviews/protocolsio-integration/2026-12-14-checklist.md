# Review record: protocolsio-integration

Standard: SAFETY.md v1.2. Risk class: C. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass review and fixes completed on 2026-12-14).

## First-pass review & fixes applied
Verdict: NEEDS-FIXES -> READY FOR SIGN-OFF
Reason: Exemplary protocols.io client with dry-run defaults, --execute gate, no .env loading, and non-executing mutation planner; only needs R24 removal.
Fixes applied:
- Remove unasked R24 'Citing Scientific Agent Skills' block from SKILL.md (lines 262-277).

## Automated scan
`python -I scripts/scan_skill.py skills/protocolsio-integration --json`: `hard_failures = 0`, `content_sha256 = 2fe855e39e3f7c837420e3b2089b3b75d0951ec6c769fdada1521820075146e4`.

## Limits of this review
- Class C: GitHub Actions sandbox run (`scripts/sandbox_run.py`) is pending before sign-off.
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the prepared skill folder after fixes.
