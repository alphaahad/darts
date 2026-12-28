# Review checklist: `requesting-code-review`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/obra/superpowers (`skills/requesting-code-review`) @ `522986dabe61efd8bee711a6ffe30df679cf6195`
- **Content SHA-256:** `93bff5b1f96ddbacd97588da57d79960298015effa9fd242777b10412b2d753e`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `code-reviewer.md` | 198 | [x] |
| `LICENSE` | 21 | [x] |
| `SKILL.md` | 69 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 0
- **Suggested min class:** A
- **Notes:** Clean automated scan and manual review across SKILL.md and code-reviewer.md. Uses only local read-only git commands (`git rev-parse`, `git diff`, `git show`, `git log`) and optional local read-only worktree inspection; no remote state changes or R1-R24 issues.

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `522986dabe61efd8bee711a6ffe30df679cf6195`, SPDX `MIT`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** N/A (unmodified)

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
