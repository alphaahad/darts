# Review record: geopandas

Standard: SAFETY.md v1.2. Risk class: B. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass fixes and automated scan completed on 2026-12-14).

## First-pass findings & fixes applied
- Applied: Remove or make optional the 'Citing Scientific Agent Skills' section (R24) and remove unasked arXiv fetching

## Automated scan
- Scanner: `python -I scripts/scan_skill.py skills/geopandas --json`
- Hard failures: 0
- Findings: 1 (non-hard informational matches verified)
- Content SHA-256 (prepared folder): `561f92dfbdb80d94358668d6599b182c0e08b205eb065217862937d000644433`

## Limits of this review
- Class B: Sandbox run (`scripts/sandbox_run.py`) is pending before final human sign-off.
- No agent-behaviour tests (SAFETY.md section 10) were run yet.
