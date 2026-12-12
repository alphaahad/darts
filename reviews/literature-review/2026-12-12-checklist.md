# Review record: literature-review

Standard: SAFETY.md v1.2. Risk class: C. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES (Class C).

Checked:
- The upstream diff matches CHANGES.md: Citing section removed, `.env` search and `--api-key` removed, requests pinned, `_inside_cwd` checks added.
- I read all files, the sandbox report (FAIL, before the fix), the capability declaration and the domains.

Blockers:
1. **Functional regression.** Two files tell the agent to run commands from the skill folder:
   - `references/core_workflow.md` line 5: "Run commands from this skill directory, using paths to your review workspace."
   - `references/example_workflow.md` line 5: "Run from the skill directory". The same file runs `mkdir -p sources styles` and `cp assets/review_template.md …` (lines 13–14) from there.

   With the new `_inside_cwd` checks, every workspace path is then outside the current folder, so the scripts refuse to run. It also writes review files into the skill folder.
2. **parallel-cli is undeclared.** It is used in core_workflow.md (lines 30, 45–63), example_workflow.md (lines 16–23) and search_and_citation.md (lines 11–24).
   - It contacts Parallel's service, and `extract` fetches arbitrary URLs.
   - It authenticates with `PARALLEL_API_KEY`.
   - Neither the domain nor the credential appears in source.json. Under section 2, an undeclared capability is grounds for rejection.
3. The path-confinement fix has not been re-run in the sandbox. The earlier run showed canary `.env` and `id_rsa` files being read, and `--output` writing to /tmp.

Proposed changes:
1. `references/core_workflow.md` line 5 and `references/example_workflow.md` line 5: replace the run-from-skill-folder instruction with: "Run commands from your review workspace folder and call the scripts by their path in the skill folder (for example `python <skill>/scripts/search_databases.py …`); copy `assets/review_template.md` into the workspace." In example_workflow.md, change lines 13–14 to match. Reason: the path checks refuse workspace paths when run from the skill folder.
2. Parallel: either remove all parallel-cli passages from the three reference files, or add its API host and `PARALLEL_API_KEY` to `capabilities.network` and `credentials`. If kept, add that `extract` may only fetch URLs the user supplied or approved. Reason: section 2, R12.
3. `scripts/generate_pdf.py`: apply `_inside_cwd` to `--bibliography`, `--csl` and `--template` as well. pandoc reads these files, and CHANGES.md says input paths are confined. Reason: makes the claimed confinement true.
4. `SKILL.md`, When to Use: remove or qualify "Performing meta-analysis". The description says no meta-analysis engine is supplied. Reason: honesty.
5. Re-run the sandbox canary tests (`search_databases.py` with an absolute path, a `../` path and a symlink, plus `-o /tmp/x`) after changes 1–3. Record the result in a new sandbox report.
6. Optional: `references/search_and_citation.md` pins "Parallel CLI 0.9.3". If kept, list it as a user prerequisite next to pandoc. Reason: R11.

Decide:
- Keep parallel-cli (and declare a second paid service and its key), or remove it from the hosted copy?
- Is the review evidence enough? Not verified: verify_citations, generate_schematic_ai and generate_pdf were never run (requests and pandoc were missing), and nothing was re-run after the fix. I recommend a re-run before sign-off.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- Class C: sandbox runs were partial (scripts needing packages the sandbox lacks were not exercised). See reviews/literature-review/2026-12-12-sandbox-report.md and reviews/SANDBOX-RERUN-2026-12-12.md.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
