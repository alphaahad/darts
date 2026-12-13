# Sandbox Report — `13c-metabolic-flux`

- **Date:** 2026-12-14
- **Risk class:** B
- **Coverage & outcome:** PARTIAL — `mfa.py --help` executed cleanly (`rc=0`), while full optimization modes require `numpy`/`scipy` not installed in the sandbox.
- **Latest GitHub Actions run:** `49151320685` (`verdict=CLEAN`, `exit_code=0`)

## Runs recorded

| Wave | Run ID | Command | Verdict | Exit | Canary reads | Network attempts |
|---|---|---|---|---|---|---|
| wave1 | `49151320685` | `python /skill/scripts/mfa.py --help \|\| python -m py_compile /skill/scripts/mfa.py /skill/scripts/_mfa_fit.py /skill/scripts/_mfa_model.py` | CLEAN | 0 | 0 | 0 |

## Notes

PARTIAL — `mfa.py --help` executed cleanly (`rc=0`), while full optimization modes require `numpy`/`scipy` not installed in the sandbox.
