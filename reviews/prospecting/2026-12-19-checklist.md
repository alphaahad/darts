# Review checklist: `prospecting`

- **Reviewer:** OpenCode subagent (AI first pass), for maintainer sign-off
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/coreyhaines31/marketingskills @ `90606af73c0848bc7d86e011a2e305c83961e0b3` (path `skills/prospecting`)
- **Content SHA-256:** `5f695edc22f24c7f2f0ee8032e41917848001aa4df9d167b3846479e22d24c29`
- **Risk class:** C
- **AI-assisted first pass:** yes (tool: OpenCode / SubQ Savant)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Verdict

**Prepared** - awaiting maintainer sign-off.

## Files read

All 15 files read in full: evals/evals.json, LICENSE, references/account-research.md, references/b2b-prospecting.md, references/compliance.md, references/data-sources.md, references/demand-signals.md, references/enrichment-playbook.md, references/list-sizing-and-refill.md, references/local-prospecting.md, references/saas-prospecting.md, references/signal-plays.md, references/signal-testing.md, references/sourcing-and-enrichment.md, SKILL.md.

## Automated scan

Scan copy: `2026-12-19-scan.json`. Hard failures: 0.
- No automated-scan findings (hard failures: 0).

## Safety

### A. Provenance and licence
- Source URL, exact commit and retrieval date recorded: **Pass**
- Author identified and credited: **Pass** (Corey Haines)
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
- Labels set: **Pass** (none)
- Credit line renders on the skill's page: **Pass** (source URL and author in source.json)

## Capabilities

Declared in `source.json` (reviewer-confirmed):

```json
{
  "executes_code": false,
  "filesystem": {
    "read": "working-folder",
    "write": "working-folder"
  },
  "network": [],
  "credentials": [],
  "installs_packages": [],
  "persistent_changes": false,
  "destructive_actions": [
    "Enrich or validate contacts through third-party data providers, spending credits and revealing business contact data (confirm the cost estimate first)"
  ]
}
```

## Modifications

None - copied verbatim (modified=false).

## Notes

- Network: the skill drives the user's connected data providers, browser and MCP tools; the skill
  itself calls no endpoint, so network is []. Domains named in the text are tool/docs references
  (github.com, crunchbase, builtwith...), not direct calls made by the skill - same treatment as
  `prospect` and `contact-actions`. No credential names; providers authenticate in the harness.
- Compliance guardrails are explicit and good: no bulk scraping, no CAPTCHA bypass, GDPR/CAN-SPAM/CASL/PECR awareness, no sensitive-trait targeting, no breached data, never auto-sends outreach.
- Writes only the lead sheet (chat or CSV in the working folder). Enrichment spends credits, hence
  the declared destructive action with a confirmation requirement.
- `github-prospects.js` and `tools/...` are referenced as if bundled but are not shipped here; the
  manual alternatives are described. Cosmetic gap, noted, no fix.

## Decision

**Prepared / awaiting maintainer sign-off.** No blocker-level finding.
