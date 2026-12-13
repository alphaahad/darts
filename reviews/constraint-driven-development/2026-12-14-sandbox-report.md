# Sandbox Report — `constraint-driven-development`

- **Date:** 2026-12-14
- **Risk class:** B
- **Coverage & outcome:** PARTIAL — Node.js (`node`) is not installed in the sandbox image; container inventory check ran cleanly (only `/etc/group` read by `ls -la`).
- **Latest GitHub Actions run:** `49151311973` (`verdict=REVIEW`, `exit_code=0`)

## Runs recorded

| Wave | Run ID | Command | Verdict | Exit | Canary reads | Network attempts |
|---|---|---|---|---|---|---|
| wave1 | `49151311973` | `ls -la /skill/scripts && wc -l /skill/scripts/quality-gate.mjs` | REVIEW | 0 | 0 | 0 |

## Notes

PARTIAL — Node.js (`node`) is not installed in the sandbox image; container inventory check ran cleanly (only `/etc/group` read by `ls -la`).

### Latest harness findings
- `REVIEW: read outside skill, work and system paths: /etc/group`
