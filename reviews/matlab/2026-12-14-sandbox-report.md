# Sandbox Report — `matlab`

- **Date:** 2026-12-14
- **Risk class:** B
- **Coverage & outcome:** PASS — Script CLI --help or bash -n syntax check exited 0 cleanly with 0 canary reads and 0 undeclared network attempts.
- **GitHub Actions run:** `49165598847` (`verdict=CLEAN`, `exit_code=0`)

## Run details

- **Command:** `python -B /skill/scripts/generate_function_scaffold.py --help || python -B -m py_compile /skill/scripts/generate_function_scaffold.py`
- **Canary reads:** 0
- **Network attempts:** 0
