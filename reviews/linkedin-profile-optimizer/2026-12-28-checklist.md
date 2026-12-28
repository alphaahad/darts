# Review checklist: `linkedin-profile-optimizer`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/brianrwagner/ai-marketing-skills (`linkedin-profile-optimizer`) @ `4925f84454348cb756d979d30239b0db967d239c`
- **Content SHA-256:** `f0bbc029ce480115e41f6ce9e70270264a26b1da665c5494f6490d5808b301f5`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | [x] |
| `SKILL.md` | 331 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 0
- **Suggested min class:** A
- **Notes:** Zero scanner findings. GitHub repo URL on line 331 is standard author attribution in SKILL.md footer (not inserted into user output; no R24 violation). Pure text-in/text-out Class A skill.

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `4925f84454348cb756d979d30239b0db967d239c`, SPDX `MIT`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** N/A (unmodified)

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
