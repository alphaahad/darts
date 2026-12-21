# Review checklist: `vs-and-alternatives`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 16)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/illyism/seo-skills @ `2a9cbc690e88c286841500484602b854fc593de1` (path `seo/vs-and-alternatives`)
- **Licence:** MIT (`LICENSE.md`)
- **Content SHA-256:** `077cdedb855ed536ec77f632a3ad600127eddc26fdc0f60b86ce3cb49cb3f3eb` (prepared version, after the fix below)
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE.md` | 21 lines | yes |
| `SKILL.md` | 220 lines | yes |

## Findings disposition

- Automated scan (prepared version): 0 hard failures, 0 other findings.
- Scan (upstream): 0 findings; URLs to aiseotracker.com, linkdr.com, billstack.io (example), il.ly (metadata).
- R4/R24: the upstream "Track and amplify" section promoted the author's own products and pointed the agent at `https://linkdr.com/SKILL.md` to follow. **Fixed**: section removed.
- Web research (G2, Capterra, Reddit, competitor pricing pages) uses the agent's own browsing tools on public pages; no bundled network code, so Class A, consistent with earlier batch precedent.
- Writes new route/MDX files and `seo/competitors/*.md` in the user's repo and runs the repo's own build: working-folder only; no deletions.
- Honesty rules (sourced claims only, no competitor logos) are a plus.
- Content treated as untrusted data; nothing in it was run or followed.

## Capabilities

`executes_code: false` · filesystem read `working-folder`, write `working-folder` · network `[]` · credentials `[]` · installs `[]` · `persistent_changes: false` · destructive `[]`

## Modifications

Yes (`modified: true`, `changes_file: CHANGES.md`): see CHANGES.md. Notice added at the top of `SKILL.md`.
