# Sandbox Report — `gtars`

- **Date:** 2026-12-14
- **Risk class:** B
- **Coverage & outcome:** PASS — Script CLI --help or bash -n syntax check exited 0 cleanly with 0 canary reads and 0 undeclared network attempts.
- **GitHub Actions run:** `49165514038` (`verdict=CLEAN`, `exit_code=0`)

## Run details

- **Command:** `python -B /skill/scripts/artifact_inspector.py --help || python -B -m py_compile /skill/scripts/artifact_inspector.py`
- **Canary reads:** 0
- **Network attempts:** 0
