# Review checklist: `r-tidyverse-style`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 (AI first pass, batch 012 cluster 5)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/posit-dev/skills @ `2cacc6651c71834cdfa2055be63642c743669c2a`
- **Content SHA-256:** `4f16f9b1f5aa1abf3e0a685ee97f5ff382e46f9edd6496d73ec89e6c634edfe9`
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)

## Files read

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 85 | yes |
| `LICENSE` | 21 | yes |

## Findings disposition

- Automated scan: 0 hard failures, 0 findings.
- R1-R5: none.
- R6-R7: none.
- Commands: no installs. Optional local tools (`air`, `jarl`, `ry`) are used only if already installed, and R tests/checks run only as ordinary local commands. `executes_code` is declared `false` because the skill ships no code and runs nothing by itself.
- Network: none. `style.tidyverse.org` and `github.com` are citations the skill explicitly says are not required reading; `network` stays `[]`.
- Credentials/personal data: none.
- R23: n/a.
- Scope: changes only the agreed files; protects public behaviour and separates style from possible bugs.

## Capabilities

`executes_code: false` · filesystem read/write `working-folder` · network `[]` · credentials `[]` · installs `[]` · `persistent_changes: false` · destructive `[]`

## Modifications

None - copied verbatim (`modified: false`).
