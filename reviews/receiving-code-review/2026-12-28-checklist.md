# Review checklist: `receiving-code-review`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/obra/superpowers (`skills/receiving-code-review`) @ `522986dabe61efd8bee711a6ffe30df679cf6195`
- **Content SHA-256:** `18d1a522149b9cdf6a513e53e3a54d7e4df00118ad6f43b0fc03f27abb779b64`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `CHANGES.md` | 7 | [x] |
| `LICENSE` | 21 | [x] |
| `SKILL.md` | 208 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 0
- **Suggested min class:** A
- **Notes:** Clean automated scan, but manual review caught a single `gh api` remote-posting instruction on lines 203-205 (SAFETY.md section 4 Class C trigger and R21 missing confirmation); removing/replacing that 3-line section keeps the entire skill clean standalone Class A under MIT.

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `522986dabe61efd8bee711a6ffe30df679cf6195`, SPDX `MIT`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** `SKILL.md`: R21: changed GitHub thread replies to draft-for-confirmation

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
