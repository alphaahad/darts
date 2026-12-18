# Review checklist: `cn-gig-earnings-review`

- **Reviewer:** OpenCode subagent (AI first pass), for maintainer sign-off
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/cn-gig-earnings-review`)
- **Content SHA-256:** `380f63501bd03fcf748237cfd9e1a471ad063aacb7e82e58052f219e190677ad` (same as the intake hash)
- **Risk class:** A
- **AI-assisted first pass:** yes (tool: OpenCode / SubQ Savant)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Verdict

**Prepared** - awaiting maintainer sign-off.

## Files read

All files read in full: `LICENSE`, `SKILL.md`

## Automated scan

Scan copy: `2026-12-19-scan.json`. Hard failures: 0.

Findings and disposition: None.

## Capabilities

Reads the working folder only (pasted/uploaded documents); writes nothing. No code execution, network, credentials, package installs, persistent changes or destructive actions.

## Modifications

None - copied verbatim (`modified: false`).

## Notes

Gig-earnings arithmetic from the user's own records; states no tax rate or threshold, routes tax/social-insurance questions to the 税务局, 12366, 人社 department or a lawyer, and gives no legal/tax advice (R23 present). No domains in the scan.
