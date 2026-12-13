# Sandbox Report — `open-notebook`

- **Date:** 2026-12-14
- **Risk class:** C
- **Coverage & outcome:** PARTIAL — Script requires third-party Python package not installed in sandbox (ModuleNotFoundError: No module named 'requests'); syntax/import check ran with 0 canary reads and 0 network attempts.
- **GitHub Actions run:** `49165663838` (`verdict=CLEAN`, `exit_code=1`)

## Run details

- **Command:** `python -B /skill/scripts/chat_interaction.py --help || python -B -m py_compile /skill/scripts/chat_interaction.py`
- **Canary reads:** 0
- **Network attempts:** 0
