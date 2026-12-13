# Sandbox Report — `alphagenome`

- **Date:** 2026-12-14
- **Risk class:** C
- **Coverage & outcome:** PARTIAL — `score_variants.py --help` executed cleanly (`rc=0`), while `--list-scorers` exited `2` because `alphagenome==0.9.0` is not installed in the sandbox; 0 canary reads, 0 network attempts.
- **Latest GitHub Actions run:** `49151689699` (`verdict=CLEAN`, `exit_code=2`)

## Runs recorded

| Wave | Run ID | Command | Verdict | Exit | Canary reads | Network attempts |
|---|---|---|---|---|---|---|
| wave1 | `49151390838` | `python /skill/scripts/score_variants.py --help \|\| python /skill/scripts/atlas_query.py --help` | CLEAN | 0 | 0 | 0 |
| wave2 | `49151689699` | `python /skill/scripts/score_variants.py --list-scorers` | CLEAN | 2 | 0 | 0 |

## Notes

PARTIAL — `score_variants.py --help` executed cleanly (`rc=0`), while `--list-scorers` exited `2` because `alphagenome==0.9.0` is not installed in the sandbox; 0 canary reads, 0 network attempts.
