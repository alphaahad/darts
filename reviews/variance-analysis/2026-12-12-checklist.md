# Review record: variance-analysis

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: upstream diff matches CHANGES.md, and the notice is present. I re-derived the corrected formulas. Two-way: (ΔV×BP)+(ΔP×AV)=AP·AV−BP·BV. Three-way: Volume + Price + Mix reconcile exactly. Headcount: (ΔHC×BAC)+(ΔAC×AHC) reconciles. The worked examples (+28,000; 50%→48% margin; waterfall percentages 145/73/−36/−64/9/−27) are correct. The R23 line is now an instruction to the agent. The Apache-2.0 LICENSE matches the repo root.
Blockers: none
Proposed changes:
1. `SKILL.md`, Rate / Mix formula block (lines 62–64). Rate + Mix as written reconcile to the total only for blended rates, not for dollar totals: the volume term is missing. Add the line: "For dollar totals also add Volume Effect = (Actual Total Volume − Budget Total Volume) × Sum_i(Budget Rate_i × Budget Mix_i), so Rate + Mix + Volume = Total Variance." Reason: same reconciliation fix as the three-way case.
2. `SKILL.md`, headcount list items 3–5. Since 1 + 2 now equal the total exactly, add under the list: "Items 3–5 explain parts of 1 and 2; they are not extra terms to add on top." Reason: otherwise a user could double-count.
3. `CHANGES.md` row 1. Add "defined Expected Volume_i in the rate/mix formula". Reason: this diff line is not declared.
Decide: none

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
