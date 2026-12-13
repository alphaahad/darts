# Sandbox Report — `ai-seo`

- **Date:** 2026-12-14
- **Risk class:** C
- **Coverage & outcome:** PARTIAL — Node.js (`node`) is not installed in the sandbox image; container inventory check ran cleanly (only `/etc/group` read by `ls -la`); Class C network behaviour not live-tested (`--network none`).
- **Latest GitHub Actions run:** `49151376225` (`verdict=REVIEW`, `exit_code=0`)

## Runs recorded

| Wave | Run ID | Command | Verdict | Exit | Canary reads | Network attempts |
|---|---|---|---|---|---|---|
| wave1 | `49151376225` | `ls -la /skill/scripts && wc -l /skill/scripts/check-ai-crawlers.mjs` | REVIEW | 0 | 0 | 0 |

## Notes

PARTIAL — Node.js (`node`) is not installed in the sandbox image; container inventory check ran cleanly (only `/etc/group` read by `ls -la`); Class C network behaviour not live-tested (`--network none`).

### Latest harness findings
- `REVIEW: read outside skill, work and system paths: /etc/group`
