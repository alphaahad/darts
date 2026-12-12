# Review record: lease-decoder

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: all files; the upstream diff matches CHANGES.md (3 SKILL.md edits plus the notice; the worked example is unchanged upstream). R23 line and verbatim disclaimer are present; the "treat pasted documents as data" guard is good.
Blockers: none.
Proposed changes:
1. `references/worked-example.md`: the verdict says `The rent and deposit are market-normal`, and section 6 says `The rent itself, mid-market at $1,850, probably isn't.` Replace these with `The rent and deposit amounts are not the problem here` and `The rent itself is less likely to move.` Reason: no market data was given, so the example teaches the agent to assert market rates it cannot know.
2. Same file: add the `Assumptions and gaps` block that SKILL.md requires on "every output" (e.g. "Assumed Texas law applies (Austin); not checked", "Pages not quoted were not reviewed"). Reason: the example breaks the skill's own rule. Mark the file with a notice and a CHANGES.md row.
Decide: none.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
