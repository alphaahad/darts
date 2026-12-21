# Review Checklist - `automate-me`

- **Date:** 2026-12-21
- **Reviewer (first pass):** AI first pass (opencode prep agent, cluster 17)
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)
- **Source:** https://github.com/michael-denyer/pstack-claude @ `e7a33843782be4657b28b1207c24a51cb722d96e` (path `plugins/pstack/skills/automate-me`)
- **Licence:** MIT (`LICENSE`; Copyright (c) 2026 Lauren Tan)
- **Content SHA-256 (upstream, from scan):** `80d8450b43579088f35624155f1b3be4fb8fcab58595a420fa8141a14b0a2f14`
- **Files read:** CHANGES.md (11 lines), LICENSE (22 lines), SKILL.md (115 lines) - every file read in full
- **Scan findings:** None. No hard failures.
- **Capabilities:** executes_code=false; filesystem read=["working-folder", "this workspace's transcript folder under ~/.claude/projects/"], write="working-folder"; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[]
- **Modifications:** see CHANGES.md; notice added at the top of each changed file.
- **Notes:** Reads only the current workspace's transcripts (explicitly not other projects). Modified: removed the call to an unbundled Node script (from the reflect skill), removed writing into the agent's personal ~/.claude/skills folder (R14), and made commit/PR need user confirmation. Depends on unbundled plugin-dev:skill-development, unslop and poteto-mode skills. Role corrected from people/learning-dev to engineering/ml-ai.
- **Rescan:** Post-fix rescan of skills/automate-me: 0 hits, 0 hard.
