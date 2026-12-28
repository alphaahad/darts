# Review checklist: `survey-design`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/phuryn/pm-skills (`pm-market-research/skills/survey-design`) @ `9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef`
- **Content SHA-256:** `98be61848eb06b9fd983f6f967dcf1e11a7aca0e077ea439de73add6914a21ff`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `CHANGES.md` | 7 | [x] |
| `LICENSE` | 21 | [x] |
| `SKILL.md` | 94 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 0
- **Suggested min class:** A
- **Notes:** scan_skill.py: 2 files, 0 code, 0 hits, 0 hard; domains: askone.org, www.productcompass.pm. MIT (Pawel Huryn). High-quality Class A skill once R24 product-default/UTM pitch and newsletter links are removed.

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef`, SPDX `MIT`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** `SKILL.md`: R24: removed R24 author-product default pitch and UTM link; removed R24 promotional Further Reading / external author links

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
