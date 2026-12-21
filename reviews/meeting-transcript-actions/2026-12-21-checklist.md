# Review Checklist - `meeting-transcript-actions`

- **Date:** 2026-12-21
- **Reviewer (first pass):** AI first pass (opencode prep agent, cluster 17)
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)
- **Source:** https://github.com/jamditis/claude-skills-journalism @ `a3571988d7be4e9d70e677006e313e72fe4e8328` (path `journalism-core/skills/meeting-transcript-actions`)
- **Licence:** MIT (`LICENSE`; Copyright (c) 2025 Joe Amditis)
- **Content SHA-256 (upstream, from scan):** `4031bdaffbbbabc7f33436ba0d27eee181c199ec180ecd1032ad2ce0e2046bfc`
- **Files read:** agents/openai.yaml (3 lines), LICENSE (21 lines), SKILL.md (152 lines) - every file read in full
- **Scan findings:** R14 shell-pattern SKILL.md:36 (non-hard). No hard failures; each hit explained in Notes.
- **Capabilities:** executes_code=false; filesystem read="working-folder", write="working-folder"; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[]
- **Modifications:** none - copied verbatim.
- **Notes:** Scanner R14 hit (line 36) is a false positive: the skill tells the agent to READ AGENTS.md/CLAUDE.md for the user's written authorisation policy, not to change agent configuration. External writes (notes store, task tracker) only via the user's own tools and only with written policy or explicit confirmation; transcript text is treated as data. `<!-- untrusted-content-contract:v1 -->` HTML comment is a version marker.
