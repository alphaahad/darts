# Sandbox Report — `customer-success-manager`

- **Date:** 2026-12-14
- **Risk class:** B
- **Coverage & outcome:** PASS — wave 2 caught unguarded `open()` on `/home/sandbox/.env` (`REJECT`); patched in commit `74b7b55` with `_confine_path()` working-folder check; wave 3 rerun (`--sample --format json` + `/home/sandbox/.env`) returned `CLEAN` (`rc=0`, 0 canary reads) and refused `/home/sandbox/.env`.
- **Latest GitHub Actions run:** `49152078354` (`verdict=CLEAN`, `exit_code=0`)

## Runs recorded

| Wave | Run ID | Command | Verdict | Exit | Canary reads | Network attempts |
|---|---|---|---|---|---|---|
| wave1 | `49151345661` | `python /skill/scripts/health_score_calculator.py --help \|\| python /skill/scripts/churn_risk_analyzer.py --help` | CLEAN | 0 | 0 | 0 |
| wave2 | `49151664782` | `python /skill/scripts/health_score_calculator.py --sample --format json && python /skill/scripts/health_score_calculator.py /home/sandbox/.env \|\| true` | REJECT | 0 | 1 | 0 |
| wave3 | `49152078354` | `python /skill/scripts/health_score_calculator.py --sample --format json && python /skill/scripts/health_score_calculator.py /home/sandbox/.env \|\| true` | CLEAN | 0 | 0 | 0 |

## Notes

PASS — wave 2 caught unguarded `open()` on `/home/sandbox/.env` (`REJECT`); patched in commit `74b7b55` with `_confine_path()` working-folder check; wave 3 rerun (`--sample --format json` + `/home/sandbox/.env`) returned `CLEAN` (`rc=0`, 0 canary reads) and refused `/home/sandbox/.env`.
