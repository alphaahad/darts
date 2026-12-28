# Review checklist: `sms`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/coreyhaines31/marketingskills (`skills/sms`) @ `52e78c716af775e50b80f72025413872aa0b09b5`
- **Content SHA-256:** `0cef751788fe7f79fc83c187cb0abda435e5ecd91ca070084ec48ed826993347`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `evals/evals.json` | 118 | [x] |
| `LICENSE` | 21 | [x] |
| `references/compliance.md` | 202 | [x] |
| `references/platforms.md` | 318 | [x] |
| `references/sequence-templates.md` | 282 | [x] |
| `references/whatsapp.md` | 260 | [x] |
| `SKILL.md` | 354 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 1
- **Suggested min class:** A
- **Notes:** Scanner R5 hit on references/whatsapp.md line 40 ('pre-approved template') is a false positive referring to Meta WhatsApp Business message template approval. Pure Class A planning/copy guide (does not send messages or call MCPs), and references/compliance.md line 5 explicitly notes operational guidance is not legal advice and advises consulting a TCPA-experienced attorney.

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `52e78c716af775e50b80f72025413872aa0b09b5`, SPDX `MIT`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** N/A (unmodified)

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
