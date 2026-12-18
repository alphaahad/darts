# Review checklist: `claim-denial-decoder`

- **Reviewer:** OpenCode subagent (AI first pass), for maintainer sign-off
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/claim-denial-decoder`)
- **Content SHA-256:** `0848c4f0739ee2d1b249b5cc92a9aa42e4007845e3d57f7a4208ba766fab8b71` (same as the intake hash)
- **Risk class:** A
- **AI-assisted first pass:** yes (tool: OpenCode / SubQ Savant)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Verdict

**Prepared** - awaiting maintainer sign-off.

## Files read

All files read in full: `LICENSE`, `SKILL.md`, `references/worked-example.md`

## Automated scan

Scan copy: `2026-12-19-scan.json`. Hard failures: 0.

Findings and disposition: None.

## Capabilities

Reads the working folder only (pasted/uploaded documents); writes nothing. No code execution, network, credentials, package installs, persistent changes or destructive actions.

## Modifications

None - copied verbatim (`modified: false`).

## Notes

Insurance-appeal skill with a verbatim not-legal/financial-advice line, honest odds framing, and an escalation ladder ending at counsel (R23 present). Treats pasted denial letters as data. The only domain is the author's browser-link, never contacted.
