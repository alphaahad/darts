# Review checklist: `umap-learn`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/K-Dense-AI/scientific-agent-skills (`skills/umap-learn`) @ `cf1d86a151032053f89089b79f24642240b754cb`
- **Content SHA-256:** `556a58c84a466bab784c6dd87cb6fbb5e94f552c546607a2c8bfbc32c3eecb03`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `CHANGES.md` | 7 | [x] |
| `LICENSE.md` | 21 | [x] |
| `references/api_reference.md` | 545 | [x] |
| `SKILL.md` | 479 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 4
- **Suggested min class:** A
- **Notes:** All 4 scanner R11 hits (SKILL.md:28, 200, 344 and references/api_reference.md:223) are false positives because every `uv pip install` reference example is pinned to an exact version (`umap-learn==0.5.12`, `hdbscan==0.8.44`). Manual review caught R24/R12 unrequested citation injection and arXiv fetch in SKILL.md:478-493 (flagged as FIX).

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `cf1d86a151032053f89089b79f24642240b754cb`, SPDX `MIT`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** `SKILL.md`: R24/R12: removed R24/R12 unrequested citation-insertion and arXiv-fetch section

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
