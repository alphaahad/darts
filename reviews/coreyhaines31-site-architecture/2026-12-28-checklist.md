# Review checklist: `coreyhaines31-site-architecture`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/coreyhaines31/marketingskills (`skills/site-architecture`) @ `52e78c716af775e50b80f72025413872aa0b09b5`
- **Content SHA-256:** `bf71a34c59adedcb8081909bb2d864e4d2c7ac9f213c3d7a1c73e6b9e7cbb441`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `CHANGES.md` | 8 | [x] |
| `evals/evals.json` | 112 | [x] |
| `LICENSE` | 21 | [x] |
| `references/mermaid-templates.md` | 216 | [x] |
| `references/navigation-patterns.md` | 305 | [x] |
| `references/platforms-and-migration.md` | 87 | [x] |
| `references/site-type-templates.md` | 293 | [x] |
| `SKILL.md` | 359 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 0
- **Suggested min class:** A
- **Notes:** Zero scanner findings; manual review caught commercial Verified Partner promotion (Ploy ◆) in references/platforms-and-migration.md and evals/evals.json (R24), easily fixed.

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `52e78c716af775e50b80f72025413872aa0b09b5`, SPDX `MIT`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** `references/platforms-and-migration.md`: R24: removed commercial Verified Partner callout (Ploy); `evals/evals.json`: R24: removed partner-tool disclosure assertion

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
