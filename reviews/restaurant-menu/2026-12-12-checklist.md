# Review record: restaurant-menu

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: Read all files. The upstream diff matches CHANGES.md (honesty rules, de-statisticised template, user-first menu sourcing; notice present); LICENSE is verbatim. It writes `RESTAURANT-MENU-[Name].md`, which matches `write: working-folder`. The preparer's fixes are good, but some upstream text still pulls against them.
Blockers: none
Proposed changes:
1. `SKILL.md`, Description Quality Rubric: "Mentions origin or technique (Sicilian, wood-fired, 36-month aged)" and "Hints at preparation (chef's signature, family recipe)" should become "Mentions true origin or technique, only if the owner confirms it" and "Hints at preparation, using only facts the owner supplied". In Step 4, "origin stories" should become "true origin details (owner-supplied)". In the example table, "add chef story" should become "add the dish's real story, if the owner has one". As written, the rubric still rewards the invented "family recipe" stories that the Honesty rules forbid.
2. `SKILL.md` line 47: "Popularity = % of category orders > category mean" should become "High popularity = item's share of category orders ≥ 70% of (1 ÷ number of items in the category) (Kasavana & Smith's 70% rule); high margin = contribution margin ≥ the category's weighted-average margin." The current wording misstates the named method.
3. `SKILL.md` line 276: "Add 3 strategic add-ons (zero food cost change)" should become "Add 3 strategic add-ons (each has its own food cost; price for margin)". Add-ons such as truffle obviously carry food cost.
4. `SKILL.md` line 277: "Rewrite Plowhorse descriptions, raise prices" should become "Rewrite Plowhorse descriptions; test price rises". This aligns it with "test first" elsewhere.
Decide: none (G3 applies to the WebSearch step).

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
