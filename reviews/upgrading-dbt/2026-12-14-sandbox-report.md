# Sandbox Report — `upgrading-dbt`

- **Date:** 2026-12-14
- **Risk class:** C
- **Coverage & outcome:** PARTIAL — validate.py requires arguments (no --help exit 0); full dbt migration modes require dbt CLI not installed in sandbox.
- **GitHub Actions run:** `49161213615` (`verdict=CLEAN`, `exit_code=1`)

## Run details

- **Command:** `python /skill/scripts/validate.py --help`
- **Canary reads:** 0
- **Network attempts:** 0
