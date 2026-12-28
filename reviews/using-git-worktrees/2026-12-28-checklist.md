# Review checklist: `using-git-worktrees`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/obra/superpowers (`skills/using-git-worktrees`) @ `522986dabe61efd8bee711a6ffe30df679cf6195`
- **Content SHA-256:** `fe1baeb58f064fb39e8a9ddf2fe8b0d52ae9320d0dc6382b6c82ff2ea5a6019c`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `CHANGES.md` | 7 | [x] |
| `LICENSE` | 21 | [x] |
| `SKILL.md` | 192 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 0
- **Suggested min class:** A
- **Notes:** Scanner flagged 2 R11 hits in SKILL.md lines 130 (npm install) and 136 (pip install -r requirements.txt); both are fixable by requiring user confirmation and preferring lockfile-pinned commands.

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `522986dabe61efd8bee711a6ffe30df679cf6195`, SPDX `MIT`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** `SKILL.md`: R11: require user confirmation and prefer lockfile-pinned installs in Step 2

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
