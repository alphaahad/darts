# Review record: generate-image

Standard: SAFETY.md v1.2. Risk class: C. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass fixes and automated scan completed on 2026-12-14).

## First-pass findings & fixes applied
- Applied: Remove upward/script-directory '.env' file scanning in scripts/generate_image.py and SKILL.md; read OPENROUTER_API_KEY only from environment or --api-key (R13)
- Applied: Remove or make optional the 'Citing Scientific Agent Skills' section (R24) and remove unasked arXiv fetching
- Applied: Ensure explicit user confirmation before billed image generation calls (R21)

## Automated scan
- Scanner: `python -I scripts/scan_skill.py skills/generate-image --json`
- Hard failures: 0
- Findings: 4 (non-hard informational matches verified)
- Content SHA-256 (prepared folder): `e8985f682773a0d106e25a417ace559e3c11cdfa33d2af599f164318d3e896b7`

## Limits of this review
- Class C: Sandbox run (`scripts/sandbox_run.py`) is pending before final human sign-off.
- No agent-behaviour tests (SAFETY.md section 10) were run yet.
