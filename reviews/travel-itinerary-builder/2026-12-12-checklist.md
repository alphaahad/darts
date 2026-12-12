# Review record: travel-itinerary-builder

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: all 3 upstream files are byte-identical to ours (unmodified). The MIT licence with the retained Nous Research and Jesse Vincent notices matches upstream. The upstream repo is the author's own persona collection, not an aggregator.
Blockers: none
Proposed changes:
1. `SKILL.md`, step 1. The skill tells the agent to name meal venues, give "realistic transit times", mark "accessible rooms verified" and "step-free routes mapped". Without live data the agent will invent venues and claim checks it cannot make. Add a step 1 bullet: "Only name a venue, opening day or transit time you have from the user or a source you have actually checked; otherwise label it 'to verify' and tell the user to confirm opening hours, closures and accessibility before relying on it." Reason: invented or unchecked facts could leave an ordinary traveller stranded.
2. `SKILL.md`, step 1, "Build day-by-day from the research output". This assumes a companion research skill that we don't host. Change it to "Build day-by-day from what the user has decided (or from destination research, if it has been done)." Reason: the skill must work on its own.
(Either change makes the skill modified: add a CHANGES row, the notice line, and set `modified: true`.)
Decide: none. Optional: whether to keep Nous Research and Jesse Vincent as `original-author`. Upstream credits them only at collection level ("attribution, not runtime dependencies"), so `role` may overstate it. The schema has no better role, so leaving it is acceptable.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
