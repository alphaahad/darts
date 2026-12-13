# Sandbox Report — `opentrons-integration`

- **Date:** 2026-12-14
- **Risk class:** B
- **Coverage & outcome:** PARTIAL — Script requires third-party Python package not installed in sandbox (ModuleNotFoundError: No module named 'opentrons'); syntax/import check ran with 0 canary reads and 0 network attempts.
- **GitHub Actions run:** `49165674044` (`verdict=CLEAN`, `exit_code=1`)

## Run details

- **Command:** `python -B /skill/scripts/absorbance_reader_template.py --help || python -B -m py_compile /skill/scripts/absorbance_reader_template.py`
- **Canary reads:** 0
- **Network attempts:** 0
