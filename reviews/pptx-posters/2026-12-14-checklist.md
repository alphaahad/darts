# Review record: pptx-posters

Standard: SAFETY.md v1.2. Risk class: B. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass review and fixes completed on 2026-12-14).

## First-pass review & fixes applied
Verdict: NEEDS-FIXES -> READY FOR SIGN-OFF
Reason: Thorough local PPTX poster generator with pinned dependencies and ZIP/XML security checks; only needs R24 removal.
Fixes applied:
- Remove unasked R24 'Citing Scientific Agent Skills' block from SKILL.md (lines 281-296).

## Automated scan
`python -I scripts/scan_skill.py skills/pptx-posters --json`: `hard_failures = 0`, `content_sha256 = 67abab7e1ddb67ee430407c19025d521d674a7e873a9eb1ab617d5d4e594268f`.

## Limits of this review
- Class B: GitHub Actions sandbox run (`scripts/sandbox_run.py`) is pending before sign-off.
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the prepared skill folder after fixes.
