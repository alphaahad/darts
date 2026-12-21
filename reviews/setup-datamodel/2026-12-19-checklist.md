# Review checklist: `setup-datamodel`

- **Reviewer:** AI-assisted first pass (SubQ Savant subagent, batch 012 cluster 4); human sign-off pending
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/microsoft/power-platform-skills path `plugins/mobile-apps/skills/setup-datamodel` @ `e1c512b27131796598777f50a5c66b3407ac1093`
- **Content SHA-256:** `c379e315e3ae0d8a5bd866c237ae2e91df6bc2916a5e56a6654b8b8c9056dd19` (from the scanner report)
- **Verdict:** Dropped - not copied into the collection
- **Licence found:** MIT
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 466 | yes |

## Automated scan (SAFETY.md section 9)

Hard failures: 0. Findings: none.

## Reason for dropping

Requires unhosted plugin files (`${PLUGIN_ROOT}/shared/...`, scripts) outside the skill folder (SAFETY.md R9) and contains telemetry checkpoints for a telemetry pipeline that is not part of the download and cannot be reviewed. It also mutates a live Power Platform environment, which a standalone copy cannot scope or verify.

Read SKILL.md (466 lines) and LICENSE (MIT, Microsoft).

## Decision

**Dropped** - no files were copied to `skills/`.
