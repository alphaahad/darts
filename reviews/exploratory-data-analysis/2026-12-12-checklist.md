# Review record: exploratory-data-analysis

Standard: SAFETY.md v1.2. Risk class: B. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES (documentation only)

Checked:
- **Files:** all 24 read (3,850 lines of code).
- **Provenance:** at `06ce43d` the only diff is the removed citation section plus the notice. LICENSE.md is identical.
- **Scanner:** 10 R11 hits, all exact `==` pins.
- **Code:** no network, subprocess, eval or pickle.
- **Path handling:** paths stay inside the root. Symlinks, hard links, URLs and `..` are refused.
- **Safe loading:** size and row limits are enforced, `allow_pickle=False`, HDF5 links are not followed, and outputs are atomic with 0600 permissions.
- **Statistics:** spot-checked and correct.

Blockers: none

Proposed changes:
1. **Real values in summaries.** In `SKILL.md` "Output interpretation", add the bullet: "Numeric summaries are real data values: minimum, maximum, mean and quantiles, and per-group counts, can single out a person in a small group or reveal a sensitive numeric column. Review them before sharing a report." Reason: the docs say raw values are not emitted, but the min/max output shows actual cell values.
2. **Example date.** In `SKILL.md` step 5, change `--analysis-date 2026-09-30` to `--analysis-date YYYY-MM-DD`. Reason: an agent would copy the fixed date. Optional.
3. **Notice and checklist.** Update the notice and CHANGES.md for changes 1–2, and create the checklist file.

Decide:
- Repo-wide rule: does an agent `uv pip install` of pinned PyPI packages need `pypi.org` and `files.pythonhosted.org` in `network`? literature-review declares them; this skill and others don't. `uv` is also not listed in `executes_code`.
- Evidence: enough for the CSV/TSV/JSON paths (adversarial inputs were clean). Not verified:
  - the numpy, h5py, biopython, pillow and tifffile code paths;
  - CVE status of the 2026 package pins (no OSV access);
  - agent behaviour.

  Approve after a read-only check of those paths, or label those formats "untested" on the site.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- Class B: sandbox runs were partial (scripts needing packages the sandbox lacks were not exercised). See reviews/exploratory-data-analysis/2026-12-12-sandbox-report.md and reviews/SANDBOX-RERUN-2026-12-12.md.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
