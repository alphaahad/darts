# Review record: database-lookup

Standard: SAFETY.md v1.2. Risk class: C. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass fixes applied on 2026-12-14; `scan_skill.py` hard_failures: 0).

## Fixes applied
- Remove unasked citation insertion in SKILL.md lines 384-399 (## Citing Scientific Agent Skills) or make strictly optional on user request (R24).
- Remove instructions to read .env files in SKILL.md lines 108, 157 and references/uspto.md line 38; use environment variables only (R13).
- Declare supported external API domains in frontmatter/compatibility for Class C.

## Scanner summary
- Files: 84 (code files: 0, code lines: 0)
- Hard failures: 0
- `content_sha256` (post-fix): `7ff60678c7d340f2944a8161506d47e3da8141990b0684a569d864e7963b55db`

## Limits of this review
- Pending named human maintainer sign-off (`review.status: "awaiting-sign-off"`).
- No live sandbox execution or agent-behaviour tests were run during preparation.
