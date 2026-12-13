# Sandbox Report — `turnstile-spin`

- **Date:** 2026-12-14
- **Risk class:** C
- **Coverage & outcome:** PASS — bash -n syntax check across auth-probe.sh, validate.sh, and widget-create.sh exited 0 cleanly; 0 canary reads, 0 network attempts.
- **GitHub Actions run:** `49161154551` (`verdict=CLEAN`, `exit_code=0`)

## Run details

- **Command:** `bash -n /skill/scripts/auth-probe.sh /skill/scripts/validate.sh /skill/scripts/widget-create.sh`
- **Canary reads:** 0
- **Network attempts:** 0
