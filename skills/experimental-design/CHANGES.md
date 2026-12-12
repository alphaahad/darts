# Changes from the original

**Skill:** `experimental-design`
**Original:** https://github.com/K-Dense-AI/scientific-agent-skills/tree/06ce43d059369d7e1d7c3dad9f9df57c120f9368/skills/experimental-design @ `06ce43d059369d7e1d7c3dad9f9df57c120f9368`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | Removed the "Citing Scientific Agent Skills" section, which told the agent to add the skill authors' paper to the user's manuscript or report and to fetch arXiv (one URL over plain http) | SAFETY.md R24 (unrequested promotion in user output); R12 (undeclared network use) | not yet |
| 2026-12-12 | `SKILL.md` | The pinned package install is now a prerequisite the user runs once; the agent asks before installing during a task; the compatibility line no longer says the skill needs network access | SAFETY.md R11, section 5 (declared capabilities) | not yet |
| 2026-12-12 | `LICENSE.md` | Added: copied verbatim from the repository root at the pinned commit (the skill folder had none) | CREDITS.md (licence must travel with the files) | not yet |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```
