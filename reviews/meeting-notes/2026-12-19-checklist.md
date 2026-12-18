# Review checklist: `meeting-notes`

- **Reviewer:** OpenCode subagent (AI first pass), for maintainer sign-off
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/meeting-notes`)
- **Content SHA-256:** `929542a69cec459134918bc41f4e6ef08a790bc1410e5322a6e98011cfa11a82` (same as the intake hash)
- **Risk class:** A
- **AI-assisted first pass:** yes (tool: OpenCode / SubQ Savant)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Verdict

**Prepared** - awaiting maintainer sign-off.

## Files read

All files read in full: `LICENSE`, `SKILL.md`, `SLIM.md`, `references/decisions-vs-discussion.md`, `references/worked-example.md`, `templates/notes-skeleton.md`

## Automated scan

Scan copy: `2026-12-19-scan.json`. Hard failures: 0.

Findings and disposition: None.

## Capabilities

Reads and writes the working folder only (it can append to a `brain/` folder if one exists). No code execution, network, credentials, package installs, persistent changes or destructive actions.

## Modifications

None - copied verbatim (`modified: false`).

## Notes

The only skill in this cluster that writes files: it may append to a `brain/` folder in the working folder when one exists. Its optional MCP section (Notion/tracker posting) runs only through already-connected tools after explicit human approval of the notes and destination; no domain is named and there is no code. Ships extra reference and template files, all read in full.
