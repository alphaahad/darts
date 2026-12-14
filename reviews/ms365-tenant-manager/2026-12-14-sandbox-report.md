# Sandbox Report — `ms365-tenant-manager`

- **Date:** 2026-12-14
- **Risk class:** C
- **Coverage & outcome:** PASS — Script CLI --help / bash -n / py_compile exited 0 cleanly with 0 canary reads and 0 network attempts.
- **GitHub Actions run:** `49222447065` (`verdict=CLEAN`, `exit_code=0`)

## Run details

- **Command:** `python -B /skill/scripts/powershell_generator.py --help || python -B -m py_compile /skill/scripts/powershell_generator.py`
- **Canary reads:** 0
- **Network attempts:** 0
