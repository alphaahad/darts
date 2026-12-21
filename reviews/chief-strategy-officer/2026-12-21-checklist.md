# Review checklist: `chief-strategy-officer`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 20)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/cbrock84/headcount @ `c2566d47fdf7392ca24cc7fb4aee4a7197a0d0e8` (path `plugins/corporate-strategy/skills/chief-strategy-officer`)
- **Content SHA-256:** `44e759b122c904d0152f13983d626fc40684325e2a38fe2732b970d8d8dd42a6`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `references/departments.md` | 116 lines | yes |
| `references/sources.md` | 25 lines | yes |
| `SKILL.md` | 121 lines | yes |

## Automated scan

Scanner: 0 hard failures, 0 hits.

## Findings disposition

No scanner findings. Instructions only: a strategy role with a remit, tests, failure modes and a return contract. The generated `Company context` block reads an optional `.headcount/company.md` profile in the working folder. `references/departments.md` lists other Headcount departments with install commands (`/plugin install ...`) and a link to the author's plugin page - these are hand-off pointers the agent names when a question belongs elsewhere; it is told not to improvise their work, and nothing is installed by this skill (same handling as the approved sibling `intellectual-property`). `references/sources.md` cites FTC/DOJ public-domain merger guidance for the human to read. Corporate development touches legal/finance but the skill escalates to Finance and the Chief Executive and makes no legal or investment determinations.

## Capabilities

Instructions only - reads the user's documents and optional company profile in the working folder; no bundled code, no network, no credentials, no installs, no destructive actions.

## Modifications

None - copied verbatim.
