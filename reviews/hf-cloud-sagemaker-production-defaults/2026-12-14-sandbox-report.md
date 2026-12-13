# Sandbox Report — `hf-cloud-sagemaker-production-defaults`

- **Date:** 2026-12-14
- **Risk class:** C
- **Coverage & outcome:** PARTIAL — deploy.py requires boto3 (not installed in sandbox); 0 canary reads, 0 network attempts.
- **GitHub Actions run:** `49161118878` (`verdict=CLEAN`, `exit_code=1`)

## Run details

- **Command:** `python /skill/scripts/deploy.py --help`
- **Canary reads:** 0
- **Network attempts:** 0
