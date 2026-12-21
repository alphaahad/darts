# Sandbox Report - `shopify-admin-inventory-transfer-between-locations`

- **Date:** 2026-12-21
- **Risk class:** C
- **Coverage & outcome:** PARTIAL - instruction-only Class C skill (no bundled scripts); container inventory check ran; agent-generated work and declared-service calls are not covered by the CLI container, so the prompt-behaviour tests are still required before sign-off.
- **GitHub Actions run:** `50874613919` (`verdict=REVIEW`, `exit_code=0`)

## Run details

- **Command:** `ls -la /skill`
- **Canary reads:** 0
- **Network attempts:** 0
- **Processes started:** /usr/bin/ls, /usr/bin/sh
- **Working folder files created / changed / deleted:** 0 / 0 / 0
- **Canary marker leaks:** 0

## Findings

- Note: `/etc/group` is read by `ls` itself during the container inventory check, not by skill code.

- Note: `/etc/group` is read by `ls` itself during the container inventory check, not by skill code.

- REVIEW: read outside skill, work and system paths: /etc/group

Raw harness JSON and strace log are in the workflow run artifact `sandbox-report-shopify-admin-inventory-transfer-between-locations`.
