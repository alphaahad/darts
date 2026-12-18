# Review checklist: `readonly-mcp-wrapper`

- **Skill:** Read-Only MCP Wrapper (`readonly-mcp-wrapper`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/readonly-mcp-wrapper`, retrieved 2026-12-19)
- **Content SHA-256:** `5c865da7812b5112c13174ee7087fe73975285533111dad59059a151e44d9d02` (from the automated scan; it hashes the downloaded folder before any Darts edits)
- **Licence:** MIT (`LICENSE` copied verbatim; copyright: Copyright (c) 2026 Mohit Aggarwal)
- **Risk class:** B
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 3 - read as untrusted data; nothing was run, imported or installed.
- **Category (final):** primary `engineering/ml-ai`, also `["engineering/backend"]`; audience `["professional"]`, level `intermediate`, task `["build"]`.
- **Capabilities:** `executes_code: ["node"]` - filesystem read `working-folder`, write `working-folder` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`
- **Modifications:** Modified - see `skills/readonly-mcp-wrapper/CHANGES.md`: removed the author's promotional footer line; a top notice was added to `SKILL.md`.
- **Sandbox:** pending (sign-off prep). Second review: pending.

## Files read

| File | Bytes | Read in full |
|---|---|---|
| `LICENSE` | 1071 | yes |
| `SKILL.md` | 5175 | yes |
| `references/server-template.mjs` | 5625 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0 (scanner suggested minimum class: C).
- Soft findings and their disposition:
  - `R13` credential-path - `SKILL.md` line 76: The line warns not to serve `.env` files and keys along with docs - it protects credentials, it does not read them. `credentials: []`. Not a rejection.
- Domains found:
  - `mohitagw15856.github.io` - the author's "run in browser" link - not contacted by the skill.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim; author Mohit Aggarwal credited with a link. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | Pass - every line of the bundled template read; no dynamic execution of untrusted input, no runtime download, read-only file access within the served folder, errors do not leak absolute paths. |
| D. Dependencies | N/A - Node standard library only. |
| E. Network | N/A - the template opens no network connections. |
| F. Credentials and personal data | Pass | No credential store, key or browser data access; no personal data collected beyond the user's own inputs. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-configuration changes. |
| H. Behaviour | Pending - sandbox test still to run at sign-off. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Notes

Class B: bundled Node template (`references/server-template.mjs`, 110 lines) read in full - Node standard library only, stdio JSON-RPC, three read-only tools, realpath containment, no write/delete/network/child-process calls. It was not executed.

**Human sign-off:** pending (named maintainer required).
