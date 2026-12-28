# Review checklist: `marketing-council`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/coreyhaines31/marketingskills (`skills/marketing-council`) @ `52e78c716af775e50b80f72025413872aa0b09b5`
- **Content SHA-256:** `4aed4dd526cb4f97679395f47d9e94032a3537d990f8141935a5da6976d8e17b`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `evals/evals.json` | 70 | [x] |
| `LICENSE` | 21 | [x] |
| `references/advisor-template.md` | 51 | [x] |
| `references/advisors/alex-hormozi.md` | 43 | [x] |
| `references/advisors/ann-handley.md` | 43 | [x] |
| `references/advisors/april-dunford.md` | 41 | [x] |
| `references/advisors/byron-sharp.md` | 43 | [x] |
| `references/advisors/claude-hopkins.md` | 42 | [x] |
| `references/advisors/david-ogilvy.md` | 42 | [x] |
| `references/advisors/eugene-schwartz.md` | 42 | [x] |
| `references/advisors/gary-halbert.md` | 43 | [x] |
| `references/advisors/gary-vaynerchuk.md` | 43 | [x] |
| `references/advisors/rory-sutherland.md` | 42 | [x] |
| `references/advisors/russell-brunson.md` | 43 | [x] |
| `references/advisors/seth-godin.md` | 43 | [x] |
| `SKILL.md` | 161 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 0
- **Suggested min class:** A
- **Notes:** 0 scanner findings; all 15 files read in full. Explicitly labels output as simulation with strict anti-fabrication rules; optional live research pass uses read-only built-in web search (Class A per SAFETY.md §4); optional user-requested custom advisors save inside project working folder (.agents/advisors/).

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `52e78c716af775e50b80f72025413872aa0b09b5`, SPDX `MIT`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** N/A (unmodified)

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
