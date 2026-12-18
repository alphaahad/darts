# Review checklist: `figma-annotation-guide`

- **Reviewer:** OpenCode subagent (AI first pass), for maintainer sign-off
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/figma-annotation-guide`)
- **Content SHA-256:** `804d5abb63c1503b169c02efe3d583005b675be45917acbcd75b28c0e08c7039` (of the prepared folder; the scan copy in this folder holds the intake hash when they differ)
- **Risk class:** A
- **AI-assisted first pass:** yes (tool: OpenCode / SubQ Savant)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Verdict

**Prepared** - awaiting maintainer sign-off.

## Files read

All files read: CHANGES.md, LICENSE, SKILL.md

## Automated scan

Scan copy: `2026-12-19-scan.json`. Hard failures: 0.

Findings and disposition: R11 (not flagged by the intake scan but present): `npx --yes notugly ...` and `notugly onepager <url>` - fixed to `npx --no`, URL-fetching command removed, install note added.

## Capabilities

None beyond reading the working folder.

## Modifications

SKILL.md: `npx --yes` -> `npx --no`, removed the `onepager <url>` command, added an install-at-exact-version note, removed the promotional browser link. CHANGES.md added.

## Notes

Both files read in full. Handoff annotation guidance only.
