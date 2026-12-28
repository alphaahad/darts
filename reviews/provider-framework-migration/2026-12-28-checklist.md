# Review checklist: `provider-framework-migration`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/hashicorp/agent-skills (`plugins/terraform/skills/provider-framework-migration`) @ `5e30fa5c867ba6777c37e4206babfd08049c396f`
- **Content SHA-256:** `c226b2ce4f08062a95a04c6674f5cb64adf555787095060e24561d2b47524e6a`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 373 | [x] |
| `references/schema-mapping.md` | 102 | [x] |
| `SKILL.md` | 204 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 0
- **Suggested min class:** A
- **Notes:** Clean scan; no findings. MPL-2.0 licence allows hosting under CREDITS.md section 2 (weak copyleft). Go code snippets are reference examples for the user's own Terraform provider.

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `5e30fa5c867ba6777c37e4206babfd08049c396f`, SPDX `MPL-2.0`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** N/A (unmodified)

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
