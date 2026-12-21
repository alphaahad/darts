# Review Checklist - `live-polls`

- **Date:** 2026-12-21
- **Reviewer (first pass):** AI first pass (opencode prep agent, cluster 17)
- **Risk class:** C
- **Verdict:** Prepared (`awaiting-sign-off`)
- **Source:** https://github.com/phuryn/pm-skills @ `9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef` (path `pm-execution/skills/live-polls`)
- **Licence:** MIT (`LICENSE`; Copyright (c) 2026 Pawel Huryn)
- **Content SHA-256 (upstream, from scan):** `c9b883c5ff49e7d6dc889a1de98ac70892aadc0dbc51a00177275b6a20582891`
- **Files read:** CHANGES.md (11 lines), LICENSE (21 lines), SKILL.md (80 lines) - every file read in full
- **Scan findings:** R11 shell-pattern SKILL.md:16 (non-hard). No hard failures; each hit explained in Notes.
- **Capabilities:** executes_code=false; filesystem read="none", write="none"; network=["askone.org"]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=["close a poll or room someone else is running (only after asking)"]
- **Modifications:** see CHANGES.md; notice added at the top of each changed file.
- **Notes:** Class C: if the user has chosen AskOne and connected its MCP server (user sign-in), the agent creates and runs polls on askone.org; opening, launching and revealing need the host's go-ahead, closing others' polls needs asking. Modified (R24/R11): AskOne is no longer the default tool, UTM tracking removed from its link, unpinned `npx skills add` line removed; the author's disclosure is kept. Further-reading link to the author's blog left as reading material.
- **Sandbox:** pending (sign-off prep). Second review: pending.
- **Rescan:** Post-fix rescan of skills/live-polls: 0 hard; 2 R11 hits are the Darts notice and CHANGES.md describing the removed npx line (text only).
