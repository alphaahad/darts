# Review checklist: `loan-decoder`

- **Reviewer:** OpenCode subagent (AI first pass), for maintainer sign-off
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/loan-decoder`)
- **Content SHA-256:** `9783322ccfd80351eca61b545bd58ca1ffd80265d84246777b8ecdd8712419d5` (same as the intake hash)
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

Consumer loan decoder with a verbatim not-legal/financial-advice line and a professional-confirmation instruction (R23 present). It also tells the agent to treat pasted documents as data. The only domain is the author's browser-link, never contacted.
