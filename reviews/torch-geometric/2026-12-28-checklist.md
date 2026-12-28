# Review checklist: `torch-geometric`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/K-Dense-AI/scientific-agent-skills (`skills/torch-geometric`) @ `cf1d86a151032053f89089b79f24642240b754cb`
- **Content SHA-256:** `9ea20d48c8ee0294d9cba98425bffbaf82fab0533d5e849272a7e1cccbb7cdee`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `CHANGES.md` | 7 | [x] |
| `LICENSE.md` | 21 | [x] |
| `references/custom_datasets.md` | 219 | [x] |
| `references/explainability.md` | 227 | [x] |
| `references/heterogeneous.md` | 255 | [x] |
| `references/link_prediction.md` | 218 | [x] |
| `references/message_passing.md` | 127 | [x] |
| `references/review.md` | 47 | [x] |
| `references/scaling.md` | 265 | [x] |
| `SKILL.md` | 473 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 4
- **Suggested min class:** A
- **Notes:** All 4 scanner R11 hits (SKILL.md lines 22, 23, 30 and references/explainability.md line 140) are pinned to exact versions (`torch==2.14.1`, `torch-geometric==2.8.0.post1`, `pyg-lib==0.9.0+pt214`, `captum==0.9.0`) and are illustrative local user setup commands (false positives). Manual review caught R24 auto-citation + arXiv fetch in SKILL.md lines 472-487 (fixable under MIT). Other external URLs in references/review.md document upstream PyG dataset contracts only.

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `cf1d86a151032053f89089b79f24642240b754cb`, SPDX `MIT`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** `SKILL.md`: R24/R12: removed R24/R12 unrequested citation-insertion and arXiv-fetch section

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
