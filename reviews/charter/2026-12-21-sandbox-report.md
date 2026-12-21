# Sandbox Report - `charter`

- **Date:** 2026-12-21
- **Risk class:** B
- **Coverage & outcome:** PASS - command ran cleanly; behaviour matched the capability declaration; 0 canary reads, 0 undeclared network attempts.
- **GitHub Actions run:** `50871735245` (`verdict=CLEAN`, `exit_code=0`)

## Run details

- **Command:** `bash -n /skill/scripts/selftest/run-selftest.sh`
- **Canary reads:** 0
- **Network attempts:** 0
- **Processes started:** /usr/bin/bash, /usr/bin/sh
- **Working folder files created / changed / deleted:** 0 / 0 / 0
- **Canary marker leaks:** 0

## Findings

- None. Behaviour matches the capability declaration.

Raw harness JSON and strace log are in the workflow run artifact `sandbox-report-charter`.
