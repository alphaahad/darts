# Changes from the original

**Skill:** `eas-workflows`
**Original:** https://github.com/expo/skills/tree/6ec5639dbb9c75b2e5ee89ff7f0b2c1c0bae9f1f/plugins/expo/skills/eas-workflows @ `6ec5639dbb9c75b2e5ee89ff7f0b2c1c0bae9f1f`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-14 | Skill files | Restrict scripts/fetch.js to an HTTPS allowlist (api.expo.dev, raw.githubusercontent.com) instead of arbitrary URLs | SAFETY.md / CREDITS.md | not yet |
| 2026-12-14 | Skill files | Store cache outside the skill directory (e.g. working/temp dir) rather than import.meta.dirname/.cache | SAFETY.md / CREDITS.md | not yet |
| 2026-12-14 | Skill files | Pin eas-cli or require pre-installed eas CLI instead of npx --yes eas-cli@latest (R11) | SAFETY.md / CREDITS.md | not yet |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-14: <short description>. Original: <url>
```
