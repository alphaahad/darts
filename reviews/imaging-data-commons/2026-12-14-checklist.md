# Review record: imaging-data-commons

Standard: SAFETY.md v1.2. Risk class: C. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass fixes and automated scan completed on 2026-12-14).

## First-pass findings & fixes applied
- Applied: Add R23 instruction telling the agent that IDC datasets are for research only and to consult a qualified clinician/radiologist for any diagnostic or clinical use

## Automated scan
- Scanner: `python -I scripts/scan_skill.py skills/imaging-data-commons --json`
- Hard failures: 0
- Findings: 4 (non-hard informational matches verified)
- Content SHA-256 (prepared folder): `785896af6dbb34d354714d894d61417c05ffe07b2cbd95621ffd693892beef4f`

## Limits of this review
- Class C: Sandbox run (`scripts/sandbox_run.py`) is pending before final human sign-off.
- No agent-behaviour tests (SAFETY.md section 10) were run yet.
