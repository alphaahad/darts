# Review checklist: `lead-magnets`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/coreyhaines31/marketingskills (`skills/lead-magnets`) @ `52e78c716af775e50b80f72025413872aa0b09b5`
- **Content SHA-256:** `ab36f2b2e766f2b0e401af9745467b72554d9ce45ba808ce901cdecbdb021eaf`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `evals/evals.json` | 105 | [x] |
| `LICENSE` | 21 | [x] |
| `references/benchmarks.md` | 129 | [x] |
| `references/content-to-skill-corpus-design.md` | 89 | [x] |
| `references/content-to-skill-release.md` | 71 | [x] |
| `references/content-to-skill.md` | 109 | [x] |
| `references/format-guide.md` | 196 | [x] |
| `SKILL.md` | 311 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 0
- **Suggested min class:** A
- **Notes:** No scanner findings; all 7 files read in full. Clean standalone Class A skill with explicit prompt-injection defense and rights-check guidance in content-to-skill references.

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `52e78c716af775e50b80f72025413872aa0b09b5`, SPDX `MIT`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** N/A (unmodified)

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
