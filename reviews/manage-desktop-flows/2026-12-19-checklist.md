# Review checklist: `manage-desktop-flows`

- **Skill:** Manage Desktop Flows (`manage-desktop-flows`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/microsoft/power-platform-skills @ `e1c512b27131796598777f50a5c66b3407ac1093` (path `plugins/power-automate/skills/manage-desktop-flows`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) Microsoft Corporation.
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (`LICENSE`, `SKILL.md`) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hits, 0 hard failures.
- **Category (final):** primary `business/operations`, also `engineering/devops`. Target role corrected from data/spreadsheets: it is RPA operations, not spreadsheet work.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": ["running a desktop flow on a machine with real side effects (the MCP tool's confirmation form is the user's confirmation)"]}`
- **Modifications:** None - copied verbatim (`modified: false`).

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass with note | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). Running a flow has real side effects; the skill relies on the MCP tool's confirmation form as the user's confirmation rather than asking in chat, which is declared under `destructive_actions` (R16). |
| C. Code | N/A | No bundled code; MCP tool calls only. |
| D. Dependencies | Pass with note | Requires the FlowAgent MCP server from the same plugin; no package install is instructed. |
| E. Network | Pass with note | Service access is mediated by the MCP server; no domain appears in the skill text, so none is declared. |
| F. Credentials and personal data | Pass | The skill handles no credential itself; the MCP session authenticates the user. |
| G. System integrity | Pass | No persistent changes, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A. |

| Credit line | Pass | Microsoft credited with a link to the exact reviewed commit. |

## Notes

`allowed-tools` lists the full FlowAgent tool surface (including delete/cancel tools), but the instructions only cover listing flows, listing machine groups and running a flow. A reviewer at sign-off should confirm the MCP server's own permission prompts cover the destructive tools before they are ever used.

**Human sign-off:** pending (named maintainer required).
