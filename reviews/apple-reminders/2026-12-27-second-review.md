# Second review: `apple-reminders`

- Reviewer: independent AI second review (`research` subagent, Reclassified Set 1)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist, audit, or sandbox report; did not write or contribute to this skill.

### `apple-reminders`
- **risk_class_declared**: `C`
- **risk_class_recommended**: `C`
- **verdict**: `APPROVE`
- **files_read**:
  - `skills/apple-reminders/SKILL.md` (277 lines)
  - `skills/apple-reminders/source.json` (72 lines)
  - `skills/apple-reminders/LICENSE` (21 lines)
  - `skills/apple-reminders/references/capture-recovery.md` (345 lines)
  - `skills/apple-reminders/references/card-composition.md` (106 lines)
  - `skills/apple-reminders/references/cli.md` (681 lines)
  - `skills/apple-reminders/evals/evals.json` (1109 lines)
- **blockers**: `none`
- **notes**:
  - Class C is appropriate because optional address geocoding (`apple-location forward`) and configured Vision Groups may use network connectivity, and reminders sync with iCloud.
  - Strong anti-injection posture (`SKILL.md:119-120`, `references/capture-recovery.md:20`), strict prohibition on installing adapters or using private APIs (`SKILL.md:23`), and explicit confirmation + deletion-record capture before any deletion (`source.json:58-60`).
  - `filesystem.read` accurately declares `["working-folder", "/var/minis/attachments"]`.
  - MIT license and `Copyright (c) 2026 OpenMinis` match `LICENSE`.
- **summary**: Thorough, safety-conscious skill for managing iOS Apple Reminders via the built-in Minis `apple-reminders` CLI, with strong verification, PII/coordinate handling, and untrusted-data boundaries.

---
