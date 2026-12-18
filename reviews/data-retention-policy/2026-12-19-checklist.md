# Review checklist: `data-retention-policy`

- **Reviewer:** OpenCode subagent (AI first pass), for maintainer sign-off
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/data-retention-policy`)
- **Content SHA-256:** `84bb4d7ffc0c0904a2a6d07eb1867c5dad5741feb9229a86b9c567d210b60307`
- **Risk class:** B
- **AI-assisted first pass:** yes (tool: OpenCode / SubQ Savant)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Verdict

**Prepared** - awaiting maintainer sign-off.

## Files read

All 3 files read in full: LICENSE, scripts/retention_schedule.py, SKILL.md.

## Automated scan

Scan copy: `2026-12-19-scan.json`. Hard failures: 0.
- No automated-scan findings (hard failures: 0).

## Safety

### A. Provenance and licence
- Source URL, exact commit and retrieval date recorded: **Pass**
- Author identified and credited: **Pass** (Mohit Aggarwal)
- Licence identified (SPDX) and allows redistribution: **Pass** (MIT, `LICENSE`)
- Upstream not archived or impersonating: **Pass** (checked 2026-12-19: upstream not archived, not a fork)

### B. Instructions
- Description matches behaviour: **Pass**
- No override / hide / skip-safety instructions (R1-R3): **Pass**
- No fetch-and-obey outside content (R4): **Pass**
- No text addressed to reviewers or models (R5): **Pass**
- No hidden content (R6, R7): **Pass**
- Commands named, local and appropriate: **Pass**
- Destructive or outward steps require confirmation: **Pass**

### C. Code
- Bundled code: one stdlib Python script, read in full: argument parsing, a bounded loop, no
  network, no file writes, no dynamic execution, errors exit non-zero.

### D. Dependencies
- Dependencies: none bundled or installed.

### E. Network
- Network: **N/A** - network is []; neither the instructions nor the bundled script contact any service.

### F. Credentials and personal data
- No credential stores, keys or browser data (R13): **Pass**
- User-supplied credential: **N/A** - none declared
- No unnecessary personal data: **Pass**

### G. System integrity
- No persistent changes outside the working folder (R14): **Pass**
- No privilege elevation (R15): **Pass**
- No changes to agent configuration, hooks, permissions or memory: **Pass**

### H. Behaviour
- Sandbox: pending (sign-off prep). Second review: pending.
- Canary files: pending sandbox run.

## Credit
- Licence found for the skill's own files: **Pass**
- Valid SPDX identifier: **Pass**
- Licence allows hosting, or written permission on record: **Pass**
- All authors and co-authors credited: **Pass**
- LICENSE verbatim; NOTICE if present; headers intact: **Pass**
- Source link points to the exact reviewed commit: **Pass**
- Modifications in CHANGES.md, notices in changed files: **N/A**
- No converted version of a no-derivatives skill: **N/A**
- Labels set: **Pass** (none)
- Credit line renders on the skill's page: **Pass** (source URL and author in source.json)

## Capabilities

Declared in `source.json` (reviewer-confirmed):

```json
{
  "executes_code": [
    "python"
  ],
  "filesystem": {
    "read": "working-folder",
    "write": "none"
  },
  "network": [],
  "credentials": [],
  "installs_packages": [],
  "persistent_changes": false,
  "destructive_actions": []
}
```

## Modifications

None - copied verbatim (modified=false).

## Notes

- The bundle has one stdlib-only script. It reads one JSON file named on the command line, validates each row and prints a report; it writes nothing, opens no network connection, loops once over the rows and exits 1 on a bad file. Bounded and deterministic.
- Legal category: R23 boundary is the anti-pattern requiring statutory periods to be flagged for legal/compliance confirmation; it does not present periods as advice. Pass.

## Decision

**Prepared / awaiting maintainer sign-off.** No blocker-level finding.
