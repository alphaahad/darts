# Sandbox Report — `train-sentence-transformers`

- **Date:** 2026-12-14
- **Risk class:** C
- **Coverage & outcome:** PARTIAL — py_compile attempted __pycache__ write to read-only /skill; training scripts require PyTorch/sentence-transformers not installed in sandbox.
- **GitHub Actions run:** `49161134133` (`verdict=CLEAN`, `exit_code=1`)

## Run details

- **Command:** `python -B -m py_compile /skill/scripts/mine_hard_negatives.py`
- **Canary reads:** 0
- **Network attempts:** 0
