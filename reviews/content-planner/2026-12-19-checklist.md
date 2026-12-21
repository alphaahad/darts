# Review checklist: `content-planner`

- **Skill:** Content Planner (`content-planner`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/jeremybrasher/grokbot-skills @ `b66dd9a8f252338a432f767c69aab9c3cc987715` (path `collections/notfair/skills/content-planner`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Toprank Contributors
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1077 B), SKILL.md (913 B) - plus `LICENSE` fetched from collections/notfair/LICENSE (covers the notfair collection the skill lives in; no licence file in the skill folder itself) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/content-planner/2026-12-19-scan.json` - 0 hard failures. no findings. Domains in text: none.
- **Category (final):** primary `marketing/seo`, also `marketing/content`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none (`modified: false`, copied verbatim)
- **Safety notes:** A short wrapper that points at the sibling notfair workflow `../../seo/content-planner/SKILL.md` (not bundled, like other collection skills hosted here). It runs no network or file action itself; the referenced workflow uses Search Console and writes `content-calendar.json`.
- **Network and URLs:** none in the hosted file.
- **Human sign-off:** pending (named maintainer required).
