# Review checklist: `data-extractor`

- **Skill:** Data Extractor (`data-extractor`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/claude-office-skills/skills @ `9c4c7d5cd2813a8936bf2c9fdb174ea883b85a11` (path `data-extractor`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Claude Office Skills Contributors
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (`LICENSE`, `SKILL.md`) plus `CHANGES.md` (created by this review) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 4 R11 hits on intake (unpinned `pip install unstructured` variants); after the fix the re-scan of the final folder has 4 hits, 0 hard failures - the same commands pinned to `==0.27.39`.
- **Category (final):** primary `data/analyst`, also `engineering/data-eng`; audience professional; level intermediate; task analyse.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": ["unstructured==0.27.39"], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** Modified - see `CHANGES.md` and the notice at the top of `SKILL.md` (pinned the unstructured installs and filled the empty description); `modified: true`, `changes_file: CHANGES.md`.

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; licence file copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code - instructions only. |
| D. Dependencies | Pass | See capabilities; no package is bundled. |
| E. Network | Pass | No network call is made by the skill itself. |
| F. Credentials and personal data | Pass | No credential store or unnecessary personal data; see notes. |
| G. System integrity | Pass | No persistent changes, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Notes

- FIXED: all install examples are pinned to `unstructured==0.27.39` (R11); extras (`[pdf]`, `[all-docs]`, ...) belong to the same pinned distribution.
- The frontmatter description was empty (`">"`); filled in with a one-line summary.
- The skill is a knowledge/reference document with illustrative Python snippets; no script is bundled or executed by the skill itself.
- Privacy note: unstructured sends lightweight usage telemetry by default; the library documents `DO_NOT_TRACK` / `SCARF_NO_ANALYTICS` opt-outs. Worth mentioning to the user when the library is used.

**Human sign-off:** pending (named maintainer required).
