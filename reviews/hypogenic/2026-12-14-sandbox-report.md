# Sandbox Report — `hypogenic`

- **Date:** 2026-12-14
- **Risk class:** C
- **Coverage & outcome:** PASS — Script CLI --help or bash -n syntax check exited 0 cleanly with 0 canary reads and 0 undeclared network attempts.
- **GitHub Actions run:** `49165524309` (`verdict=CLEAN`, `exit_code=0`)

## Run details

- **Command:** `python -B /skill/scripts/audit_dataset.py --help || python -B -m py_compile /skill/scripts/audit_dataset.py`
- **Canary reads:** 0
- **Network attempts:** 0
