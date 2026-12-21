# Review checklist: `wiki-dashboard`

- **Skill:** Wiki Dashboard (`wiki-dashboard`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/ar9av/obsidian-wiki @ `9882997bc454841955b5bd7eb20153e6fd60b4cc` (path `skills/wiki-dashboard`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Ar9av
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (`LICENSE`, `SKILL.md`) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 1 soft R13 mention (`.env` as a config source), 0 hard failures.
- **Category (final):** primary `data/bi`, also `everyday/organising`.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": ["$OBSIDIAN_VAULT_PATH"]}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** None - copied verbatim (`modified: false`).

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code; YAML and Dataview snippets are illustrative. |
| D. Dependencies | Pass with note | Optional `qmd` CLI for the search index; no install command and no version pin. |
| E. Network | N/A | No network use. |
| F. Credentials and personal data | Pass with note | The `.env` hit is config resolution (`OBSIDIAN_VAULT_PATH`, `QMD_*`), not a credential read; no secret is read or written. |
| G. System integrity | Pass | Writes only vault dashboards under `$OBSIDIAN_VAULT_PATH/_meta/` and appends to its `log.md`; no system or agent-config changes. |
| H. Behaviour | N/A | Class A. |
| Credit line | Pass | Arnav credited with a link to the exact reviewed commit. |

## Notes

File writes go to the user's Obsidian vault, which is outside the working folder unless the user works inside it - declared as `$OBSIDIAN_VAULT_PATH`. It also asks before modifying an existing note. The optional `qmd update`/`embed` commands run a local CLI; no package is installed.

**Human sign-off:** pending (named maintainer required).
