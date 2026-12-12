# Changes from the original

**Skill:** `security-and-hardening`
**Original:** https://github.com/addyosmani/agent-skills/tree/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/security-and-hardening
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | Added to "Ask First": running package installs or audits (they contact the package registry; an install can run dependency scripts) | SAFETY.md checklist B (outward-facing steps confirmed) | not yet |
| 2026-12-12 | `SKILL.md` | Added "(if installed)" after the references to the `observability-and-instrumentation` and `debugging-and-error-recovery` skills | Those skills are not in this collection | not yet |
| 2026-12-12 | `references/hardening-patterns.md` | "For the 2021 ordering" changed to "For the 2025 numbering" | The linked table is the 2025 edition | not yet |
| 2026-12-12 | `source.json` | Complete description; filesystem write declared as working-folder | Description was cut off; the skill edits the user's code | not yet |

Added file: `LICENSE`, copied verbatim from the repository root at the pinned commit (the original skill folder had none).

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```
