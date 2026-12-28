# Review checklist: `researchers-primary-source`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/bitwize-music-studio/claude-ai-music-skills (`skills/researchers-primary-source`) @ `f43666fb5885981e3a6bda3f40c59d3295124cea`
- **Content SHA-256:** `8df439c8cc0112ae26d84a6aec7fa522cb8c6350d173fc72315ab4bba1b605bf`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `CHANGES.md` | 7 | [x] |
| `DIRECT_SOURCES.md` | 251 | [x] |
| `LICENSE` | 116 | [x] |
| `SKILL.md` | 412 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 0
- **Suggested min class:** A
- **Notes:** No scanner findings; read-only built-in WebSearch/WebFetch stays Class A per SAFETY.md §4. Manual review confirmed journalistic ethical boundaries (no impersonation or unauthorized access) and flagged dangling external plugin path references (R9).

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `f43666fb5885981e3a6bda3f40c59d3295124cea`, SPDX `CC0-1.0`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** `SKILL.md`: removed R9 dangling parent-folder and external plugin path references

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
