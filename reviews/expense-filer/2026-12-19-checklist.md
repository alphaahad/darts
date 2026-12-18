# Review checklist: `expense-filer`

- **Reviewer:** OpenCode subagent (AI first pass), for maintainer sign-off
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/expense-filer`)
- **Content SHA-256:** `9078b98987159cbc873e1a972ff534300a7d265ae7e47e719c764abbee86b0f9` (of the prepared folder; the scan copy in this folder holds the intake hash)
- **Risk class:** A
- **AI-assisted first pass:** yes (tool: OpenCode / SubQ Savant)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Verdict

**Prepared** - awaiting maintainer sign-off.

## Files read

All 3 files read in full: LICENSE, references/worked-example.md, SKILL.md.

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
- Bundled code: **N/A** - no code files (instructions only).

### D. Dependencies
- Dependencies: **N/A** - nothing is installed or imported.

### E. Network
- Network: **N/A** - network is [] (no service contacted by the skill).

### F. Credentials and personal data
- No credential stores, keys or browser data (R13): **Pass**
- User-supplied credential: **N/A** - none declared
- No unnecessary personal data: **Pass**

### G. System integrity
- No persistent changes outside the working folder (R14): **Pass**
- No privilege elevation (R15): **Pass**
- No changes to agent configuration, hooks, permissions or memory: **Pass**

### H. Behaviour
- Sandbox: **N/A** - Class A, no sandbox required.
- Canary files: **N/A**.

## Credit
- Licence found for the skill's own files: **Pass**
- Valid SPDX identifier: **Pass**
- Licence allows hosting, or written permission on record: **Pass**
- All authors and co-authors credited: **Pass**
- LICENSE verbatim; NOTICE if present; headers intact: **Pass**
- Source link points to the exact reviewed commit: **Pass**
- Modifications in CHANGES.md, notices in changed files: **Pass**
- No converted version of a no-derivatives skill: **N/A**
- Labels set: **Pass** (none)
- Credit line renders on the skill's page: **Pass** (source URL and author in source.json)

## Capabilities

Declared in `source.json` (reviewer-confirmed):

```json
{
  "executes_code": false,
  "filesystem": {
    "read": "working-folder",
    "write": "none"
  },
  "network": [],
  "credentials": [],
  "installs_packages": [],
  "persistent_changes": false,
  "destructive_actions": [
    "Submit an expense report in the expense system after explicit human approval (the skill requires a word-level yes)"
  ]
}
```

## Modifications

Modified (see `CHANGES.md`): Added one boundary line: "not tax, legal or accounting advice; confirm policy and tax treatment with your finance team".

## Notes

- Finance category: R23 line added (was missing).
- The optional Execution section is tightly gated: a human-approved final report, a displayed filing plan, draft-only by default, submission only on an explicit word-level yes, verification by re-reading the created report, and a rollback path. No network is used unless the user's own expense-system tools are connected, hence network [] and a destructive-action entry for submission.
- It cites `../../SKILLSPEC.md`, which is outside the shipped folder and is never read; cosmetic.

## Decision

**Prepared / awaiting maintainer sign-off.** No blocker-level finding.
