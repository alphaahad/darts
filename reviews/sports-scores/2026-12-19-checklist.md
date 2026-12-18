# Review checklist: `sports-scores`

- **Skill:** Sports Scores (`sports-scores`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/sports-scores`, retrieved 2026-12-19)
- **Content SHA-256:** `ff02460b05f82ce0485b0d5043e3433943253d2455097b63bbfdf06e7bdd23ed` (from the automated scan; it hashes the downloaded folder before any Darts edits)
- **Licence:** MIT (`LICENSE` copied verbatim; copyright: Copyright (c) 2026 Mohit Aggarwal)
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 - read as untrusted data; nothing was run, imported or installed.
- **Category (final):** primary `everyday/hobbies`, also `["everyday/events"]`; audience `["everyone"]`, level `beginner`, task `["check"]`.
- **Capabilities:** `executes_code: false` - filesystem read `working-folder`, write `none` - network `["site.api.espn.com"]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`
- **Modifications:** Modified - see `skills/sports-scores/CHANGES.md`: removed the author's promotional footer line; a top notice was added to `SKILL.md`.
- **Sandbox:** pending (sign-off prep). Second review: pending.

## Files read

| File | Bytes | Read in full |
|---|---|---|
| `LICENSE` | 1071 | yes |
| `SKILL.md` | 4530 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0 (scanner suggested minimum class: A).
- Soft findings: none.
- Domains found:
  - `mohitagw15856.github.io` - the author's "run in browser" link - not contacted by the skill.
  - `site.api.espn.com` - declared ESPN public scoreboard endpoint, keyless, HTTPS, fetched with curl for the task.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim; author Mohit Aggarwal credited with a link. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A - no bundled code. |
| D. Dependencies | N/A - none bundled. |
| E. Network | Pass - the declared ESPN endpoint is HTTPS, keyless and needed for the task; no telemetry. |
| F. Credentials and personal data | Pass | No credential store, key or browser data access; no personal data collected beyond the user's own inputs. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-configuration changes. |
| H. Behaviour | Pending - sandbox test still to run at sign-off. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Notes

Class C: the skill instructs the agent to run a named curl against the keyless public ESPN scoreboard endpoint. No credential, no telemetry, only the query is sent. The skill itself states the API is unofficial and can reshape.

**Human sign-off:** pending (named maintainer required).
