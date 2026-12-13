# Review record: flowkit

Standard: SAFETY.md v1.2. Risk class: B. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass fixes and automated scan completed on 2026-12-14).

## First-pass findings & fixes applied
- Applied: Add R23 instruction telling the agent to state when a qualified clinician/specialist should be consulted for any clinical cytometry gating or diagnosis

## Automated scan
- Scanner: `python -I scripts/scan_skill.py skills/flowkit --json`
- Hard failures: 0
- Findings: 1 (non-hard informational matches verified)
- Content SHA-256 (prepared folder): `4f94bfe3aa103baaff36b8f0be4844d9a0647e427490e5d94fa923ee9f7da908`

## Limits of this review
- Class B: Sandbox run (`scripts/sandbox_run.py`) is pending before final human sign-off.
- No agent-behaviour tests (SAFETY.md section 10) were run yet.
