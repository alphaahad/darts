# Review checklist: `block-deal-monitor`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 20)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/yuping322/finskills @ `dcce68f4bfae8f8f41af61383b7ea0fb2d63a2a5` (path `China-market/block-deal-monitor`)
- **Content SHA-256:** `2124497090549131b8675d094b75be403272d240f0918141305dfa7dc3e721c1`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 201 lines | yes |
| `LICENSE.txt` | 14 lines | yes |
| `references/data-queries.md` | 67 lines | yes |
| `references/methodology.md` | 293 lines | yes |
| `references/output-template.md` | 33 lines | yes |
| `SKILL.md` | 49 lines | yes |

## Automated scan

Scanner: 0 hard failures, 1 soft hits.
- `R11` shell-pattern at `references/data-queries.md:15`: package install (check pinning): python -m pip install -r ../findata-toolkit-cn/requirements.txt

## Findings disposition

R11 soft hit at `references/data-queries.md:15` (`python -m pip install -r ../findata-toolkit-cn/requirements.txt`, an unpinned install from a sibling folder that is not part of this skill) - fixed. `SKILL.md` step 2 and `references/data-queries.md` told the agent to activate a sibling `.venv` and run `../findata-toolkit-cn/scripts/views_runner.py` (outside the skill folder, R9/R11); replaced with asking the user for the data, keeping the field specification (same fix as the approved sibling `concept-board-analyzer`). The optional XUEQIU_TOKEN note now says the user supplies it in the session and it is never written to disk. R23 (finance, regulated): the original said the output is information/education only but did not tell the agent to point to a professional - added a line to consult a licensed investment adviser. The methodology quotes back-test win rates (2020-2023) that cannot be verified here; they are presented as the author's back-test, with a limitations section, and the output template carries a risk disclaimer. Sibling skills it suggests (`$liquidity-impact-estimator`, `$fund-flow-monitor`, ...) are not part of this folder. Copyright notice from `LICENSE.txt` (FinoGeeks Technology Ltd); repo-root `LICENSE` is the Apache-2.0 text.

## Capabilities

Instructions only - reads block-trade data the user supplies in the working folder; no bundled code, no network, no credentials, no installs, no persistent changes, no destructive actions.

## Modifications

`SKILL.md`, `references/data-queries.md`: removed the external-toolkit install/run instructions and added the licensed-adviser line (R11, R9, R23). Recorded in `CHANGES.md`; notices at the top of both files.
