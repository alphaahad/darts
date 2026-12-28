# Review checklist: `meeting-prep`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/brianrwagner/ai-marketing-skills (`meeting-prep`) @ `4925f84454348cb756d979d30239b0db967d239c`
- **Content SHA-256:** `3153df4b20a6cc05ae0083eff36840940f31d96a9ec708ee9ea8f1f674bc532f`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | [x] |
| `references/brief-template.md` | 40 | [x] |
| `references/meeting-types.md` | 76 | [x] |
| `references/question-banks.md` | 70 | [x] |
| `SKILL.md` | 166 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 0
- **Suggested min class:** A
- **Notes:** Zero scanner findings; uses ordinary local read-only grep/find commands on local markdown notes, writes brief into working folder, requires no external APIs (optional read-only web research in deep mode stays Class A).

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `4925f84454348cb756d979d30239b0db967d239c`, SPDX `MIT`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** N/A (unmodified)

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
