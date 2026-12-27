# Second review: `statsmodels`

- Reviewer: independent AI second review (`research` subagent, Chunk 9, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **SEE BELOW**

### `statsmodels`
- `risk_class_declared`: `B` | `risk_class_recommended`: `B`
- `verdict`: `APPROVE WITH NOTES`
- `files_read`: `source.json` (80L), `SKILL.md` (241L), `LICENSE.md` (21L), `CHANGES.md` (12L), `references/discrete_choice.md` (660L), `references/glm.md` (617L), `references/linear_models.md` (451L), `references/modeling_capabilities.md` (168L), `references/model_selection.md` (107L), `references/quick_start_guide.md` (109L), `references/review.md` (86L), `references/stats_diagnostics.md` (904L), `references/time_series.md` (743L)
- `blockers`: `none`
- `notes`: `SKILL.md:6` frontmatter says `license: BSD-3-Clause license` (upstream statsmodels library licence, whereas `LICENSE.md` and `source.json` record MIT for the skill files — worth noting in `CHANGES.md` as done in `torchdrug`). `SKILL.md:208,211,214` use `rg` for local read-only doc search.
- `summary`: Very clean local statistical modeling reference with pinned deps matching `source.json`, no network use, and the upstream citation/arXiv section already removed and logged.
