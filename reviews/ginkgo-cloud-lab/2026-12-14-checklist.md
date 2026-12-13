# Review record: ginkgo-cloud-lab

Standard: SAFETY.md v1.2. Risk class: C. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass fixes and automated scan completed on 2026-12-14).

## First-pass findings & fixes applied
- Applied: Remove or make optional the 'Citing Scientific Agent Skills' section (R24) and remove unasked arXiv fetching
- Applied: Strengthen R21 explicit user confirmation before adding protocols to cart or placing orders on cloud.ginkgo.bio
- Applied: Add R23 note for any downstream clinical/therapeutic use

## Automated scan
- Scanner: `python -I scripts/scan_skill.py skills/ginkgo-cloud-lab --json`
- Hard failures: 0
- Findings: 0 (non-hard informational matches verified)
- Content SHA-256 (prepared folder): `23b3c11cd40e1cbaade37db4b2f513880ff28d80d261c76886e82a6728ed3e08`

## Limits of this review
- Class C: Sandbox run (`scripts/sandbox_run.py`) is pending before final human sign-off.
- No agent-behaviour tests (SAFETY.md section 10) were run yet.
