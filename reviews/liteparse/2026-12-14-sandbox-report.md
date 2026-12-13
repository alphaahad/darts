# Sandbox Report — `liteparse`

- **Date:** 2026-12-14
- **Risk class:** B
- **Coverage & outcome:** PARTIAL — Script requires third-party Python package not installed in sandbox (ModuleNotFoundError: No module named 'liteparse'); syntax/import check ran with 0 canary reads and 0 network attempts.
- **GitHub Actions run:** `49165569555` (`verdict=CLEAN`, `exit_code=1`)

## Run details

- **Command:** `python -B /skill/scripts/batch_parse_dir.py --help || python -B -m py_compile /skill/scripts/batch_parse_dir.py`
- **Canary reads:** 0
- **Network attempts:** 0
