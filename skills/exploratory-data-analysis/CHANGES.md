# Changes from the original

**Skill:** `exploratory-data-analysis`
**Original:** https://github.com/K-Dense-AI/scientific-agent-skills/tree/06ce43d059369d7e1d7c3dad9f9df57c120f9368/skills/exploratory-data-analysis @ `06ce43d059369d7e1d7c3dad9f9df57c120f9368`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | Removed the "Citing Scientific Agent Skills" section, which told the agent to add the skill authors' paper to the user's manuscript or report and to fetch arXiv (one URL over plain http) | SAFETY.md R24 (unrequested promotion in user output); R12 (undeclared network use) | not yet |
| 2026-12-12 | `LICENSE.md` | Added: copied verbatim from the repository root at the pinned commit (the skill folder had none) | CREDITS.md (licence must travel with the files) | not yet |
| 2026-12-12 | `SKILL.md` | "Output interpretation": added that min, max, mean, quantiles and per-group counts are real data values to review before sharing | The docs say raw values are not emitted, but min/max show actual cell values | not yet |
| 2026-12-12 | `SKILL.md` | Step 5: `--analysis-date 2026-09-30` became `--analysis-date YYYY-MM-DD` | An agent would copy the fixed date | not yet |
| 2026-12-12 | `SKILL.md`, `references/microscopy_imaging_formats.md`, `scripts/image_inspector.py`, `scripts/_capabilities.py` | `pillow==12.3.0` raised to `pillow==13.0.0` (and prose version notes in `microscopy_imaging_formats.md` aligned on 2026-12-13) | OSV check found known critical vulnerabilities in the older pin (SAFETY.md R17); 13.0.0 had none. Not yet run against 13.0.0 | Not yet |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```
