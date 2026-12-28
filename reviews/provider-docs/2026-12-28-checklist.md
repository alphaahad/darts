# Review checklist: `provider-docs`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/hashicorp/agent-skills (`plugins/terraform/skills/provider-docs`) @ `5e30fa5c867ba6777c37e4206babfd08049c396f`
- **Content SHA-256:** `a845e11e21de4f27ded9f7ea24de09f257155a35a85137c6639af9eb87420980`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `agents/openai.yaml` | 7 | [x] |
| `LICENSE` | 373 | [x] |
| `references/hashicorp-provider-docs.md` | 144 | [x] |
| `SKILL.md` | 72 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 0
- **Suggested min class:** A
- **Notes:** Zero scanner findings; clean Class A instructions. go generate and go run tfplugindocs resolve via the user repo's go.mod without unpinned downloads. MPL-2.0 weak-copyleft licence (requires copyleft label at intake).

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `5e30fa5c867ba6777c37e4206babfd08049c396f`, SPDX `MPL-2.0`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** N/A (unmodified)

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
