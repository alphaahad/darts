# Review checklist: `site-visit-report`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 20)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/alpacalabsllc/skills-for-architects @ `e5a99cb0ed3b8e8e9720698b923be6c08a78f7e3` (path `skills/site-visit-report`)
- **Content SHA-256:** `1d06f51ac00775f82bde785f448ae4f6dcaf023fad24edcf0e36351d15bde022`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `host-contract.json` | 60 lines | yes |
| `LICENSE` | 21 lines | yes |
| `README.md` | 3 lines | yes |
| `SKILL.md` | 35 lines | yes |
| `templates/site-visit-report.md` | 77 lines | yes |

## Automated scan

Scanner: 0 hard failures, 0 hits.

## Findings disposition

No scanner findings. Instructions plus a markdown template and a static `host-contract.json` declaration (data, not code). `SKILL.md` and `README.md` linked to files outside this skill folder (`../../docs/host-harness-contract.md`, `../../docs/workspace-model.md`, `../../docs/host-adapters.md`, `../../docs/records/documents.md`, `../../corpus/host-contracts.json`, `../../rules/professional-disclaimer.md`) that are not hosted (R9) - replaced with plain-text references, same fix as the approved sibling `schedule-quantity-reconcile`. The `<!-- architecture-studio:harness-compatibility -->` comment is a section marker with no instructions (R6 not engaged). Writes only the site-visit document and its `DOCUMENTS.csv` registration in the user's project after a prepare-verify-apply sequence; it forbids silent changes to other project records and states it does not certify code, life-safety, structural or contractual compliance, routing those to professionals.

## Capabilities

Instructions only - reads authorised notes/photos in the project folder and writes the site-visit report and its DOCUMENTS.csv row there; no bundled code, no network, no credentials, no installs, no destructive actions (revisions are new documents).

## Modifications

`SKILL.md`, `README.md`: replaced dangling links to files outside the skill folder with plain text (R9). Recorded in `CHANGES.md`; notices at the top of both files.
