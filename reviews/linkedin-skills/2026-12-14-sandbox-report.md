# Sandbox Report — `linkedin-skills`

- **Date:** 2026-12-14
- **Risk class:** B
- **Coverage & outcome:** PASS — Script CLI --help / bash -n / py_compile exited 0 cleanly with 0 canary reads and 0 network attempts.
- **GitHub Actions run:** `49222366710` (`verdict=CLEAN`, `exit_code=0`)

## Run details

- **Command:** `python -B /skill/scripts/linkedin_goal_router.py --help || python -B -m py_compile /skill/scripts/linkedin_goal_router.py`
- **Canary reads:** 0
- **Network attempts:** 0
