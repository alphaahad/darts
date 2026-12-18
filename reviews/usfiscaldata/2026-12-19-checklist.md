# Review checklist: `usfiscaldata`

- **Reviewer:** OpenCode subagent (AI first pass), for maintainer sign-off
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/K-Dense-AI/scientific-agent-skills @ `157fc7be3a4b6784821be0b58fa19d69b26990e0` (path `skills/usfiscaldata`)
- **Content SHA-256:** `1db6b9ec42f2e3fb5e585bbae5ba3575287c8c7beb0b868db17d8aec58386186` (of the prepared folder; the scan copy in this folder holds the intake hash)
- **Risk class:** C
- **AI-assisted first pass:** yes (tool: OpenCode / SubQ Savant)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Verdict

**Prepared** - awaiting maintainer sign-off.

## Files read

All 10 files read in full: LICENSE.md, references/api-basics.md, references/datasets-debt.md, references/datasets-fiscal.md, references/datasets-interest-rates.md, references/datasets-securities.md, references/examples.md, references/parameters.md, references/response-format.md, SKILL.md.

## Automated scan

Scan copy: `2026-12-19-scan.json`. Hard failures: 0.
- R11 (not hard): `uv pip install requests pandas` was unpinned. Disposition: fixed by pinning
  `requests==2.34.2 pandas==3.1.2`; recorded in CHANGES.md.

## Safety

### A. Provenance and licence
- Source URL, exact commit and retrieval date recorded: **Pass**
- Author identified and credited: **Pass** (K-Dense Inc.)
- Licence identified (SPDX) and allows redistribution: **Pass** (MIT, `LICENSE.md`)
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
- Bundled code: none - instructions and documentation only; the Python examples are written by the agent.

### D. Dependencies
- Dependencies: `requests==2.34.2` and `pandas==3.1.2`, pinned in the example install; nothing is bundled.

### E. Network
- Network: api.fiscaldata.treasury.gov only (the skill's stated data source), HTTPS,
  no telemetry, no credentials.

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
- Modifications in CHANGES.md, notices in changed files: **Pass**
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
    "write": "working-folder"
  },
  "network": [
    "api.fiscaldata.treasury.gov"
  ],
  "credentials": [],
  "installs_packages": [
    "pandas==3.1.2",
    "requests==2.34.2"
  ],
  "persistent_changes": false,
  "destructive_actions": []
}
```

## Modifications

Modified (see `CHANGES.md`): Pinned the example install to `requests==2.34.2 pandas==3.1.2`.

## Notes

- Only US Treasury data is requested, over HTTPS, with no key or credential. The Python examples are read-only GETs; saving query, timestamp and raw response to the working folder is the only write.
- The optional citation section points at arxiv.org for metadata of the upstream paper; it is a documentation nicety, not part of the skill's task, and is not declared as a network target.
- The R example is labelled illustrative upstream and the R runtime was not exercised.

## Decision

**Prepared / awaiting maintainer sign-off.** No blocker-level finding.
