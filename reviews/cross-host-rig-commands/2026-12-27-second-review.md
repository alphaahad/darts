# Second review: `cross-host-rig-commands`

- Reviewer: independent AI second review (`research` subagent, Reclassified Set 1)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist, audit, or sandbox report; did not write or contribute to this skill.

### `cross-host-rig-commands`
- **risk_class_declared**: `C`
- **risk_class_recommended**: `C`
- **verdict**: `APPROVE WITH NOTES`
- **files_read**:
  - `skills/cross-host-rig-commands/SKILL.md` (140 lines)
  - `skills/cross-host-rig-commands/source.json` (72 lines)
  - `skills/cross-host-rig-commands/LICENSE` (190 lines)
- **blockers**: `none`
- **notes**:
  - Properly declares `REMOTE_RIG_TOKEN` in `source.json:52-54` and warns against putting tokens directly in seat `env:` specs (`SKILL.md:63`).
  - Good operational guardrails: instructs not to start/replace remote daemons without authority and to reconcile timed-out writes before retrying (`SKILL.md:109-112`).
  - Minor §5 note: `SKILL.md:37,62` reads the configured OpenRig home (`~/.openrig/hosts.yaml` or `bearer_file`) and `rig host add` / `rig send` / `rig queue update` mutate registry/remote state within requested scope, whereas `source.json` declares `filesystem.read: "working-folder"` and `destructive_actions: []`.
  - Apache-2.0 license copied verbatim (`LICENSE`); `Copyright 2026 Mike Schwarz` matches.
- **summary**: Clear operating guide for OpenRig cross-host SSH/HTTP CLI commands with sound credential-handling and failure-reconciliation rules, and no R1–R24 blockers.

---
