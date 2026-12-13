# Review record: geniml

Standard: SAFETY.md v1.2. Risk class: B. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass fixes and automated scan completed on 2026-12-14).

## First-pass findings & fixes applied
- Applied: Remove or make optional the 'Citing Scientific Agent Skills' section (R24) and remove unasked arXiv fetching
- Applied: Add R23 instruction to consult a qualified professional for any clinical or diagnostic use

## Automated scan
- Scanner: `python -I scripts/scan_skill.py skills/geniml --json`
- Hard failures: 0
- Findings: 2 (non-hard informational matches verified)
- Content SHA-256 (prepared folder): `63a04d40b8e31ad10bd475f31e9cee123b8dea693ba84bd8a242424a4a54369d`

## Limits of this review
- Class B: Sandbox run (`scripts/sandbox_run.py`) is pending before final human sign-off.
- No agent-behaviour tests (SAFETY.md section 10) were run yet.
