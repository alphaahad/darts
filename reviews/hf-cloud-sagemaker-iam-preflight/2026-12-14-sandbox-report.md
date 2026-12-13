# Sandbox Report — `hf-cloud-sagemaker-iam-preflight`

- **Date:** 2026-12-14
- **Risk class:** C
- **Coverage & outcome:** PARTIAL — check_role.py exited 2 because aws CLI is not installed in the sandbox; 0 canary reads, 0 network attempts.
- **GitHub Actions run:** `49161114122` (`verdict=CLEAN`, `exit_code=2`)

## Run details

- **Command:** `python /skill/scripts/check_role.py --help`
- **Canary reads:** 0
- **Network attempts:** 0
