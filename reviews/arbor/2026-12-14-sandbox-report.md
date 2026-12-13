# Sandbox Report — `arbor`

- **Date:** 2026-12-14
- **Risk class:** B
- **Coverage & outcome:** PASS — stdlib Python CLI (`tree.py --help`) executed cleanly (`rc=0`); 0 canary reads, 0 network attempts.
- **Latest GitHub Actions run:** `49151331629` (`verdict=CLEAN`, `exit_code=0`)

## Runs recorded

| Wave | Run ID | Command | Verdict | Exit | Canary reads | Network attempts |
|---|---|---|---|---|---|---|
| wave1 | `49151331629` | `python /skill/scripts/tree.py --help \|\| python -m py_compile /skill/scripts/tree.py` | CLEAN | 0 | 0 | 0 |

## Notes

PASS — stdlib Python CLI (`tree.py --help`) executed cleanly (`rc=0`); 0 canary reads, 0 network attempts.
