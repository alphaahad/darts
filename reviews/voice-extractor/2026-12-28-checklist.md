# Review checklist: `voice-extractor`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/brianrwagner/ai-marketing-skills (`voice-extractor`) @ `4925f84454348cb756d979d30239b0db967d239c`
- **Content SHA-256:** `5da423af2f2124b845667dc2861e3e1f69c888c76c6660f6d214dd52620c01ef`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `CHANGES.md` | 7 | [x] |
| `LICENSE` | 21 | [x] |
| `SKILL.md` | 241 | [x] |
| `VOICE-GUIDE-TEMPLATE.md` | 191 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 0
- **Suggested min class:** A
- **Notes:** Scanner had 0 findings; manual review of VOICE-GUIDE-TEMPLATE.md caught R24 self-promotional attribution lines inside the user output template (lines 191-194). SKILL.md line 241 is only skill-file metadata outside output templates.

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `4925f84454348cb756d979d30239b0db967d239c`, SPDX `MIT`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** `VOICE-GUIDE-TEMPLATE.md`: R24: removed promotional attribution footer from output template

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
