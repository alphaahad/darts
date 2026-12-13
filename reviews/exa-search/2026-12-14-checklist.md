# Review record: exa-search

Standard: SAFETY.md v1.2. Risk class: C. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass fixes applied on 2026-12-14; `scan_skill.py` hard_failures: 0).

## Fixes applied
- Pin package versions in SKILL.md and scripts/exa_*.py instead of 'exa-py>=2.23.0,<3' and unpinned 'python-dotenv[cli]' (R11)
- Remove '.env' file loading instructions in SKILL.md and use EXA_API_KEY from environment only (R13)
- Remove or make optional the hardcoded 'x-exa-integration: k-dense-ai--scientific-agent-skills' tracking header and instruction forbidding removal (R24)

## Scanner summary
- Files: 6 (code files: 2, code lines: 310)
- Hard failures: 0
- `content_sha256` (post-fix): `73c8a707c5f9da8665874e8314836af1f40a8b089f5fe7bd23ab4c8ef3ae7c38`

## Limits of this review
- Pending named human maintainer sign-off (`review.status: "awaiting-sign-off"`).
- No live sandbox execution or agent-behaviour tests were run during preparation.
