# Review checklist: `component-view`

- **Reviewer:** OpenCode subagent (AI first pass), for maintainer sign-off
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `fb4cd93669dab82a1ad8528e5abf5337f8db5918` (path `partner-built/zoom-plugin/skills/meeting-sdk/web/component-view`)
- **Content SHA-256:** `11092f4386ed0000421077dfc0011132a58c92a870f9a3fc519d2a8da58b3bdd` (of the prepared folder; the scan copy in this folder holds the intake hash when they differ)
- **Risk class:** A
- **AI-assisted first pass:** yes (tool: OpenCode / SubQ Savant)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Verdict

**Prepared** - awaiting maintainer sign-off.

## Files read

All files read: CHANGES.md, LICENSE, references/README.md, RUNBOOK.md, SKILL.md

## Automated scan

Scan copy: `2026-12-19-scan.json`. Hard failures: 0.

Findings and disposition: R11 at SKILL.md:45 (`npm install @zoom/meetingsdk`) - accepted: an example for the user's own app, not executed by the skill, which bundles no code.

## Capabilities

None beyond reading the working folder.

## Modifications

SKILL.md and references/README.md: replaced links to files outside this skill folder with plain text. CHANGES.md added.

## Notes

All 4 files read in full. Same domain disposition as client-view.
