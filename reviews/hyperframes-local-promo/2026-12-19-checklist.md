# Review checklist: `hyperframes-local-promo`

- **Skill:** HyperFrames Local Promo (`hyperframes-local-promo`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/onewave-ai/claude-skills @ `57e9c62bc97c0e941c79811f2a460bcb109bfa72` (path `hyperframes-local-promo`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2025 OneWave AI
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1067 B); SKILL.md (4135 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/hyperframes-local-promo/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings)
- **Category (final):** primary `design/motion`, also `['marketing/content', 'services/personal-services']`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim.
- **Safety notes:** Uses the local HyperFrames toolchain to render video; WebSearch/WebFetch are optional agent tools, no outside service is required. No credentials or persistence; writes only in the working folder.
- **Human sign-off:** pending (named maintainer required).
