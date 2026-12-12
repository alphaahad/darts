# Review record: launch

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: all 8 files read; upstream at 64d38bd matches byte for byte (only LICENSE added, as CHANGES.md says); upstream `tools/REGISTRY.md` at the same commit read for the sponsor status.
Blockers: **R24.** `references/site-launch-qa.md` names "Ploy ◆" as a rollback example and carries a "◆ marks a Verified Partner" footnote. Per upstream REGISTRY.md, Verified Partners are "tools whose makers fund Marketing Skills". So this is paid product placement that will land in users' launch plans unasked. It is fixable by removal.
Proposed changes:
1. `references/site-launch-qa.md`, Rollback bullet: delete `; Ploy ◆ promotes a previous deploy from its Deploys screen (its CLI always publishes to production, with no staging target, so preview before publishing)`, so the sentence ends at "…backup plugin or host snapshot." Reason: sponsored placement (R24).
2. `references/site-launch-qa.md`: delete the line `◆ marks a [Verified Partner](https://github.com/coreyhaines31/marketingskills/blob/main/tools/REGISTRY.md#verified-partners) of this repository: disclosure, not endorsement.` Reason: it is only there to support item 1, and it links to an unpinned `main` file.
3. `SKILL.md`, Borrowed Channels step 4: replace `(for channel partner launches, use [Introw](https://github.com/coreyhaines31/marketingskills/blob/main/tools/integrations/introw.md) to manage deal registration and commissions)` with `(for channel-partner launches, a partner-relationship tool can manage deal registration and commissions)`. Reason: this is a single named vendor with an unpinned link to a file we do not host. It is not flagged as a sponsor, but it is the same pattern.
4. Records: set `modified: true`, add CHANGES.md rows for 1–3, and add the "Modified by Skilling" notice to both changed files. In `source.json` `description`, the text is cut mid-word ("For the offer, see of"). Replace it with a complete sentence that does not point to skills we do not host (`marketing-ideas` and `offers` are not in `skills/`), e.g. "Plans a product or feature launch: readiness check, phased rollout, Product Hunt, launch week and launch-day checklists, and release notes from shipped changes."
Optional: the case-study figures (TRMNL "500K+ views… $500K+ in sales", SavvyCal/Reform rankings) are unsourced. They are low harm as illustrations. Prefix with "reportedly" if you want consistency with R19 elsewhere.
Decide: none.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
