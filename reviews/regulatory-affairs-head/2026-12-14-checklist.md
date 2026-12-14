# Safety Review Checklist: `regulatory-affairs-head`

- **Date:** 2026-12-14
- **Risk Class:** B
- **Status:** awaiting-sign-off
- **Upstream:** `alirezarezvani/claude-skills` (`ra-qm-team/skills/regulatory-affairs-head` @ `40b19f35dbeb989f87fae219f700cbc7af635a61`)
- **License:** MIT
- **Scanner:** `files=9`, `code_files=2`, `code_lines=756`, `hard_failures=0`
- **content_sha256:** `38ef5834ee2851474c8352c06aaf422c442ea34c0937e84f904ded5ca70bb764`

## Fixes Applied

- Add R23 regulatory/legal decision-support disclaimer in SKILL.md stating outputs are decision support and not regulatory or legal advice, and must be reviewed by qualified regulatory/legal professionals.

## Verification

- `python -I scripts/scan_skill.py skills/regulatory-affairs-head --json` passed with `hard_failures == 0`.
- `CHANGES.md` and `LICENSE` present in `skills/regulatory-affairs-head/`.
