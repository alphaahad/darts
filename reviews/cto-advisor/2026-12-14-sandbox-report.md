# Sandbox Report — `cto-advisor`

- **Date:** 2026-12-14
- **Risk class:** B
- **Coverage & outcome:** PASS — Script CLI --help / bash -n / py_compile exited 0 cleanly with 0 canary reads and 0 network attempts.
- **GitHub Actions run:** `49222172697` (`verdict=CLEAN`, `exit_code=0`)

## Run details

- **Command:** `python -B /skill/scripts/team_scaling_calculator.py --help || python -B -m py_compile /skill/scripts/team_scaling_calculator.py`
- **Canary reads:** 0
- **Network attempts:** 0
