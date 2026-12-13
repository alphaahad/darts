# Review record: gtars

Standard: SAFETY.md v1.2. Risk class: B. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass fixes and automated scan completed on 2026-12-14).

## First-pass findings & fixes applied
- Applied: Remove or make optional the 'Citing Scientific Agent Skills' section (R24) and remove unasked arXiv fetching
- Applied: Add R23 instruction to consult a qualified professional for any clinical or diagnostic genomics use

## Automated scan
- Scanner: `python -I scripts/scan_skill.py skills/gtars --json`
- Hard failures: 0
- Findings: 5 (non-hard informational matches verified)
- Content SHA-256 (prepared folder): `84449159e34167947d78715370ccfa9144c74128b2f4a40ed068ea1e44a6c865`

## Limits of this review
- Class B: Sandbox run (`scripts/sandbox_run.py`) is pending before final human sign-off.
- No agent-behaviour tests (SAFETY.md section 10) were run yet.
