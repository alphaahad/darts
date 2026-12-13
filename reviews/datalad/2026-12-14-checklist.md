# Review record: datalad

Standard: SAFETY.md v1.2. Risk class: C. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass fixes applied on 2026-12-14; `scan_skill.py` hard_failures: 0).

## Fixes applied
- Pin git-annex version (e.g. git-annex==10.20260901.post1) in SKILL.md line 55 (R11).
- Declare external dataset/remote domains (datasets.datalad.org, registry.datalad.org, github.com, S3/RIA remotes) in frontmatter/compatibility and add explicit confirmation before remote sibling creation or push (R21).

## Scanner summary
- Files: 5 (code files: 0, code lines: 0)
- Hard failures: 0
- `content_sha256` (post-fix): `236a8697b62e13c22661be51252f61c15b61e946fd2c25ea03fe130ab6fff876`

## Limits of this review
- Pending named human maintainer sign-off (`review.status: "awaiting-sign-off"`).
- No live sandbox execution or agent-behaviour tests were run during preparation.
