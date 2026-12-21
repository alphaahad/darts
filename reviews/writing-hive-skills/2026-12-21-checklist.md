# Review Checklist - `writing-hive-skills`

- **Date:** 2026-12-21
- **Reviewer (first pass):** AI first pass (opencode prep agent, cluster 17)
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)
- **Source:** https://github.com/aden-hive/hive @ `7a96ac2b50f2d2c4a59c5ebed3ccb93ac88d6868` (path `core/framework/skills/_default_skills/writing-hive-skills`)
- **Licence:** Apache-2.0 (`LICENSE`; Copyright 2024 Aden)
- **Content SHA-256 (upstream, from scan):** `c3951f8d3dac9c20e270b0435d07f578ac71d3b8659bb029021a3e2d37c8e59a`
- **Files read:** CHANGES.md (10 lines), LICENSE (190 lines), SKILL.md (188 lines) - every file read in full
- **Scan findings:** R5 injection-phrase SKILL.md:83 (non-hard). No hard failures; each hit explained in Notes.
- **Capabilities:** executes_code=false; filesystem read="working-folder", write=["working-folder", "Hive skill folders via the Hive write_skill tool, after user confirmation"]; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[]
- **Modifications:** see CHANGES.md; notice added at the top of each changed file.
- **Notes:** Apache-2.0; no NOTICE file in the repository at the pinned commit. Modified: skills are created/replaced only with user agreement (original let the agent add queen/colony skills on its own initiative, a change to the agent's own instructions, R14), and cloned third-party skill folders need the user's go-ahead. Scanner R5 hit (line 83, 'pre-approved tools') is the spec's description of the allowed-tools field, not reviewer text. Commands named: `uv run hive skill validate/doctor/list`. Role corrected from media/technical-writing to engineering/ml-ai.
- **Rescan:** Post-fix rescan of skills/writing-hive-skills: 0 hard; same R5 allowed-tools false positive (now line 87).
