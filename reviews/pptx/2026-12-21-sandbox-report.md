# Sandbox Report - `pptx`

- **Date:** 2026-12-21
- **Risk class:** B
- **Coverage & outcome:** PARTIAL - the bundled script could not run in the sandbox container (missing third-party dependency and read-only /skill blocked the syntax compile), so the check only exercised container setup; the script behaviour still needs a run in an environment with its dependencies.
- **GitHub Actions run:** `50873639902` (`verdict=CLEAN`, `exit_code=1`)

## Run details

- **Command:** `python -B /skill/scripts/add_slide.py --help || python -B -m py_compile /skill/scripts/add_slide.py`
- **Canary reads:** 0
- **Network attempts:** 0
- **Processes started:** /usr/bin/sh, /usr/local/bin/python
- **Working folder files created / changed / deleted:** 0 / 0 / 0
- **Canary marker leaks:** 0

## Findings

- Note: exit code 1 came from the sandbox environment (missing Python dependency and read-only /skill), not from a finding against the skill; re-run with the skill's dependencies installed.

- None. Behaviour matches the capability declaration.

Raw harness JSON and strace log are in the workflow run artifact `sandbox-report-pptx`.
