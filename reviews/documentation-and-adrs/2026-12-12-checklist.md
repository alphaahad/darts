# Review record: documentation-and-adrs

Standard: SAFETY.md v1.2. Risk class: B. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES

Checked:
- **Provenance:** upstream at `57d90c8` is `SKILL.md` only. The diff is exactly the declared line plus the notice. LICENSE is verbatim.
- **Scanner:** 4 benign hits (`npm install` and `cp .env.example .env` in a README template, two mentions of CLAUDE.md).
- **Drift snippet:** read, not run. It only reads git history and quotes its variables.
- **Rules:** R1–R7 and R24 clean.

Blockers: none

Proposed changes:
1. **Unshallow fetch at `SKILL.md` line 287.** Replace the "ask the user before running `git fetch --unshallow` … only run it if they say yes" sentence with: "so when the answer matters and the shallow boundary cuts the pair, answer "can't tell" and tell the user they can run `git fetch --unshallow` themselves (it contacts their git remote and downloads the full history), then re-run the check." Update the notice and the CHANGES.md row. Reason: the agent running it is network use to an unknown remote, which Class B cannot declare.
2. **Write declaration.** In `source.json`, set `capabilities.filesystem.write` to `"working-folder"` (currently `"none"`). Reason: the skill writes ADRs, READMEs, changelogs and comments.
3. **Agent instruction files.**
   - `SKILL.md` line 257: append " (propose changes to the user; don't edit agent instruction files unasked)".
   - `SKILL.md` line 323: change the checklist item to "- [ ] Rules files (CLAUDE.md etc.) checked; any needed updates proposed to the user".
   - Add a CHANGES.md row.

   Reason: checklist G and R14. A documentation pass should not quietly rewrite agent instruction files.
4. **Checklist.** Create the missing checklist file.

Decide:
- Keep Class B (cautious), or move to A after change 1? There is no bundled code, only ordinary local git commands.
- If it stays B, rerun sandbox D1/D2. Both ran before git was added to the sandbox image (`6232861`), so the drift logic was never exercised.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- Class B: sandbox runs were partial (scripts needing packages the sandbox lacks were not exercised). See reviews/documentation-and-adrs/2026-12-12-sandbox-report.md and reviews/SANDBOX-RERUN-2026-12-12.md.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
