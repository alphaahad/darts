# Review checklist: `coreyhaines31-programmatic-seo`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/coreyhaines31/marketingskills (`skills/programmatic-seo`) @ `52e78c716af775e50b80f72025413872aa0b09b5`
- **Content SHA-256:** `e79a36de54b422c4b4bf3c8e24914cc039c01f1f22dc15aaa02b921cc792ff79`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `CHANGES.md` | 8 | [x] |
| `evals/evals.json` | 107 | [x] |
| `LICENSE` | 21 | [x] |
| `references/implementation-platforms.md` | 40 | [x] |
| `references/playbooks.md` | 308 | [x] |
| `SKILL.md` | 242 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 0
- **Suggested min class:** A
- **Notes:** Zero scanner findings; manual review caught a commercial Verified Partner plug (Ploy ◆) in references/implementation-platforms.md and evals/evals.json (R24), easily fixed.

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `52e78c716af775e50b80f72025413872aa0b09b5`, SPDX `MIT`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** `references/implementation-platforms.md`: R24: removed commercial Verified Partner callout (Ploy); `evals/evals.json`: R24: removed partner-tool disclosure assertion

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
