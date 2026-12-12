# Review record: energy-auditor-diagnostics

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: all 7 files read. Upstream diff matches CHANGES.md exactly, and each of the 4 changed files carries the notice. I recomputed the worked example (ACH50 13.33, duct 7.78/100 ft², insulation SIR 0.90, duct SIR 1.88, air sealing SIR 3.59, package $1,250 / $228 a year) and it is correct to rounding. The skill is US-specific (BPI, IECC, WAP, ASHRAE 62.2).
Blockers: none hard. **The combustion-safety guidance contradicts itself, and this should be fixed before sign-off.** The SKILL.md heuristic (line 30) says that below -5 Pa with a confirmed spillage failure you "default to failing the appliance outright". The worked example (−7 Pa, spillage fail) and `playbook.md` (line 55) instead say to attempt make-up-air mitigation first. Neither says what protects the occupants in the meantime.
Proposed changes:
1. `SKILL.md` line 30: replace "below -5 Pa with a confirmed spillage failure, default to failing the appliance outright and excluding air-sealing work in that zone until it's resolved" with "below -5 Pa with a confirmed spillage failure, the appliance fails as tested: tell the occupant, follow the program's red-tag or notification rules, and exclude air-sealing work in that zone until a retest passes; a mitigation attempt (make-up air, interlock) may come before replacement". Reason: removes the contradiction and makes clear the appliance is unsafe until retested.
2. `SKILL.md` worked-example Scope of Work (Health & safety line) and `references/playbook.md` "Use:" note under the CAZ table: add "Until the retest passes, notify the occupant, confirm a working CO alarm, and follow the program's red-tag rules." Reason: a spilling water heater stays in service while mitigation is tried.
3. `source.json` `description`: append "(US programs and standards: BPI, IECC, DOE WAP, ASHRAE 62.2)". Reason: region-specific rules should not read as universal.
4. `SKILL.md` line 24 "the single most common finding in WAP quality-control call-backs" and line 33 "the single most common overcorrection": change to "a common finding" and "a common overcorrection". Reason: unsourced superlative claims.
5. `CHANGES.md`: add that the folder was renamed from `energy-auditor` to `energy-auditor-diagnostics`. The frontmatter `name: energy-auditor` was kept, so the two now differ; consider aligning them. Also add that `LICENSE` was copied from the repository root. Reason: CREDITS.md section 6 counts renames, and the LICENSE addition is undeclared.

Decide: none.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
