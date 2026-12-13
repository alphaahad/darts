# Sandbox Report — `generate-image`

- **Date:** 2026-12-14
- **Risk class:** C
- **Coverage & outcome:** PASS — Script executed or compiled cleanly with exit_code=0, 0 canary reads, and 0 network attempts.
- **GitHub Actions run:** `49165468557` (`verdict=CLEAN`, `exit_code=0`)

## Run details

- **Command:** `python -B /skill/scripts/generate_image.py --help || python -B -m py_compile /skill/scripts/generate_image.py`
- **Canary reads:** 0
- **Network attempts:** 0
