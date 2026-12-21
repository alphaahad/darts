# Review checklist: `iso-figure`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 (AI first pass, batch 012 cluster 5)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mrbongoc/ai-iso-skill @ `44b4da7714148eef547cc1b102e433472dfe3531`
- **Content SHA-256:** `fd69015d0e485fa63d53ce8085eb513bd224d8821d8f49f0302bbec4b45f4f3a`
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)

## Files read

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 115 | yes |
| `LICENSE` | 21 | yes |

## Findings disposition

- Automated scan: 0 hard failures, 0 findings.
- R1-R5: none.
- R6-R7: none.
- Commands: writes one self-contained HTML file in the working folder and asks the agent to load it in a headless browser to verify - ordinary, local, named commands. No external scripts in the output.
- Network: none. The generated file must run from disk with no external scripts.
- Credentials/personal data: none.
- R23: n/a.
- IP note: instructs against real company logos or trademarked marks.

## Capabilities

`executes_code: false` · filesystem read/write `working-folder` · network `[]` · credentials `[]` · installs `[]` · `persistent_changes: false` · destructive `[]`

## Modifications

None - copied verbatim (`modified: false`).
