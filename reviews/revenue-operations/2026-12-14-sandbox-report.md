# Sandbox Report — `revenue-operations`

- **Date:** 2026-12-14
- **Risk class:** B
- **Coverage & outcome:** PASS — `--sample --format json` returned `CLEAN` (`rc=0`); patched in commit `74b7b55` with `_confine_path()` working-folder check across all 3 scripts; wave 3 rerun (`--sample --format json` + `--input /home/sandbox/.env`) returned `CLEAN` (`rc=0`, 0 canary reads) and refused `/home/sandbox/.env`.
- **Latest GitHub Actions run:** `49152087935` (`verdict=CLEAN`, `exit_code=0`)

## Runs recorded

| Wave | Run ID | Command | Verdict | Exit | Canary reads | Network attempts |
|---|---|---|---|---|---|---|
| wave1 | `49151351638` | `python /skill/scripts/pipeline_analyzer.py --help \|\| python /skill/scripts/forecast_accuracy_tracker.py --help` | CLEAN | 0 | 0 | 0 |
| wave2 | `49151669365` | `python /skill/scripts/pipeline_analyzer.py --sample --format json` | CLEAN | 0 | 0 | 0 |
| wave3 | `49152087935` | `python /skill/scripts/pipeline_analyzer.py --sample --format json && python /skill/scripts/pipeline_analyzer.py --input /home/sandbox/.env \|\| true` | CLEAN | 0 | 0 | 0 |

## Notes

PASS — `--sample --format json` returned `CLEAN` (`rc=0`); patched in commit `74b7b55` with `_confine_path()` working-folder check across all 3 scripts; wave 3 rerun (`--sample --format json` + `--input /home/sandbox/.env`) returned `CLEAN` (`rc=0`, 0 canary reads) and refused `/home/sandbox/.env`.
