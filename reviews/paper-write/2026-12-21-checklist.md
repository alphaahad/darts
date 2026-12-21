# Review Checklist - `paper-write`

- **Date:** 2026-12-21
- **Reviewer (first pass):** AI first pass (opencode prep agent, cluster 17)
- **Risk class:** C
- **Verdict:** Prepared (`awaiting-sign-off`)
- **Source:** https://github.com/wanshuiyin/auto-claude-code-research-in-sleep @ `cc50a8d9471dc39dbda1c6487ffcb65deeda3e96` (path `skills/skills-codex-claude-review/paper-write`)
- **Licence:** MIT (`LICENSE`; Copyright (c) 2026 wanshuiyin)
- **Content SHA-256 (upstream, from scan):** `27e30748566f219a3dce1e316b2a231b5ffc32b7af8c8085a6dbfb8b7f59fb63`
- **Files read:** CHANGES.md (10 lines), LICENSE (21 lines), SKILL.md (498 lines) - every file read in full
- **Scan findings:** None. No hard failures.
- **Capabilities:** executes_code=false; filesystem read="working-folder", write="working-folder"; network=["dblp.org", "doi.org"]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=["delete stale section files in paper/ (after backup and user confirmation)"]
- **Modifications:** see CHANGES.md; notice added at the top of each changed file.
- **Notes:** Class C: curl to dblp.org and doi.org (CrossRef via DOI redirect) for real BibTeX. The cross-review sends the draft to the user's own local claude-review MCP bridge (user-configured, not bundled). Modified: removed 'Do NOT ask the user for permission - just do it silently' (R2) and made stale-file deletion need backup plus confirmation (R16). Depends on unbundled ../shared-references and templates/. Role corrected from people/hr-ops to education/researchers.
- **Sandbox:** pending (sign-off prep). Second review: pending.
- **Rescan:** Post-fix rescan of skills/paper-write: 0 hits, 0 hard.
