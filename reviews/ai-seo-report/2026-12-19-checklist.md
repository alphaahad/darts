# Review checklist: `ai-seo-report`

- **Skill:** AI SEO Report (`ai-seo-report`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/illyism/seo-skills @ `2a9cbc690e88c286841500484602b854fc593de1` (path `seo/ai-seo-report`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE.md` in the skill folder, copied verbatim); copyright: `Copyright (c) 2026 Ilias Ism`
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE.md (1066 B) SKILL.md (6244 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/ai-seo-report/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings); domains in text: aiseotracker.com.
- **Category (final):** primary `marketing/seo`, also: none.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "none", "write": "none"}, "network": ["aiseotracker.com"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** see `CHANGES.md` (upstream file changed; notice added at the top of the changed file).
- **Safety notes:** Class C: drives the AI SEO Tracker MCP tools over OAuth (aiseotracker.com) and reads no credential from disk. Modified: removed the instructions to fetch remote copies of the skill and follow them (R4). The scan hash is of the upstream files before the fix.
- **Sandbox:** pending (sign-off prep). Second review: pending.
- **Human sign-off:** pending (named maintainer required).
