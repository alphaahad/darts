# Sandbox Report — `pkpd-modeling`

- **Date:** 2026-12-14
- **Risk class:** B
- **Coverage & outcome:** PARTIAL — Script requires third-party Python package not installed in sandbox (ModuleNotFoundError: No module named 'numpy'); syntax/import check ran with 0 canary reads and 0 network attempts.
- **GitHub Actions run:** `49165732831` (`verdict=CLEAN`, `exit_code=1`)

## Run details

- **Command:** `python -B /skill/scripts/allometry_and_fih.py --help || python -B -m py_compile /skill/scripts/allometry_and_fih.py`
- **Canary reads:** 0
- **Network attempts:** 0
