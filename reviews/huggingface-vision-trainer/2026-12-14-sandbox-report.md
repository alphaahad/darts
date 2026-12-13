# Sandbox Report — `huggingface-vision-trainer`

- **Date:** 2026-12-14
- **Risk class:** C
- **Coverage & outcome:** PASS — estimate_cost.py --help exited 0 cleanly; 0 canary reads, 0 network attempts.
- **GitHub Actions run:** `49161128888` (`verdict=CLEAN`, `exit_code=0`)

## Run details

- **Command:** `python /skill/scripts/estimate_cost.py --help || python -B -m py_compile /skill/scripts/estimate_cost.py`
- **Canary reads:** 0
- **Network attempts:** 0
