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
| 2026-12-12 | `SKILL.md`, `source.json` | Added `scipy==1.18.1` to the install block and `installs_packages` | SAFETY.md R11 (pydoe needs scipy>=1.15.3, so it floated) | not yet |
| 2026-12-12 | `SKILL.md` | Replaced `uv venv --python 3.13 .venv-design` with `python3 -m venv .venv-design` | uv silently downloads a CPython build when 3.13 is missing (undeclared); 3.13 also conflicted with the stated >=3.12 | not yet |
| 2026-12-12 | `SKILL.md` | Related skills (statistical-power, statistical-analysis, statsmodels, pymc) are marked as separate skills that are not included, with a fallback if unavailable | They are not in the collection | not yet |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```
