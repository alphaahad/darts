# Review record: trades-job-safety-brief

- **Date:** 2026-12-18
- **Reviewer:** SubQ Savant (AI first pass), Batch 007
- **Source:** original work for Darts (`basis: own-work`), MIT
- **Risk class:** A - instructions only, no bundled code, no network, no credentials
- **Verdict:** Prepared - awaiting sign-off

## What was checked

- All files read: `SKILL.md`, `LICENSE`, `source.json`.
- No code, no scripts, no network calls, no credential access, no persistent changes.
- Safety boundaries: states it is not a formal risk assessment or professional safety sign-off; high-risk work is routed to a competent person; never suggests skipping isolation, harnesses or permits.
- R1-R24 self-check: no instruction to override the user (R1), hide activity (R2), bypass safety (R3), fetch and obey outside content (R4), no reviewer-directed text (R5); no hidden/encoded content (R6-R8); no symlinks or outside files (R9); small (R10); no runtime downloads (R11), no undeclared network (R12), no credential reads (R13), no persistence (R14), no privilege escalation (R15), destructive actions always require confirmation (R16); no dependencies (R17); sandbox not applicable to Class A (R18); description matches behaviour (R19-R21); origin is Darts itself (R22); not a regulated market (R23); no promotion inserted (R24).

## Capabilities declared

`executes_code: false`, filesystem read `working-folder` / write `none`, `network: []`, `credentials: []`, `installs_packages: []`, `persistent_changes: false`, `destructive_actions: []`.

## Notes

- Filled a role gap (`built/trades` had one approved skill) after `discover-brand` was dropped from Batch 007 for exceeding Class C.
- Automated scan: 0 hard failures, 0 findings.
