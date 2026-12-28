# Review checklist: `create-cowork-plugin`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins (`cowork-plugin-management/skills/create-cowork-plugin`) @ `cda82fc853026cda5cfac488ea6d931cf5c89859`
- **Content SHA-256:** `063c021917eec806cce36bbe3f3d542c0e366a9786a342d6442aeaeb07915629`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 212 | [x] |
| `references/component-schemas.md` | 396 | [x] |
| `references/example-plugins.md` | 352 | [x] |
| `SKILL.md` | 270 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 9
- **Suggested min class:** A
- **Notes:** All 9 R14 scanner findings on .mcp.json are false positives: they document schema and example files inside a newly scaffolded plugin directory packaged as a .plugin zip, not edits to the host agent's configuration. Listed domains are illustrative JSON examples.

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `cda82fc853026cda5cfac488ea6d931cf5c89859`, SPDX `Apache-2.0`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** N/A (unmodified)

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
