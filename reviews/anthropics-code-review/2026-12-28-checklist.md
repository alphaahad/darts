# Review checklist: `anthropics-code-review`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins (`engineering/skills/code-review`) @ `cda82fc853026cda5cfac488ea6d931cf5c89859`
- **Content SHA-256:** `58099edc5a6f8eb8f5801c5e0b46e71ee8c4b5e841020599ba570029e2fbd14a`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `CHANGES.md` | 7 | [x] |
| `LICENSE` | 212 | [x] |
| `SKILL.md` | 102 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 0
- **Suggested min class:** A
- **Notes:** Scanner had 0 findings but triage noted parent_refs=2 from `../../CONNECTORS.md` on line 9; removing line 9 and optional `~~` connector boilerplate makes it a clean standalone Class A skill.

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `cda82fc853026cda5cfac488ea6d931cf5c89859`, SPDX `Apache-2.0`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** `SKILL.md`: R9: removed R9 dangling ../../CONNECTORS.md link and unbundled connector boilerplate for standalone Class A use

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
