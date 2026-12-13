# Sandbox Report — `eas-app-stores`

- **Date:** 2026-12-14
- **Risk class:** C
- **Coverage & outcome:** PARTIAL — Node.js is not installed in sandbox; container inventory ran cleanly (only /etc/group read by ls -la).
- **GitHub Actions run:** `49161139907` (`verdict=REVIEW`, `exit_code=0`)

## Run details

- **Command:** `ls -la /skill/scripts`
- **Canary reads:** 0
- **Network attempts:** 0
