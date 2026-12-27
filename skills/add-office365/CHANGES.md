# Changes from the original

**Skill:** `add-office365`
**Original:** https://github.com/microsoft/power-platform-skills @ `e1c512b27131796598777f50a5c66b3407ac1093`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-21 | `SKILL.md` | Replaced dangling links outside this skill folder with plain text: ../../shared/connector-reference.md, ../../shared/shared-instructions.md | SAFETY.md R9 (no references to files outside the skill) | Not yet |
| 2026-12-27 | `SKILL.md`, `source.json` | Required explicit user confirmation before `pa app add data-source` creates a connection; declared `pa` and `npm` in `executes_code`. | Enforce confirmation on remote account connections (`R21`, `SAFETY.md` §5). | Not yet |
