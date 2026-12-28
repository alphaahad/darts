# Review checklist: `startup-canvas`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/phuryn/pm-skills (`pm-product-strategy/skills/startup-canvas`) @ `9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef`
- **Content SHA-256:** `303ed11d16186bac9f06424340833fd7324a4ba8e9ff9dc5163f6745f549ab50`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `CHANGES.md` | 7 | [x] |
| `LICENSE` | 21 | [x] |
| `SKILL.md` | 126 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 0
- **Suggested min class:** A
- **Notes:** scan_skill.py: 2 files, 0 code, 0 hits, 0 hard; domains: docs.google.com, www.productcompass.pm. MIT (Pawel Huryn). Clean Class A core after removing author promotion/external links.

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef`, SPDX `MIT`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** `SKILL.md`: R24: removed R24 promotional Further Reading / external author links

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
