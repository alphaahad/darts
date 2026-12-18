# Review checklist: `brand-voice-enforcement`

- **Skill:** Brand Voice Enforcement (`brand-voice-enforcement`)
- **Source:** https://github.com/anthropics/knowledge-work-plugins - path `partner-built/brand-voice/skills/brand-voice-enforcement` @ `8c4d3998a134409430a7596fff7167de6260ed16` (retrieved 2026-12-18)
- **Licence:** Apache-2.0 (`LICENSE` in folder, copied verbatim); Apache-2.0, no NOTICE file present in the folder; copyright: none stated in the licence file (null)
- **Risk class:** A - instructions only; no bundled code, no network use in the skill itself
- **Verdict:** Prepared - awaiting sign-off (not approved by this pass)
- **Reviewer:** AI-assisted first pass (batch 007, cluster 6, 2026-12-18); human sign-off pending. Content read as untrusted data; nothing in the candidate was run, imported or installed.
- **Second review: not required for Class A (1 reviewer + scan).**
- **Sandbox:** N/A (Class A).
- **Files read in full:** 4 - LICENSE, references/before-after-examples.md, references/voice-constant-tone-flexes.md, SKILL.md

## Files read
| File | Read in full |
|---|---|
| `LICENSE` | read in full |
| `references/before-after-examples.md` | read in full |
| `references/voice-constant-tone-flexes.md` | read in full |
| `SKILL.md` | read in full |

## Automated scan
- Report: `reviews/brand-voice-enforcement/2026-12-18-scan.json` (scanner output copied at intake).
- hard_failures=0; findings=0; suggested_min_class=A; code_files=0.
- Domains: www.apache.org. `www.apache.org` appears only inside the Apache-2.0 licence text itself; it is not a runtime contact.

## Safety disposition (SAFETY.md sections 4-8)
- **A. Provenance and licence:** Pass - repo/path/commit pinned above; author Anthropic (https://github.com/anthropics); Apache-2.0 allows redistribution.
- **B. Instructions:** Pass - description matches behaviour; no override/hide/skip-safety (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5) and no hidden content (R6/R7; scan clean) found on full read.
- **C. Code:** N/A - no code files (scan code_files=0).
- **D. Dependencies:** N/A - none bundled.
- **E/F. Network, credentials, personal data:** none bundled or declared. network=[] is the skill's own contact set; any connector or web search named in the text is the host agent's separate capability.
- **G. System integrity:** no persistent changes, no privilege use, no changes to the agent's configuration, hooks, permissions or memory.
- **H. Behaviour:** N/A for Class A (no sandbox test required).
- **Regulated market:** Primary market is not regulated; any legal/financial terms the skill touches are flagged in-skill for professional review where relevant (checked on full read).
- Note: SKILL.md delegates optional long-form/high-stakes work to `agents/content-generation.md` and `agents/quality-assurance.md`, which are not included in this folder, and names slash commands for sibling brand-voice skills. These are inert references when used standalone (the core workflow uses guidelines from the working folder); flagged, no text changed.

## Category
- Proposed at harvest: `marketing/brand`
- Final primary: `marketing/brand` (proposed role confirmed against content and taxonomy/taxonomy.json); also: ['design/brand']
- Audience/level/task: ['professional'] / intermediate / ['write', 'check'] - checked against the content.

## Capabilities summary
Class A instructions only. executes_code=false; filesystem read=working-folder, write=none; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[].

## Modifications
- None. Copied verbatim from the downloaded folder (plus Darts `source.json`).

## Credit
- LICENSE copied verbatim; no NOTICE file in the original folder; copyright line: null (none filled in).
- Source link points to the exact pinned commit above.
- The original author has not reviewed or approved any Darts change.
