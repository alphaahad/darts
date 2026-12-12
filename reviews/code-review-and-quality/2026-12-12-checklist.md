# Review record: code-review-and-quality

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: The upstream diff matches CHANGES.md (`npx --no` plus the "ask before download" paragraph, notice present), and `npx --no` correctly refuses to download. I read all four files in full. security-checklist.md is accurate and conservative.
Blockers: none
Proposed changes:
1. `SKILL.md` Step 2 (line 164), "Invert one condition … run the suite, then restore the file from a copy": prepend "With the user's agreement, and on a clean checkout or a scratch copy," and append "Confirm the file is restored (`git diff` is empty) before continuing." Reason: as written, the agent edits the user's source files unasked. A failed restore leaves a silent bug in the user's code (R16).
2. `SKILL.md` Step 5 (line 209), before "Before you run tests or probes yourself": add "Running a change's tests executes its code. For a pull request from someone outside the team, ask the user before running anything from it." Reason: reviewing a stranger's PR by running its test suite runs untrusted code on the user's machine.
3. source.json `capabilities.filesystem.write`: change `none` to `working-folder`. Reason: the mutation step writes to project files, and SAFETY.md section 5 treats an undeclared capability as grounds for rejection.

Record 1–2 in CHANGES.md.
Decide: Running the project's own test suite and `git status` are ordinary local commands. Confirm this stays Class A with `executes_code: false`, consistent with how other review skills are classed.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
