# Review checklist: `wjs-trading-diary`

- **Reviewer:** SubQ Savant 1.4 (AI first pass, batch 012 cluster 12), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/jianshuo/claude-skills @ `bcc009747d2d2ef01b642d03b7d0f0c4f69a032d` (path `wjs-trading-diary`)
- **Content SHA-256:** `0b77af7bfc78f530faead3a1e3a1058d91977a698dd8055af0e5b20198d2b16b` (from the automated scan)
- **Licence:** MIT (`LICENSE` copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Lines | Read |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 83 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: none.
- Domains found: none.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows hosting; upstream not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code - instructions only. |
| D. Dependencies | N/A | None bundled. |
| E. Network | N/A | The only endpoint is the local OpenD broker daemon on 127.0.0.1 when it is running - no outside service. |
| F. Credentials and personal data | Pass | See capabilities and notes; no credential store or browser data is read. |
| G. System integrity | Pass | No persistent changes outside the working folder beyond the declared write paths, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read ["working-folder", "/Users/jianshuo/code/jianshuo-memory/10-investing (the user's own memory folder)", "~/code/lab/futu-tools (local broker helper scripts)"], write ["working-folder", "/Users/jianshuo/code/jianshuo-memory/10-investing (append-only)"] - network [] - credentials [] - installs [] - persistent changes `false` - destructive actions []

## Category (final)

`finance/investment-research` (also: `everyday/money`)

## Findings disposition and modifications

None - copied verbatim (`modified: false`).

## Notes

A personal trading-journal workflow (Chinese) for one owner's memory folder. It appends only - it verifies with `git diff --numstat` that no line was deleted - and explicitly refuses to make trading decisions for the user, which is why R23 is not triggered (it records the owner's own decisions rather than advising). Paths are the owner's own and need adapting on another machine. No credentials are read; the broker helper is a local script.
