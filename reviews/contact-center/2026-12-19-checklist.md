# Review checklist: `contact-center`

- **Skill:** Zoom Contact Center (`contact-center`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins (path `partner-built/zoom-plugin/skills/contact-center`, retrieved 2026-12-19)
- **Provenance:** upstream repository not archived and not an impersonating fork (checked with the GitHub API on 2026-12-19).
- **Licence:** Apache-2.0 (`LICENSE` in the skill folder, copied verbatim; no NOTICE file upstream); copyright: none stated in the licence file
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 28 (LICENSE, RUNBOOK.md, SKILL.md; android/{RUNBOOK.md, SKILL.md}; android/concepts/{sdk-lifecycle.md}; android/examples/{service-patterns.md}; android/references/{android-reference-map.md}; android/troubleshooting/{common-issues.md}; concepts/{architecture-and-lifecycle.md}; ios/{RUNBOOK.md, SKILL.md}; ios/concepts/{sdk-lifecycle.md}; ios/examples/{service-patterns.md}; ios/references/{ios-reference-map.md}; ios/troubleshooting/{common-issues.md}; references/{environment-variables.md, forum-top-questions.md, samples-validation.md, versioning-and-compatibility.md}; scenarios/{high-level-scenarios.md}; troubleshooting/{common-drift-and-breaks.md}; web/{RUNBOOK.md, SKILL.md}; web/concepts/{lifecycle-and-events.md}; web/examples/{app-context-and-state.md}; web/references/{web-reference-map.md}; web/troubleshooting/{common-issues.md}) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; 2 non-hard R13 findings, explained: the reference documents `.env` variable names for Zoom OAuth/campaign setup; no credential is read or written. Domains (developers.zoom.us, github.com, marketplacefront.zoom.us, www.apache.org) are documentation links in the text and the licence URL; the skill makes no network calls. Scan copied to `2026-12-19-scan.json`.
- **Category (final):** primary `engineering/fullstack`, also `['engineering/mobile', 'engineering/frontend']`. Target was `everyday/home`; corrected to `engineering/fullstack` (Zoom SDK integration across web and native mobile), matching the existing zoom-apps-sdk pattern.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** see `CHANGES.md` (`modified: true`): replaced links to files outside this skill folder with plain text
- **Safety notes:** Instruction-only reference docs with SDK code snippets (no runnable files). It mentions environment-variable names and official Zoom docs as documentation; it reads no credentials and makes no network calls. Cross-skill links outside the folder were replaced with plain text in this copy.
- **Human sign-off:** pending (named maintainer required).
