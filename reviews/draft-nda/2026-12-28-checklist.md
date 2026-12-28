# Review checklist: `draft-nda`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/phuryn/pm-skills (`pm-toolkit/skills/draft-nda`) @ `9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef`
- **Content SHA-256:** `e89cd0a81dd996df5ce6465fbfcb220563d99dd4e94a8fb14191b1acc9e558c9`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | [x] |
| `SKILL.md` | 160 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 0
- **Suggested min class:** A
- **Notes:** 0 scanner findings; regulated legal skill verified R23 compliant: explicitly states informational-only / not legal advice (lines 12-13, 155), instructs marking high-risk clauses with [LEGAL REVIEW REQUIRED] (lines 50-51, 89, 99, 107, 112), and requires attorney review before signing (lines 144-160).

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef`, SPDX `MIT`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. Pass (verified R23 boundary wording present).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** N/A (unmodified)

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
