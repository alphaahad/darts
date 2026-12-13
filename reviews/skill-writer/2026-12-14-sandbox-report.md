# Sandbox Report — `skill-writer`

- **Date:** 2026-12-14
- **Risk class:** B
- **Coverage & outcome:** PARTIAL — quick_validate.py requires PyYAML (not installed in sandbox); 0 canary reads, 0 network attempts.
- **GitHub Actions run:** `49161194013` (`verdict=CLEAN`, `exit_code=1`)

## Run details

- **Command:** `python /skill/scripts/quick_validate.py --help || python -B -m py_compile /skill/scripts/quick_validate.py`
- **Canary reads:** 0
- **Network attempts:** 0
