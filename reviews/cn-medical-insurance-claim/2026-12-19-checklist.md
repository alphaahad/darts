# Review checklist: `cn-medical-insurance-claim`

- **Reviewer:** OpenCode subagent (AI first pass), for maintainer sign-off
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/cn-medical-insurance-claim`)
- **Content SHA-256:** `42d177f0d8e01003f00bce8f9e78dd44862b79ea68c956dcd46d63340eea41be` (of the prepared folder; the scan copy in this folder holds the intake hash)
- **Risk class:** A
- **AI-assisted first pass:** yes (tool: OpenCode / SubQ Savant)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Verdict

**Prepared** - awaiting maintainer sign-off.

## Files read

All files read in full: `CHANGES.md`, `LICENSE`, `SKILL.md`

## Automated scan

Scan copy: `2026-12-19-scan.json`. Hard failures: 0.

Findings and disposition: None.

## Capabilities

Reads the working folder only (pasted/uploaded documents); writes nothing. No code execution, network, credentials, package installs, persistent changes or destructive actions.

## Modifications

`SKILL.md`: added one professional-advice boundary sentence (R23), with a top notice; `CHANGES.md` added. `modified: true`.

## Notes

Medical-insurance navigation in a regulated market. It already avoided inventing figures and routed local figures to the 医保局, but had no explicit not-advice/professional line, so one boundary sentence was added (R23) with a top notice and a CHANGES.md entry. The only domain is the author's browser-link, never contacted.
