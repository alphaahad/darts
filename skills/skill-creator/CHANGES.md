# Changes from the original

**Skill:** `skill-creator`
**Original:** https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator @ `c82f95bc9d46711013adb11f692bcd915f559ce0`
**Original licence:** Apache-2.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-13 | `scripts/run_eval.py` | Hardened `try/finally` cleanup of temporary `.claude/commands/` files (`unlink(missing_ok=True)`) | SAFETY.md R14 | Not yet |
| 2026-12-13 | `eval-viewer/generate_review.py` | Removed `_kill_port` so existing processes on port 3117 are never killed without confirmation; falls back cleanly to a free port | SAFETY.md R16 | Not yet |

Each changed file also starts with a notice like:

```
Modified by Skilling, 2026-12-13: <short description>. Original: https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/skill-creator
```
