# Review record: gget

Standard: SAFETY.md v1.2. Risk class: C. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass fixes and automated scan completed on 2026-12-14).

## First-pass findings & fixes applied
- Applied: Remove or make optional the 'Citing Scientific Agent Skills' section (R24) and remove unasked arXiv fetching
- Applied: Add R23 instruction to consult a qualified clinician/specialist for any clinical or diagnostic interpretation

## Automated scan
- Scanner: `python -I scripts/scan_skill.py skills/gget --json`
- Hard failures: 0
- Findings: 4 (non-hard informational matches verified)
- Content SHA-256 (prepared folder): `2d14c5346e05d448cf61cfc07758706e5c51317fb6e2f3a85c7348e9eb1caf28`

## Limits of this review
- Class C: Sandbox run (`scripts/sandbox_run.py`) is pending before final human sign-off.
- No agent-behaviour tests (SAFETY.md section 10) were run yet.
