# Review checklist: `bitflow-hodlmm-zest-yield-loop`

- **Skill:** Bitflow HODLMM-Zest Yield Loop (`bitflow-hodlmm-zest-yield-loop`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/aibtcdev/skills @ `d2007786b0d6b2b01e59bf32451f5a1cd2c240f3` (path `bitflow-hodlmm-zest-yield-loop`, retrieved 2026-12-19)
- **Licence:** none found
- **Risk class:** C (Bundled TypeScript, 1231 code lines, plus networked fund-moving operations)
- **Verdict:** Dropped - no licence

## Reason

No licence file in the skill folder, and the repository root has no licence either (GitHub's licence API returns 404). With no licence all rights are reserved (CREDITS.md §2): the skill may be linked to but not hosted or redistributed. Nothing was copied into `skills/`.

## Files read in full

| File | Size | Read |
|---|---|---|
| `AGENT.md` | 2765 bytes | yes |
| `SKILL.md` | 7292 bytes | yes |
| `package.json` | 332 bytes | yes |
| `bitflow-hodlmm-zest-yield-loop.ts` | 54192 bytes (1231 lines) | yes |

## Automated scan

- Hard failures: 0; findings: 1 soft (R11, `npx` mention in package.json description). Domains: aibtc.com, api.mainnet.hiro.so, bff.bitflowapis.finance, github.com.

## Notes

Even with a licence this would need the full Class C review: the controller spawns sibling primitive CLIs with `bun`, fetches Hiro and Bitflow APIs, writes checkpoints under `~/.aibtc/state/...`, and can move sBTC on mainnet behind `--confirm=ROUTE` plus per-leg confirmation. It has explicit guardrails (no blind retry, txid verified on Hiro before a leg is confirmed, no borrow/leverage). The missing licence is the blocking issue.
