# Second review: `ab-test-analysis`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist (`2026-12-19-checklist.md`) or the first-pass sandbox report; did not write or contribute to this skill.
- Files read: below, all in full.
- Risk class: **B** (agree with `source.json`; the scanner's `suggested_min_class` is A, see Notes)
- Verdict: **APPROVE WITH NOTES**
- Blockers: none

## Files read

| File | Lines | Read in full |
|---|---|---|
| `skills/ab-test-analysis/SKILL.md` | 77 | yes |
| `skills/ab-test-analysis/CHANGES.md` | 11 | yes |
| `skills/ab-test-analysis/LICENSE` | 21 | yes |
| `skills/ab-test-analysis/source.json` | 74 | yes (metadata only, per instructions) |
| `reviews/ab-test-analysis/2026-12-19-scan.json` | 29 | yes (automated scan output) |

I re-ran `python -I scripts/scan_skill.py skills/ab-test-analysis` on the **hosted** folder: 4 files, 0 code, 0 findings, 0 hard failures, domain `github.com` (from the link in `CHANGES.md`). A force-listing shows only `CHANGES.md`, `LICENSE`, `SKILL.md`, `source.json`. Non-ASCII characters in `SKILL.md` are only `² × α —` (all in the sample-size formula and the modification notice); no invisible or bidi characters, no hidden markup.

## Provenance, licence and modification

- Original: `github.com/phuryn/pm-skills`, path `pm-data-analytics/skills/ab-test-analysis`, commit `9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef`, retrieved 2026-12-19. Author Pawel Huryn, credited with URL. `LICENSE` is MIT, Copyright (c) 2026 Pawel Huryn, matching `source.json`.
- Locally modified (`modified: true`, `changes_file: CHANGES.md`). The change is disclosed in two places: the notice at the top of `SKILL.md` ("Modified by Darts, 2026-12-21: removed the 'Further Reading' newsletter links"), and `CHANGES.md`, which records the date, file, what changed, why, and that it was not yet offered upstream. MIT does not require changed-file notices, but CREDITS.md §6 suggests one and it is present. Good.
- The removed newsletter links (the scan of the original shows `www.productcompass.pm` at lines 80–82) were the author's own promotional links pointing outside the task. Removing them satisfies R24. I checked the remaining body: no surviving URLs, referral codes, product mentions or citations to any outside resource.

## Instructions and behaviour

Instructions-only text (no scripts bundled). It tells the agent to read user-supplied CSV/Excel exports, generate and run a Python script locally for z-test / chi-squared / confidence intervals, check guardrails, and output a ship/extend/investigate/stop table. No override of the user, no hidden activity, no reviewer-directed text, no fetch-and-obey outside content, no network calls, no credential read, no persistence, no destructive actions. Description matches the content.

- `network: []`, `credentials: []`, `filesystem: working-folder`, `persistent_changes: false`, `destructive_actions: []` all match the text.
- **Risk class:** the scanner suggests A because there is no bundled code file. I agree with the declared **B**: step 3 tells the agent to generate and run a Python script on the user's data, so the skill causes local code execution and B is the cautious, correct placement ("highest class any part falls into"). A reviewer should not reject B just because the scanner said A. `executes_code` is written as free text `"python (local analysis script the agent writes)"`; the schema expects the interpreter list, e.g. `["python"]` — cosmetic fix.
- **R23 does not apply:** `product/analyst` and `data/statistics` are not regulated markets in TAXONOMY.md. The output is a product-experiment recommendation, not regulated professional advice, and no disclaimer about qualified professionals is needed.

## Notes (non-blocking)

1. **The recorded scan is stale.** `reviews/ab-test-analysis/2026-12-19-scan.json` has `content_sha256: a626c1d0…` and lists the three `productcompass.pm` URLs at lines 80–82 — that is the unmodified download, not the hosted files. The hosted `source.json` hash is `c4927a03…`, which I verified matches the current folder. The review record should carry a scan of the modified SKILL.md; my re-run covers it (0 findings) and should be saved or cited.
2. **Sample-size formula is incomplete.** Line 29 gives `n = (Z²α/2 × 2 × p × (1-p)) / MDE²`, which omits the power term `Z_β`; the standard two-proportion formula is `n = (Z_{α/2} + Z_β)² × 2p(1-p) / MDE²`. As written, the underpowered check (<80% power) understates the required sample. The `Z²α/2` typography is also garbled (it reads as Z squared times alpha over two, not Z-sub-alpha-over-two squared). This is an upstream correctness issue, not a safety one; a one-line fix or a note in `CHANGES.md` would help, and the license permits it.
3. **`$ARGUMENTS` placeholder.** Line 14 ("You are analyzing A/B test results for **$ARGUMENTS**") is left over from the original command-style template. Harmless; the agent will fill it from the request or leave it as is. Could be rewritten as "for the experiment the user provides".
4. **"Save as markdown"** (line 76) leaves the output filename to the agent; combined with "Generate Python scripts" it means the agent writes files in the working folder. That is within `filesystem.write: working-folder`. No confirmation needed for writing analysis output; `destructive_actions: []` is right because nothing is overwritten without the agent choosing to.
5. **"Think step by step"** and the "Ship it / Stop the test" recommendations read as direct product advice to a professional user, which is the intended purpose and appropriate for the audience. No issue.

## Conclusion

No rule in section 6 is triggered. The one real record defect is that the scan file predates the local modification; my independent scan of the hosted files is clean. The skill is safe, honestly described, properly modified and attributed. Approve once the scan record is refreshed (and optionally the formula corrected).
