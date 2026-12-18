# Review checklist: `verified-security-audit`

- **Reviewer:** OpenCode subagent (AI first pass), for maintainer sign-off
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/verified-security-audit`)
- **Content SHA-256:** `4d551d3536caa359fe56e743c381e88b25209bb46f02195edd349d1c357749c1` (same as the intake hash)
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

Security-audit methodology; pure instructions, no code. It insists on authorisation and scope first and leaves exploit code out. The only domain is the author's browser-link, never contacted.
