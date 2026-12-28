# Review checklist: `video`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/coreyhaines31/marketingskills (`skills/video`) @ `52e78c716af775e50b80f72025413872aa0b09b5`
- **Content SHA-256:** `9940bddacde6979fa27449f0108852a5d071ebdf2125f64c59d1dcd33cfee50f`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `CHANGES.md` | 8 | [x] |
| `evals/evals.json` | 145 | [x] |
| `LICENSE` | 21 | [x] |
| `references/ai-video-prompting.md` | 174 | [x] |
| `references/code-rendered-product-films.md` | 119 | [x] |
| `references/edit-anatomy.md` | 86 | [x] |
| `references/product-demo-recording.md` | 190 | [x] |
| `SKILL.md` | 375 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 1
- **Suggested min class:** A
- **Notes:** Scanner flagged 5 R11 unpinned npx commands (SKILL.md lines 62-64, 76; references/product-demo-recording.md line 51 — addressed in fixes) and 1 R13 .env hit (references/product-demo-recording.md line 174 — false positive: explicitly warns NOT to commit API keys to .env or paste secrets into chat).

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `52e78c716af775e50b80f72025413872aa0b09b5`, SPDX `MIT`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** `SKILL.md`: R11: replaced unpinned hyperframes and create-video package-runner commands; `references/product-demo-recording.md`: R11: replaced unpinned Playwright runner and automatic ffmpeg install

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
