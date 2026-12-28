# Review checklist: `anthropics-incident-response`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins (`engineering/skills/incident-response`) @ `cda82fc853026cda5cfac488ea6d931cf5c89859`
- **Content SHA-256:** `ae15b23610e17884dee3ee82c4f47ef1ddf2a3cdb5047fdc482d87053f574f63`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `CHANGES.md` | 7 | [x] |
| `LICENSE` | 212 | [x] |
| `SKILL.md` | 146 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 0
- **Suggested min class:** A
- **Notes:** Scanner reported 0 findings, triage flagged parent_refs=2 from ../../CONNECTORS.md on line 9; manual read also identified optional connector write actions on lines 140-153.

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `cda82fc853026cda5cfac488ea6d931cf5c89859`, SPDX `Apache-2.0`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** `SKILL.md`: R9/R21: removed R9 dangling ../../CONNECTORS.md link and R21 unconfirmed remote-connector paging/chat section

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
