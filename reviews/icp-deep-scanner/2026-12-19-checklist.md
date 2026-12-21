# Review checklist: `icp-deep-scanner`

- **Skill:** ICP Deep Scanner (`icp-deep-scanner`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/onewave-ai/claude-skills @ `57e9c62bc97c0e941c79811f2a460bcb109bfa72` (path `icp-deep-scanner`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2025 OneWave AI
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (`LICENSE`, `SKILL.md`) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hits, 0 hard failures.
- **Category (final):** primary `marketing/product-marketing`, also `sales/revops`, `data/analyst`; audience professional; level advanced; task analyse.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": ["SUPABASE_TOKEN"], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** None - copied verbatim (`modified: false`).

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

- Read-only by default and it demands confirmation before any write or outbound action - good boundary.
- Strong privacy rules: personas are archetypes, no real names/emails/IDs in the output, quotes scrubbed.
- `$SUPABASE_TOKEN` is the one named environment variable it would read for read-only SQL; `$OPENAI_API_KEY` appears only as an example of where tokens live and is not used.
- It reaches connected tools through MCP connectors and WebFetch/WebSearch; no domain appears in the text, so `network` is empty - the connected services are the user's own choice at runtime.

**Human sign-off:** pending (named maintainer required).
