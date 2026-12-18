# Review checklist: `figma-design-qa`

- **Reviewer:** OpenCode subagent (AI first pass), for maintainer sign-off
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/figma-design-qa`)
- **Content SHA-256:** `3c0cbc441e5f2de380a55be99997e7bf6a8d5e08df8098e21f2f7b3135dfd4c6` (of the prepared folder; the scan copy in this folder holds the intake hash when they differ)
- **Risk class:** A
- **AI-assisted first pass:** yes (tool: OpenCode / SubQ Savant)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Verdict

**Prepared** - awaiting maintainer sign-off.

## Files read

All files read: CHANGES.md, LICENSE, SKILL.md

## Automated scan

Scan copy: `2026-12-19-scan.json`. Hard failures: 0.

Findings and disposition: R11 at SKILL.md:42 (`npx notugly check <url>`) - fixed: `notugly check <url>` (installed copy) and the `npx --yes` helper commands changed to `npx --no`; the URL-fetching `onepager` command removed; install note added.

## Capabilities

None beyond reading the working folder.

## Modifications

SKILL.md: `npx --yes` -> `npx --no`, `npx notugly check` -> `notugly check`, removed the `onepager <url>` command, added an install-at-exact-version note, removed the promotional browser link. CHANGES.md added.

## Notes

Both files read in full. QA checklist guidance only.
