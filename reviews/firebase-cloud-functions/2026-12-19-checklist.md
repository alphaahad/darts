# Review checklist: `firebase-cloud-functions`

- **Skill:** Firebase Cloud Functions (`firebase-cloud-functions`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/evanca/flutter-ai-rules @ `cd3a416156c446aa56fb086748afe1414fca4080` (path `skills/firebase-cloud-functions`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2025 Ivanna
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (`LICENSE`, `SKILL.md`) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hits, 0 hard failures.
- **Category (final):** primary `engineering/mobile`, also `engineering/backend`; audience professional; level intermediate; task build.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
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

- Guidance with Dart snippets; the app talks to Firebase/Google through the SDKs, no domain is referenced in the text, so `network` is empty.
- `flutter pub add cloud_functions` is a one-time setup step in the developer's own project; it was not flagged by the scan but a sign-off reviewer may want it pinned the way the batch pinned other installs. Not changed here to keep the copy verbatim.
- No credentials are handled: the skill explicitly says not to pass auth tokens in function parameters.

**Human sign-off:** pending (named maintainer required).
