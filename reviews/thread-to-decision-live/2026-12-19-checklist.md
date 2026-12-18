# Review checklist: `thread-to-decision-live`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/thread-to-decision-live`)
- **Content SHA-256:** `07ecbaa3b1a2c7f4484d32002afc7a782ff43e15840685b39f0e2d3e2db891a6` (from the automated scan; unchanged by the copy)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 4430 bytes | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: none
- Domains found: mohitagw15856.github.io (SKILL.md:82)
- Final re-scan of the prepared folder: 0 hard failure(s), 0 finding(s).

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows redistribution; `LICENSE` copied verbatim; no NOTICE file upstream. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code; the skill only instructs the agent to use the host's Slack and Notion connectors. |
| D. Dependencies | N/A | None. |
| E. Network | Pass | `slack.com` and `notion.so` through the host's own connectors, named for the stated purpose; no telemetry; no domains hidden in the text. |
| F. Credentials and personal data | Pass | No credential, key or browser-data access; no personal data collected beyond the task. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | Pending | Sandbox: pending (sign-off prep). Second review: pending. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `none`, write `none` - network `["slack.com", "notion.so"]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`business/operations` (also: `product/ops`)

## Findings disposition and modifications

None - copied verbatim.

## Notes

Slack-to-Notion decision logging via the host's connectors. Writes only to the database the user specifies, invents no decision or owner, and falls back to an inline artifact when a connector is unavailable. Class C: slack.com and notion.so through connectors; no bundled code.
