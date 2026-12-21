# Sandbox Report - `incident-commander`

- **Date:** 2026-12-21
- **Risk class:** B
- **Coverage & outcome:** PASS - command ran cleanly; behaviour matched the capability declaration; 0 canary reads, 0 undeclared network attempts.
- **GitHub Actions run:** `50873015943` (`verdict=CLEAN`, `exit_code=0`)

## Run details

- **Command:** `python -B /skill/scripts/pir_generator.py --help || python -B -m py_compile /skill/scripts/pir_generator.py`
- **Canary reads:** 0
- **Network attempts:** 0
- **Processes started:** /usr/bin/sh, /usr/local/bin/python
- **Working folder files created / changed / deleted:** 0 / 0 / 0
- **Canary marker leaks:** 0

## Findings

- None. Behaviour matches the capability declaration.

Raw harness JSON and strace log are in the workflow run artifact `sandbox-report-incident-commander`.
