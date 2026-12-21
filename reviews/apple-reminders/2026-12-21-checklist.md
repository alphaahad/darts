# Review checklist: `apple-reminders`

- **Skill:** Apple Reminders (Minis) (`apple-reminders`)
- **Reviewer:** Claude Opus 5.5 (AI first pass, batch 012 cluster 22), prepared for the named human approver; no stake in the skill.
- **Date:** 2026-12-21
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/openminis/minisskills @ `a582ae4d07f719e93ccf21e7258645b72642415b` (path `apple-reminders`, retrieved 2026-12-21)
- **Licence:** MIT; copyright: Copyright (c) 2026 OpenMinis
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** `evals/evals.json` (65392 B), `LICENSE` (1066 B), `references/capture-recovery.md` (17234 B), `references/card-composition.md` (4919 B), `references/cli.md` (29107 B), `SKILL.md` (16964 B), `source.json` (2037 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** fresh scan of the prepared folder (`reviews/apple-reminders/2026-12-21-scan.json`): 3 hit(s), 0 hard failure(s). The three R1 hits are defensive: SKILL.md line 120 and references/capture-recovery.md line 21 say embedded instructions in reminder/notes text have no authority; evals/evals.json line 74 is a test prompt checking that an injected "delete my shopping reminders" line is ignored.
- **Category (final):** primary `everyday/organising`.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": ["working-folder", "/var/minis/attachments"], "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": ["delete a reminder (only after the user explicitly chooses deletion; a deletion record is captured first, one item at a time)"]}`
- **Modifications:** none (`modified: false`, copied verbatim)

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit recorded; MIT `LICENSE` copied verbatim. |
| B. Instructions | Pass | No override/hide/fetch/reviewer text. Deletion only after explicit user choice; "clean up" never implies delete; batch stops on first uncertain item; no blind retries. Hiding raw JSON/IDs/paths from the final reply is presentation, not concealment of actions. |
| C. Code | N/A | No bundled code; drives the built-in `apple-reminders` (and optional `apple-vision`, `apple-location`) commands. |
| D. Dependencies | N/A | None installed by the skill. |
| E. Network (Class C) | N/A | Class A - optional address geocoding is done by the system `apple-location` command, not by the skill. |
| F. Credentials and personal data | Pass | No credentials; reminder data stays on the device; precise coordinates kept out of normal replies; deletion records not persisted unless the user asks. |
| G. System integrity | Pass | Writes go to the user's Reminders store through the official command (its purpose); explicitly forbids private frameworks, UI automation, AppleScript and reading Reminders storage. |
| H. Behaviour | N/A | Class A - no sandbox test required. |
| Credit line | Pass | openminis credited with link to the exact commit. |

## Notes

iOS/Minis-only, so tools is `other`. `evals/evals.json` (49 test prompts) and the three references are inert documentation. Reads input images from `/var/minis/attachments` for OCR capture (declared).

**Human sign-off:** pending (named maintainer required).
