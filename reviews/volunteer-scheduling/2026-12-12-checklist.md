# Review record: volunteer-scheduling

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: upstream diff matches CHANGES.md (name fix and the volunteer-hour line), and the notice is present. LICENSE matches the repo root (MIT, Matt Lindell). The ph-npo plugin is the author's own work: it is not among the forked upstreams in UPSTREAMS.md, and plugin.json names Matt Lindell. The skill only drafts messages; it never sends them.
Blockers: none
Proposed changes:
1. `SKILL.md` line 308. "the 2024 figure was $33.49/hour" is very probably wrong: as far as I know, $33.49 is Independent Sector's value for 2023, published in April 2024. I did not fetch the source to confirm. Change it to "the figure Independent Sector published in 2024 was $33.49/hour". Reason: avoid a wrong-dated figure in grant reports; the wording is correct either way.
2. `source.json` `authors[0].name`. Change "mattlindell" to "Matt Lindell" (the name in LICENSE and plugin.json). Reason: credit accuracy.
Decide: none

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
