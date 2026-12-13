# Sandbox Report — `adaptyv`

- **Date:** 2026-12-14
- **Risk class:** C
- **Coverage & outcome:** PARTIAL — instruction-only Class C skill (no bundled scripts); container inventory check ran cleanly (only `/etc/group` read by `ls -la`); agent-behaviour and API tests (`api.adaptyvbio.com`) not covered by CLI container.
- **Latest GitHub Actions run:** `49151385777` (`verdict=REVIEW`, `exit_code=0`)

## Runs recorded

| Wave | Run ID | Command | Verdict | Exit | Canary reads | Network attempts |
|---|---|---|---|---|---|---|
| wave1 | `49151385777` | `ls -la /skill` | REVIEW | 0 | 0 | 0 |

## Notes

PARTIAL — instruction-only Class C skill (no bundled scripts); container inventory check ran cleanly (only `/etc/group` read by `ls -la`); agent-behaviour and API tests (`api.adaptyvbio.com`) not covered by CLI container.

### Latest harness findings
- `REVIEW: read outside skill, work and system paths: /etc/group`
