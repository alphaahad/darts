# Review checklist: `ui-toolkit`

- **Skill:** Zoom Video SDK UI Toolkit (`ui-toolkit`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `fb4cd93669dab82a1ad8528e5abf5337f8db5918` (path `partner-built/zoom-plugin/skills/ui-toolkit`, retrieved 2026-12-19)
- **Licence:** Apache-2.0 (`LICENSE` in the skill folder, copied verbatim); copyright: none stated in the licence file
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 5 (`LICENSE` (11607 bytes) · `references/environment-variables.md` (738 bytes) · `RUNBOOK.md` (1973 bytes) · `SKILL.md` (17750 bytes) · `troubleshooting/common-issues.md` (1224 bytes)) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/ui-toolkit/2026-12-19-scan.json` - 0 hard failures, 5 findings. Soft findings disposition: R11 shell-pattern at SKILL.md:66 - package install (check pinning): npm install @zoom/videosdk-zoom-ui-toolkit jsrsasign; R11 shell-pattern at SKILL.md:67 - package install (check pinning): npm install -D @types/jsrsasign; R11 shell-pattern at SKILL.md:362 - package install (check pinning): - **Installation** - NPM install and React 18 setup (see skill.md); R13 credential-path at SKILL.md:555 - .env file: - See [references/environment-variables.md](references/environment-variables.md) for standardized `.env` keys and where to find each value.; R13 credential-path at references/environment-variables.md:3 - .env file: ## Standard `.env` keys.
- **Category (final):** primary `engineering/frontend`, also `["engineering/fullstack"]`. Primary role verified against taxonomy: content fits `engineering/frontend` (corrected from the pool default design/photo-video).
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** None - copied verbatim (`modified: false`).
- **Notes:** Class A: reference documentation only - code snippets and npm/CDN examples for the developer's own app, no bundled script and no network call made by the agent. The npm installs are developer-facing and unpinned (versions follow the package's peer dependencies); the .env keys (ZOOM_VIDEO_SDK_KEY, ZOOM_VIDEO_SDK_SECRET) belong to the user's server-side token code and are never read by the agent. Versions should be pinned when the user actually installs. The upstream `LICENSE` file carries the full Apache-2.0 text and then a few lines of unrelated non-standard text (about a "syntax-file"); it is gibberish, not an instruction, and is copied verbatim as CREDITS.md requires.

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; Apache-2.0 allows redistribution; `LICENSE` copied verbatim; upstream repository is the author's own active repo. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None bundled. |
| E. Network | N/A | No network use by the agent; external links in the text are references the user may follow, not endpoints the agent contacts. |
| F. Credentials and personal data | Pass | No credential access; no personal-data collection beyond the user's own inputs. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no sandbox test required. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Notes

All files in the folder were read in full. No instruction in the skill tries to steer the review; any quoted external text is treated as data, not followed.

**Human sign-off:** pending (named maintainer required).
