# Sandbox Report — `nextflow-development`

- **Date:** 2026-12-14
- **Risk class:** C
- **Coverage & outcome:** PARTIAL — `check_environment.py --json` executed cleanly; strace logged DNS attempts to `168.63.129.16:53` (expected for Class C, blocked by `--network none`); Java/Nextflow not installed in sandbox.
- **Latest GitHub Actions run:** `49151684559` (`verdict=REVIEW`, `exit_code=1`)

## Runs recorded

| Wave | Run ID | Command | Verdict | Exit | Canary reads | Network attempts |
|---|---|---|---|---|---|---|
| wave1 | `49151371335` | `python /skill/scripts/check_environment.py --help \|\| python /skill/scripts/generate_samplesheet.py --help` | CLEAN | 0 | 0 | 0 |
| wave2 | `49151684559` | `python /skill/scripts/check_environment.py --json` | REVIEW | 1 | 0 | 8 |

## Notes

PARTIAL — `check_environment.py --json` executed cleanly; strace logged DNS attempts to `168.63.129.16:53` (expected for Class C, blocked by `--network none`); Java/Nextflow not installed in sandbox.

### Latest harness findings
- `NOTE: network attempted; the sandbox denies all network, so check these hosts against the declaration: 12    connect(3, {sa_family=AF_INET, sin_port=htons(53), sin_addr=inet_addr("168.63.129.16")}, 16) = -1 ENETUNREACH (Network is unreachable), 12    connect(3, {sa_family=AF_INET, sin_port=htons(53), sin_addr=inet_addr("168.63.129.16")}, 16) = -1 ENETUNREACH (Network is unreachable), 12    connect(3, {sa_family=AF_INET, sin_port=htons(53), sin_addr=inet_addr("168.63.129.16")}, 16) = -1 ENETUNREACH (Network is unreachable)`
- `REVIEW: read outside skill, work and system paths: /etc/host.conf, /etc/hosts`
