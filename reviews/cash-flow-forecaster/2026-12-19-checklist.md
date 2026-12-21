# Review checklist: `cash-flow-forecaster`

- **Skill:** Cash Flow Forecaster (`cash-flow-forecaster`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/onewave-ai/claude-skills @ `57e9c62bc97c0e941c79811f2a460bcb109bfa72` (path `cash-flow-forecaster`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2025 OneWave AI
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1067 B), SKILL.md (2986 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/cash-flow-forecaster/2026-12-19-scan.json` - 0 hard failures. no findings. Domains in text: none.
- **Category (final):** primary `finance/fpa`, also `business/small-business`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** see `CHANGES.md` (one added section + notice; `modified: true`)
- **Safety notes:** Builds a 13-week cash-flow forecast from the user's exports and writes `cash-flow-13wk.csv`. Finance content: the upstream file gave no professional-advice boundary, so a short `Scope and limits` section was added (R23), with a notice at the top and an entry in `CHANGES.md`.
- **Network and URLs:** none in the text.
- **Human sign-off:** pending (named maintainer required).
