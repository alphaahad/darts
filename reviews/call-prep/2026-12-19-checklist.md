# Review checklist: `call-prep`

- **Reviewer:** OpenCode subagent (AI first pass), for maintainer sign-off
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `fb4cd93669dab82a1ad8528e5abf5337f8db5918` (path `partner-built/common-room/skills/call-prep`)
- **Content SHA-256:** `da856436a038d8f1dfd4a707afad896fe6b028db956a0eae6f26999a039dd236`
- **Risk class:** C
- **AI-assisted first pass:** yes (tool: OpenCode / SubQ Savant)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Verdict

**Prepared** - awaiting maintainer sign-off.

## Files read

All 3 files read in full: LICENSE, references/call-types-guide.md, SKILL.md.

## Automated scan

Scan copy: `2026-12-19-scan.json`. Hard failures: 0.
- No automated-scan findings (hard failures: 0).

## Safety

### A. Provenance and licence
- Source URL, exact commit and retrieval date recorded: **Pass**
- Author identified and credited: **Pass** (Anthropic)
- Licence identified (SPDX) and allows redistribution: **Pass** (Apache-2.0, `LICENSE`)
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
- Bundled code: none; the skill drives tools supplied by the harness.

### D. Dependencies
- Dependencies: none bundled or installed.

### E. Network
- Network: no endpoint is called by the skill itself, so network is []; access is through the
  user's connected MCP/connector tools. No telemetry.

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
- Labels set: **Pass** (verified-creator)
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
    "Create or update activities, notes and tags on Common Room records after explicit approval of each group"
  ]
}
```

## Modifications

None - copied verbatim (modified=false).

## Notes

- Network: the skill drives Common Room MCP tools plus optional calendar, conversation-intelligence
  and web-search connectors supplied by the harness. No endpoint is called by the skill itself, so
  network is [] - the same treatment as the other Common Room skills (contact-actions, watchlist...).
  No credential names are read; the connectors authenticate in the harness.
- Writes to Common Room only after one approval per group, and never logs activities on teammates.
- Apache-2.0: LICENSE kept verbatim. It carries an odd trailing prose fragment after the Apache text
  (inert words, no instructions, not part of the licence); kept unchanged as required. No NOTICE file.
- It refers to sibling account-research / contact-research skills that are not shipped here; the
  research steps are still described well enough to do by hand. Cosmetic gap, not a safety issue.

## Decision

**Prepared / awaiting maintainer sign-off.** No blocker-level finding.
