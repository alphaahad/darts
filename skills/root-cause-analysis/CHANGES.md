# Changes from the original

**Skill:** `root-cause-analysis`
**Original:** https://github.com/aj-geddes/useful-ai-prompts/tree/3f5182cfd739fc113f4af5244a1cf342ad7f7911/skills/root-cause-analysis @ `3f5182cfd739fc113f4af5244a1cf342ad7f7911`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | Replaced unrelated coding boilerplate under Best Practices ("write clean code", "hard-code configuration values") with root-cause-analysis practices drawn from the skill's own references | SAFETY.md R19 (content must match the description) | not yet |
| 2026-12-12 | `templates/migration-template.sql` | Removed: an unrelated database migration template | SAFETY.md R19 | not yet |
| 2026-12-12 | `scripts/validate-schema.sh` | Removed: a stub script (with a broken parameter expansion) that printed "Schema validation complete." without checking anything | SAFETY.md R19 (false success report) | not yet |
| 2026-12-12 | `LICENSE` | Added: copied verbatim from the repository root at the pinned commit (the skill folder had none) | CREDITS.md (licence must travel with the files) | not yet |
| 2026-12-12 | `SKILL.md`, `references/the-5-whys-technique.md` | Changed the example root cause from "Load testing environment under-provisioned" to "Load testing environment does not use production-like data volume" | Whys 4 and 5 are about missing production-like data, so the conclusion contradicted its own chain | not yet |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```
