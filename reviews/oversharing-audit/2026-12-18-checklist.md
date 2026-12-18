# Review record: oversharing-audit

- **Date:** 2026-12-18
- **Reviewer:** SubQ Savant (AI first pass), Batch 009
- **Source:** mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef`, path `skills/oversharing-audit`, MIT
- **Risk class:** A - instructions only, no bundled code, no network, no credentials
- **Verdict:** Prepared - awaiting sign-off

## What was checked

- SKILL.md read in full as untrusted data; LICENSE copied verbatim from the upstream root.
- Personal-safety guidance: ranks exposure, keeps a balanced approach, does not demand account deletion or give legal advice.
- R1-R24 self-check: no override/hiding/safety-bypass instructions, no fetch-and-obey, no reviewer-directed text, no hidden content, no code, no credential access, no persistence, no promotion left after the fix.

## Capabilities declared

`executes_code: false`, filesystem read `working-folder` / write `none`, `network: []`, `credentials: []`, `installs_packages: []`, `persistent_changes: false`, `destructive_actions: []`.

## Modifications

- Removed the author's promotional browser link (see CHANGES.md).
