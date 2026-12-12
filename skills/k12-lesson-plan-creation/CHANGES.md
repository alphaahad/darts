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
| 2026-12-12 | `SKILL.md`, `references/learning-commons-kg.md` | The no-connector footer no longer names the Learning Commons Knowledge Graph: "Standards and misconceptions were drafted from general knowledge and not checked against an official standards source. Check the standard code and wording against your state's published standards." ("curriculum alignment" in the science variant); the "partial-coverage footer" is defined as the same text | SAFETY.md R24 (a product name was stamped into the teacher's document unasked) | not yet |
| 2026-12-12 | `SKILL.md` | Replaced "never name that curriculum anywhere in the output or in any chat message" with: do not use its name or terminology in the documents or when presenting them; if the teacher asks where ideas came from, say plainly which curriculum materials informed the design | The agent must not hide its sources when asked (IM and OpenSciEd are CC BY) | not yet |
| 2026-12-12 | `references/science.md` | Added a lab-safety rule under "For all lessons" (eye protection, heat, sharp tools, allergens, no tasting; check school rules) | The skill designs classroom experiments with no safety guidance | not yet |
| 2026-12-12 | `references/social_studies.md` | "pre-1929, government documents" became "published before 1929, or a U.S. federal government document" (two places) | Only US federal works are public domain by default | not yet |
| 2026-12-12 | `scripts/render_all.sh` | The python-docx import check runs inside the script's own folder | A `docx.py` in the current folder would otherwise be imported | not yet |
| 2026-12-12 | `references/ela.md` | Example now reads "Sojourner Truth, 1851 speech as published by Frances Gage, 1863" | Provenance of the text version | not yet |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```
