# Review checklist: `provider-resources`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/hashicorp/agent-skills (`plugins/terraform/skills/provider-resources`) @ `5e30fa5c867ba6777c37e4206babfd08049c396f`
- **Content SHA-256:** `3bda101960dd0759b9a4c9b7daa1c27943d2fda67796ce0c84f0c201bef2f0d1`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 373 | [x] |
| `references/design-principles.md` | 104 | [x] |
| `references/retries-and-waiters.md` | 153 | [x] |
| `SKILL.md` | 521 | [x] |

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
