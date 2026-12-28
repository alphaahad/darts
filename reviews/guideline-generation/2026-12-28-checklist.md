# Review checklist: `guideline-generation`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins (`partner-built/brand-voice/skills/guideline-generation`) @ `cda82fc853026cda5cfac488ea6d931cf5c89859`
- **Content SHA-256:** `96efab57a2258b42b5d6d7d4c2ef4f77e5c17cd5ef528acc392d616d3ba04cf3`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `CHANGES.md` | 7 | [x] |
| `LICENSE` | 212 | [x] |
| `references/confidence-scoring.md` | 128 | [x] |
| `references/guideline-template.md` | 241 | [x] |
| `SKILL.md` | 140 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 0
- **Suggested min class:** A
- **Notes:** Zero scanner findings (only apache.org in LICENSE). Manual review found `.claude/` save/read paths (R14) and a dangling reference to unbundled `agents/quality-assurance.md` (R9); both are minimal, cleanly fixable under Apache-2.0. References template and confidence-scoring files are completely clean.

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `cda82fc853026cda5cfac488ea6d931cf5c89859`, SPDX `Apache-2.0`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** `SKILL.md`: R14/R9: changed R14 .claude/ save path to working-folder brand-voice-guidelines.md with confirmation and removed R9 unbundled plugin agent references

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
