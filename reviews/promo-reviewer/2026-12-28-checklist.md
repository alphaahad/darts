# Review checklist: `promo-reviewer`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/bitwize-music-studio/claude-ai-music-skills (`skills/promo-reviewer`) @ `f43666fb5885981e3a6bda3f40c59d3295124cea`
- **Content SHA-256:** `d21e98b88a31abb40626c48f1ad532786b0b67d5e035deb2a45a7d4389ca5b03`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 116 | [x] |
| `platform-rules.md` | 191 | [x] |
| `SKILL.md` | 315 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 1
- **Suggested min class:** A
- **Notes:** False positive on SKILL.md:309 (`R3 injection-phrase`: 'Never auto-approve — every post gets user review'); this instruction explicitly prohibits auto-approval and enforces human review before editing local promo files. No network or social publishing occurs.

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `f43666fb5885981e3a6bda3f40c59d3295124cea`, SPDX `CC0-1.0`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** N/A (unmodified)

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
