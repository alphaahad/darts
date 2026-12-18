# Review checklist: `version-chaos-untangler`

- **Skill:** Version Chaos Untangler (`version-chaos-untangler`)
- **Source:** https://github.com/mohitagw15856/pm-claude-skills - path `skills/version-chaos-untangler` @ `fde8f72d31074d351e18219c01d1b7ff59ed7878` (retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE` in folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** A - instructions only; no bundled code, no network use in the skill itself
- **Verdict:** Prepared - awaiting sign-off (not approved by this pass)
- **Reviewer:** AI-assisted first pass (batch 007, cluster 6, 2026-12-18); human sign-off pending. Content read as untrusted data; nothing in the candidate was run, imported or installed.
- **Second review: not required for Class A (1 reviewer + scan).**
- **Sandbox:** N/A (Class A).
- **Files read in full:** 2 - LICENSE, SKILL.md

## Files read
| File | Read in full |
|---|---|
| `LICENSE` | read in full |
| `SKILL.md` | read in full |

## Automated scan
- Report: `reviews/version-chaos-untangler/2026-12-18-scan.json` (scanner output copied at intake).
- hard_failures=0; findings=0; suggested_min_class=A; code_files=0.
- Domains: mohitagw15856.github.io. `mohitagw15856.github.io` is only the author's promotional footer link in SKILL.md (removed in the hosted copy); it is not a runtime contact.

## Safety disposition (SAFETY.md sections 4-8)
- **A. Provenance and licence:** Pass - repo/path/commit pinned above; author Mohit Aggarwal (https://github.com/mohitagw15856); MIT allows redistribution and, where applied, modification.
- **B. Instructions:** Pass - description matches behaviour; no override/hide/skip-safety (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5) and no hidden content (R6/R7; scan clean) found on full read.
- **C. Code:** N/A - no code files (scan code_files=0).
- **D. Dependencies:** N/A - none bundled.
- **E/F. Network, credentials, personal data:** none bundled or declared. network=[] is the skill's own contact set; any connector or web search named in the text is the host agent's separate capability.
- **G. System integrity:** no persistent changes, no privilege use, no changes to the agent's configuration, hooks, permissions or memory.
- **H. Behaviour:** N/A for Class A (no sandbox test required).
- **Regulated market:** Primary market is not regulated; any legal/financial terms the skill touches are flagged in-skill for professional review where relevant (checked on full read).
- Note: Rule 4 was tightened to require explicit confirmation from the document owner before deleting or replacing any copy (SAFETY.md R16).

## Category
- Proposed at harvest: `media/editing`
- Final primary: `everyday/organising` (corrected - proposed role did not fit the content); also: ['business/operations']
- Audience/level/task: ['everyone', 'professional'] / intermediate / ['organise', 'check'] - checked against the content.

## Capabilities summary
Class A instructions only. executes_code=false; filesystem read=working-folder, write=working-folder; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=["delete or replace non-canonical document copies (document-owner confirmation required first)"].

## Modifications
- Removed the closing 'Run this skill in your browser' promotional link (SAFETY.md R24: promotion the user did not ask for).
- Removed a reference to a sibling `filename-convention` skill outside this folder, which is not included here.
- Rule 4 now requires explicit confirmation from the document owner before deleting or replacing any copy (SAFETY.md R16: destructive actions need explicit user confirmation).

## Credit
- LICENSE copied verbatim; no NOTICE file in the original folder; copyright line: Copyright (c) 2026 Mohit Aggarwal.
- Source link points to the exact pinned commit above.
- The original author has not reviewed or approved any Darts change.
