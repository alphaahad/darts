# Sandbox Report — `nmrglue`

- **Date:** 2026-12-14
- **Risk class:** B
- **Coverage & outcome:** PARTIAL — Script requires third-party Python package not installed in sandbox (ModuleNotFoundError: No module named 'nmrglue'); syntax/import check ran with 0 canary reads and 0 network attempts.
- **GitHub Actions run:** `49165638064` (`verdict=CLEAN`, `exit_code=1`)

## Run details

- **Command:** `python -B /skill/scripts/process_1d.py --help || python -B -m py_compile /skill/scripts/process_1d.py`
- **Canary reads:** 0
- **Network attempts:** 0
