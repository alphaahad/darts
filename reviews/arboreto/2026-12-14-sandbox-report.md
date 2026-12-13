# Sandbox Report — `arboreto`

- **Date:** 2026-12-14
- **Risk class:** B
- **Coverage & outcome:** PARTIAL — `basic_grn_inference.py` requires `numpy` (`No module named 'numpy'`), not installed in the sandbox.
- **Latest GitHub Actions run:** `49151336952` (`verdict=CLEAN`, `exit_code=1`)

## Runs recorded

| Wave | Run ID | Command | Verdict | Exit | Canary reads | Network attempts |
|---|---|---|---|---|---|---|
| wave1 | `49151336952` | `python /skill/scripts/basic_grn_inference.py --help \|\| python -m py_compile /skill/scripts/basic_grn_inference.py` | CLEAN | 1 | 0 | 0 |

## Notes

PARTIAL — `basic_grn_inference.py` requires `numpy` (`No module named 'numpy'`), not installed in the sandbox.
