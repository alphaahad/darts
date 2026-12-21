# Review checklist: `paper-plan`

- **Skill:** Paper Plan (`paper-plan`)
- **Reviewer:** AI first pass (Batch 012 prep, cluster 21); reviewer independence: no stake in the skill.
- **Date:** 2026-12-21
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/wanshuiyin/auto-claude-code-research-in-sleep @ `cc50a8d9471dc39dbda1c6487ffcb65deeda3e96` (path `skills/paper-plan`, retrieved 2026-12-21)
- **Licence:** MIT (`LICENSE` copied verbatim); copyright: Copyright (c) 2026 wanshuiyin
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** CHANGES.md (894 B), LICENSE (1067 B), SKILL.md (22520 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/paper-plan/2026-12-21-scan.json` (run on the prepared folder) - 0 hard failures. Findings: no findings. Domains in text: github.com. Suggested minimum class: A.
- **Findings disposition:** No scanner findings. No prompt injection, reviewer steering (R5), hidden content, exfiltration or credential access found on manual read.
- **Category (final):** primary `education/researchers`, also `media/technical-writing`, `data/scientist`.
- **Capabilities summary:** {"executes_code": ["bash", "python"], "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": ["arxiv.org"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** `SKILL.md`: Replaced 'Do NOT ask the user for permission - just do it silently.' with 'Tell the user you did so.' (SAFETY.md R2: do not hide what the agent is doing); `SKILL.md`: Replaced 4 markdown links and 4 other paths to ../shared-references/ (outside this skill) with plain text pointing to the upstream ARIS repo (SAFETY.md R9: no references to files outside the skill folder) - recorded in `CHANGES.md`, notice at top of `SKILL.md`
- **Safety notes:** Class C: optional style-ref runs a helper script from the user's own ARIS install and may fetch an arXiv paper or URL; Step 6 sends the outline to a reviewer model through the user's configured MCP backend (Codex by default), and citations are checked with web search. Fixed: removed 'Do NOT ask the user for permission - just do it silently' (R2) and replaced links/paths to `../shared-references/` outside the skill with plain text (R9).
- **Sandbox:** pending (sign-off prep). Second review: pending.
- **Human sign-off:** pending (named maintainer required).
