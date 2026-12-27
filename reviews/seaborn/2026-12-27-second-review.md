# Second review: `seaborn`

- Reviewer: independent AI second review (`research` subagent, Chunk 8, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **APPROVE WITH NOTES**

### `seaborn`
- **risk_class_declared / risk_class_recommended:** `B` / `B` (note `load_dataset` caveat)
- **verdict:** `APPROVE WITH NOTES`
- **files_read:** `CHANGES.md` (12 lines), `LICENSE.md` (21 lines), `SKILL.md` (266 lines), `source.json` (76 lines), `references/examples.md` (866 lines), `references/function_reference.md` (783 lines), `references/grids_and_levels.md` (87 lines), `references/objects_interface.md` (221 lines), `references/palettes_and_theming.md` (112 lines), `references/patterns_and_troubleshooting.md` (156 lines), `references/plotting_functions.md` (180 lines)
- **blockers:** none
- **notes:** `SKILL.md:64` calls `sns.load_dataset('tips')`, which downloads public CSV data from GitHub `mwaskom/seaborn-data` when uncached (contradicting strict offline Class B if run directly, though `SKILL.md:44` explicitly warns about this and advises local files for private/offline work; consider replacing Quick Start with synthetic data). `SKILL.md:4` frontmatter states `license: BSD-3-Clause license` (upstream Seaborn library license) while `LICENSE.md` and `source.json:38` are `MIT` (K-Dense Inc.'s skill license). `SKILL.md:28,31` properly pin `seaborn==0.13.2`. `SKILL.md:5` lists `allowed-tools: Read Write Edit Bash`. `CHANGES.md` cleanly records removal of unasked citation insertion (`R24`/`R12`). `source.json` omits `review.reviewers`.
- **summary:** Clean, well-reviewed statistical plotting reference with pinned `seaborn==0.13.2` and `R24` cleanup; only minor documentation notes (`load_dataset` Quick Start caveat and frontmatter license label).
