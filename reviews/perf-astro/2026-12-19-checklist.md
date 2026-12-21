# Review checklist: `perf-astro`

- **Skill:** Astro Performance Playbook (`perf-astro`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/tech-leads-club/agent-skills @ `790fa0e270b08398d381de1d759c1883d7daf810` (path `packages/skills-catalog/skills/(performance)/perf-astro`, retrieved 2026-12-19)
- **Licence:** CC-BY-4.0 (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Tech Leads Club
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1526 B), SKILL.md (3691 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/perf-astro/2026-12-19-scan.json` - 0 hard failures. 2 R11 hits (line 13 `npm install astro-critters @playform/compress`, line 135 `npx lighthouse`): commands the agent runs in the user's Astro project to set up and measure optimizations, not bundled code. Unpinned versions noted. Domains in text: fonts.googleapis.com, fonts.gstatic.com, your-site.com.
- **Category (final):** primary `engineering/frontend`, also `engineering/devops`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none (`modified: false`, copied verbatim)
- **Safety notes:** Astro performance guidance (critical CSS, compression, font loading, LCP). Edits config and layout files in the user's project; no credentials.
- **Network and URLs:** fonts.googleapis.com / fonts.gstatic.com appear in the example layout (Google Fonts); your-site.com is the measurement target placeholder.
- **Human sign-off:** pending (named maintainer required).
