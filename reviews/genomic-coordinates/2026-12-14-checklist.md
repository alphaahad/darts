# Review record: genomic-coordinates

Standard: SAFETY.md v1.2. Risk class: B. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass fixes and automated scan completed on 2026-12-14).

## First-pass findings & fixes applied
- Applied: Remove or make optional the 'Citing Scientific Agent Skills' section (R24) and remove unasked arXiv fetching
- Applied: Add R23 instruction to consult a qualified clinical geneticist/professional before using variant coordinates clinically

## Automated scan
- Scanner: `python -I scripts/scan_skill.py skills/genomic-coordinates --json`
- Hard failures: 0
- Findings: 0 (non-hard informational matches verified)
- Content SHA-256 (prepared folder): `d12ab34d4378222524d790da77befc7108b2f86e85987aa76b0cdadb5a90aa59`

## Limits of this review
- Class B: Sandbox run (`scripts/sandbox_run.py`) is pending before final human sign-off.
- No agent-behaviour tests (SAFETY.md section 10) were run yet.
