# Review checklist: `design-system-generate`

- **Reviewer:** OpenCode subagent (AI first pass), for maintainer sign-off
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/design-system-generate`)
- **Content SHA-256:** `d76866e7c76f5fbfeb809975b7c4fe0dd1d8f36b20ad228e429a38239e8cc1d7` (of the prepared folder; the scan copy in this folder holds the intake hash when they differ)
- **Risk class:** A
- **AI-assisted first pass:** yes (tool: OpenCode / SubQ Savant)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Verdict

**Prepared** - awaiting maintainer sign-off.

## Files read

All files read: CHANGES.md, LICENSE, SKILL.md

## Automated scan

Scan copy: `2026-12-19-scan.json`. Hard failures: 0.

Findings and disposition: R11 at SKILL.md:79 and :90 (`npx --yes notugly ...`) - fixed: `npx --no` (installed copy only), plus a note to install an exact reviewed version; remaining prose `npx notugly` mentions rewritten to `notugly`. R11 was not a hard failure in the intake scan but is an automatic-rejection pattern, so it was fixed.

## Capabilities

None beyond reading the working folder.

## Modifications

SKILL.md: `npx --yes` -> `npx --no`, install-at-exact-version note added, prose `npx notugly` -> `notugly`, promotional browser link removed. CHANGES.md added.

## Notes

Both files read in full. Colour/contrast work is generative text guidance; no code is bundled or run by the skill.
