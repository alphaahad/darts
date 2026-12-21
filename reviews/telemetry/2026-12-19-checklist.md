# Review checklist: `telemetry`

- **Reviewer:** AI-assisted first pass (SubQ Savant subagent, batch 012 cluster 4); human sign-off pending
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/microsoft/power-platform-skills path `plugins/power-apps-mobile-extension/skills/telemetry` @ `e1c512b27131796598777f50a5c66b3407ac1093`
- **Content SHA-256:** `1dc741cf0935c45da2615018b98d5c5563f00e5bd0f8bbd9bd82fba4d95b66de` (from the scanner report)
- **Verdict:** Dropped - not copied into the collection
- **Licence found:** MIT
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 32 | yes |

## Automated scan (SAFETY.md section 9)

Hard failures: 0. Findings: none.

## Reason for dropping

Not self-contained: the workflow requires `../../shared/shared-instructions.md` and `<plugin-root>/scripts/telemetry-config.js`, files outside the skill folder that are not part of the download (SAFETY.md R9), and it controls a telemetry pipeline whose data routing we cannot review. No code is bundled.

Read SKILL.md (32 lines) and LICENSE (MIT, Microsoft). The skill would be incomplete and unverifiable as a standalone copy.

## Decision

**Dropped** - no files were copied to `skills/`.
