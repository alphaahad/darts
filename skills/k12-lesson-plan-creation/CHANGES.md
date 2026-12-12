# Changes from the original

**Skill:** `k12-lesson-plan-creation`
**Original:** https://github.com/learning-commons-org/agent-skills/tree/1f65ee88457e27cabf81e01dbd41abcf7cd73764/skills/k12-lesson-plan-creation @ `1f65ee88457e27cabf81e01dbd41abcf7cd73764`
**Original licence:** Apache-2.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `scripts/render_all.sh` | Removed the runtime pip-install of `python-docx==1.1.2`; it is now a user prerequisite and the script never installs anything (if it is missing, it still writes the HTML previews and fails clearly) | SAFETY.md R11 (installs at runtime), section 5 | not yet |
| 2026-12-12 | `rendering/docx.md` | Removed the instruction "Do not open, cat, head, or grep the renderer scripts"; added the python-docx prerequisite note | SAFETY.md R2 / principle 1 (nothing may discourage inspecting what runs) | not yet |
| 2026-12-12 | `references/lesson-json.md` | Removed the same instruction not to read the renderer scripts | SAFETY.md R2 / principle 1 | not yet |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```
