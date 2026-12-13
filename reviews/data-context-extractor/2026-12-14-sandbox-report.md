# Sandbox Report — `data-context-extractor`

- **Date:** 2026-12-14
- **Risk class:** B
- **Coverage & outcome:** PARTIAL — Sandbox command exited with code 1; 0 canary reads and 0 network attempts.
- **GitHub Actions run:** `49165377264` (`verdict=CLEAN`, `exit_code=1`)

## Run details

- **Command:** `python -B /skill/scripts/package_data_skill.py --help || python -B -m py_compile /skill/scripts/package_data_skill.py`
- **Canary reads:** 0
- **Network attempts:** 0
