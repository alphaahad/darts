# Review record: estimator-engine

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: SKILL.md, LICENSE, source.json and CHANGES.md read. Upstream diff reviewed line by line. I recomputed all 4 worked totals and ±15% ranges ($4,875 → $4,144–$5,606; $3,200 → $2,720–$3,680; $1,650 → $1,403–$1,898; $1,750 → $1,488–$2,013) and they are correct. The confirm-before-create/send rule is present (R21 OK). LICENSE matches upstream root.
Blockers: none.
Proposed changes:
1. `CHANGES.md`: also declare (a) removal of the "Insurance claim scoping" use case, (b) "Agent creates formal estimate" reworded to "drafts", and (c) the "One-Shot Recipes" section (3 code blocks) replaced by worked calculations and a batch rule. Reason: these diffs are real but not clearly listed.
2. `SKILL.md` "Configuration", "Copy the config block below into a `pricing_config.json` file or environment variables": change to "Give the agent your own rate card: paste it in chat or keep it in a file in your working folder." Reason: the block is Python, not valid JSON, and environment variables are meaningless for a no-code skill.
3. `SKILL.md` Verification Checklist, "Estimate number format: EST-YYYY-NNNN (sequential)": append "(ask the user for the next number; the agent keeps no counter)". Reason: the agent cannot know the sequence.
4. `SKILL.md` Standard tier table: rows "1,500–2,500" and "2,500–5,000" overlap at 2,500. Change to "1,501–2,500" / "2,501–5,000" (and the same in the Premium table), matching `max_sqft`. Reason: removes ambiguity at the boundaries.

Decide: none.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
