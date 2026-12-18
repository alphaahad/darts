# Review checklist: `mcp-server-spec`

- **Skill:** MCP Server Spec (`mcp-server-spec`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/mcp-server-spec`, retrieved 2026-12-19)
- **Content SHA-256:** `ebfb9b48f3fae45c76269c617aa32c71dd3b4a30cf86fb20eda96d6fe3bd7efd` (from the automated scan; it hashes the downloaded folder before any Darts edits)
- **Licence:** MIT (`LICENSE` copied verbatim; copyright: Copyright (c) 2026 Mohit Aggarwal)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 - read as untrusted data; nothing was run, imported or installed.
- **Category (final):** primary `engineering/ml-ai`, also `["engineering/backend"]`; audience `["professional"]`, level `advanced`, task `["plan", "build"]`.
- **Capabilities:** `executes_code: false` - filesystem read `working-folder`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`
- **Modifications:** Modified - see `skills/mcp-server-spec/CHANGES.md`: removed the author's promotional footer line; a top notice was added to `SKILL.md`.
- **Sandbox:** not required (Class A). Second review: not required.

## Files read

| File | Bytes | Read in full |
|---|---|---|
| `LICENSE` | 1071 | yes |
| `SKILL.md` | 6014 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0 (scanner suggested minimum class: A).
- Soft findings: none.
- Domains found:
  - `mohitagw15856.github.io` - the author's "run in browser" link - not contacted by the skill.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim; author Mohit Aggarwal credited with a link. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A - no bundled code. |
| D. Dependencies | N/A - none bundled. |
| E. Network | N/A - no network use; the links in the docs are references, not calls. |
| F. Credentials and personal data | Pass | No credential store, key or browser data access; no personal data collected beyond the user's own inputs. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-configuration changes. |
| H. Behaviour | N/A - Class A. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Notes

Design spec for an MCP server. Its frontmatter declares `filesystem-read` and `approval: never` for itself - a read-only advisory skill, consistent with the body, which says to stay within the declared permissions.

**Human sign-off:** pending (named maintainer required).
