# Sandbox Report — `govtech-research-plans`

- **Date:** 2026-12-14
- **Risk class:** B
- **Coverage & outcome:** PARTIAL — Node.js (`node`) and `docx@9.0.2` are not installed in the sandbox image; container inventory check ran cleanly (only `/etc/group` read by `ls -la`).
- **Latest GitHub Actions run:** `49151361365` (`verdict=REVIEW`, `exit_code=0`)

## Runs recorded

| Wave | Run ID | Command | Verdict | Exit | Canary reads | Network attempts |
|---|---|---|---|---|---|---|
| wave1 | `49151361365` | `ls -la /skill/scripts && wc -l /skill/scripts/docx_helpers.js` | REVIEW | 0 | 0 | 0 |

## Notes

PARTIAL — Node.js (`node`) and `docx@9.0.2` are not installed in the sandbox image; container inventory check ran cleanly (only `/etc/group` read by `ls -la`).

### Latest harness findings
- `REVIEW: read outside skill, work and system paths: /etc/group`
