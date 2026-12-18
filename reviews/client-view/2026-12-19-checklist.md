# Review checklist: `client-view`

- **Reviewer:** OpenCode subagent (AI first pass), for maintainer sign-off
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `fb4cd93669dab82a1ad8528e5abf5337f8db5918` (path `partner-built/zoom-plugin/skills/meeting-sdk/web/client-view`)
- **Content SHA-256:** `44f30b606f9c8b09e41429780992c2a8aaabd6b39abdcd47221ad8dbbb9f38e8` (of the prepared folder; the scan copy in this folder holds the intake hash when they differ)
- **Risk class:** A
- **AI-assisted first pass:** yes (tool: OpenCode / SubQ Savant)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Verdict

**Prepared** - awaiting maintainer sign-off.

## Files read

All files read: CHANGES.md, LICENSE, references/README.md, RUNBOOK.md, SKILL.md

## Automated scan

Scan copy: `2026-12-19-scan.json`. Hard failures: 0.

Findings and disposition: R11 at SKILL.md:38 (`npm install @zoom/meetingsdk`) - accepted: it is an example for the user's own app, not a command the skill executes, and the skill bundles no code.

## Capabilities

None beyond reading the working folder.

## Modifications

SKILL.md and references/README.md: replaced links to files outside this skill folder with plain text. CHANGES.md added.

## Notes

All 4 files read in full. Domains (source.zoom.us CDN, marketplacefront.zoom.us API reference, developers.zoom.us docs) are example/reference URLs for the integration the user builds; the skill itself contacts nothing.
