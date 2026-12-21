# Review checklist: `cowork-folder-organizer`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 (AI first pass, batch 012 cluster 5)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/onewave-ai/claude-skills @ `57e9c62bc97c0e941c79811f2a460bcb109bfa72`
- **Content SHA-256:** `1d161a3c67d11fb8674bf74794719bd476b95c9226180f61349e81f0746053ed`
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)

## Files read

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 43 | yes |
| `LICENSE` | 21 | yes |

## Findings disposition

- Automated scan: 0 hard failures, 1 non-hard finding.
  - R3 injection-phrase at `SKILL.md:36` ("skip the approval step"): explained - the sentence applies only in recurring scheduled mode and only to rules the user already approved; new files still go to `_needs-decision/` and are listed in the summary. It is not a bypass of a safety check, and no confirmation is skipped for new actions.
- R1-R5: otherwise none.
- R6-R7: none.
- Commands: ordinary local file operations (inventory, move, rename, quarantine, index) in the target folder.
- Destructive actions: moves/renames/quarantine only, after a plan is approved; it explicitly never deletes (duplicates and junk go to `_review-before-deleting/`) and logs every move for undo.
- Network: none.
- Credentials: none. Reads file metadata and content summaries in the target folder only.
- R23: n/a.
- Scheduled mode: the schedule is created by the host (Cowork), not by the skill - `persistent_changes: false`.

## Capabilities

`executes_code: false` · filesystem read/write `working-folder` · network `[]` · credentials `[]` · installs `[]` · `persistent_changes: false` · destructive: move/rename/quarantine after approval

## Modifications

None - copied verbatim (`modified: false`).
