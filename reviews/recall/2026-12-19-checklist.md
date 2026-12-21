# Review checklist: `recall`

- **Skill:** Recall (`recall`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/michael-denyer/pstack-claude @ `e7a33843782be4657b28b1207c24a51cb722d96e` (path `plugins/pstack/skills/recall`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Lauren Tan
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (`LICENSE`, `SKILL.md`) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 1 soft R14 mention (it reads the agent's own project directory), 0 hard failures.
- **Category (final):** primary `engineering/fullstack`, also `everyday/organising`. Target role corrected from data/spreadsheets: it is a context-recall workflow, not spreadsheet work.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": ["working-folder", "$HOME/.claude/projects"], "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** None - copied verbatim (`modified: false`).

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim. The licence names Lauren Tan, while the repository owner is Michael Denyer; both are credited. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code; `node`/`git`/`gh` commands are ordinary tooling named in the instructions. |
| D. Dependencies | Pass with note | Uses the plugin's own helper script (`claude-project-dir.mjs`) when present; no package install. |
| E. Network | N/A | No domain is named; if `gh` is used it talks to GitHub through the user's existing CLI auth. |
| F. Credentials and personal data | Pass with note | It reads the user's own chat transcripts under `${CLAUDE_CONFIG_DIR:-$HOME/.claude}/projects` - declared as a read path. It instructs scoping to the active project and sanitising private context before public output. It does not read credential stores. |
| G. System integrity | Pass | Read-only over transcripts; no changes to the agent's memory, settings or configuration (the R14 mention is about reading, not writing). |
| H. Behaviour | N/A | Class A. |
| Credit line | Pass | Michael Denyer and Lauren Tan credited; source links to the exact reviewed commit. |

## Notes

The skill is a meta-workflow (rebuild context before resuming work); it depends on sibling `poteto-mode`/`reflect`/`unslop` skills from the same plugin that are not part of this download.

**Human sign-off:** pending (named maintainer required).
