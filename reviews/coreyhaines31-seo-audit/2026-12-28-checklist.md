# Review checklist: `coreyhaines31-seo-audit`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/coreyhaines31/marketingskills (`skills/seo-audit`) @ `52e78c716af775e50b80f72025413872aa0b09b5`
- **Content SHA-256:** `a8d5976ddcdc1be81f2022637eb53bbabf903dd3055d0333073f1002defed2ee`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `CHANGES.md` | 7 | [x] |
| `evals/evals.json` | 204 | [x] |
| `LICENSE` | 21 | [x] |
| `references/ai-writing-detection.md` | 200 | [x] |
| `references/international-seo.md` | 312 | [x] |
| `references/local-seo-pages-and-measurement.md` | 39 | [x] |
| `references/local-seo-profile-and-citations.md` | 41 | [x] |
| `references/local-seo.md` | 86 | [x] |
| `references/on-page-and-content.md` | 154 | [x] |
| `references/rankings-push.md` | 64 | [x] |
| `references/technical-seo.md` | 108 | [x] |
| `references/title-tags.md` | 89 | [x] |
| `SKILL.md` | 219 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 0
- **Suggested min class:** A
- **Notes:** Scanner flagged R11 on references/technical-seo.md:79 for unpinned `npx -y lighthouse` (confirmed real R11 fix). SKILL.md explicitly treats fetched pages as untrusted data (anti-injection) and discloses maintainer affiliation for Magister (R24 compliant).

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `52e78c716af775e50b80f72025413872aa0b09b5`, SPDX `MIT`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** `references/technical-seo.md`: R11: replaced unpinned package-runner invocation with local pinned Lighthouse CLI

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
