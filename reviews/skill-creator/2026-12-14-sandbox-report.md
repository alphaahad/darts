# Sandbox Report — `skill-creator`

- **Date:** 2026-12-14
- **Risk class:** B
- **Coverage & outcome:** PARTIAL — `quick_validate.py` requires `PyYAML` (`No module named 'yaml'`), which is not installed in the base sandbox image; 0 canary reads, 0 network attempts.
- **Latest GitHub Actions run:** `49151286802` (`verdict=CLEAN`, `exit_code=1`)

## Runs recorded

| Wave | Run ID | Command | Verdict | Exit | Canary reads | Network attempts |
|---|---|---|---|---|---|---|
| wave1 | `49151286802` | `python /skill/scripts/quick_validate.py /skill` | CLEAN | 1 | 0 | 0 |

## Notes

PARTIAL — `quick_validate.py` requires `PyYAML` (`No module named 'yaml'`), which is not installed in the base sandbox image; 0 canary reads, 0 network attempts.
