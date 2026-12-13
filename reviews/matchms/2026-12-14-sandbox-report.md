# Sandbox Report — `matchms`

- **Date:** 2026-12-14
- **Risk class:** C
- **Coverage & outcome:** PARTIAL — Sandbox command exited with code 1; 0 canary reads and 0 network attempts.
- **GitHub Actions run:** `49165594014` (`verdict=CLEAN`, `exit_code=1`)

## Run details

- **Command:** `python -B /skill/scripts/library_search.py --help || python -B -m py_compile /skill/scripts/library_search.py`
- **Canary reads:** 0
- **Network attempts:** 0
