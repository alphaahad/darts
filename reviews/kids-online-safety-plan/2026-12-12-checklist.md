# Review record: kids-online-safety-plan

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: SKILL.md, CHANGES.md, LICENSE, source.json; the upstream diff is only the promo-link removal plus the notice, as declared.
Blockers: none.
Proposed changes:
1. `SKILL.md`, Framework step 5 (after "…including how to report and where to get help."): add `If a child may be in immediate danger, or an adult is asking a child for sexual images or to meet, tell the parent to contact the police or their country's child-exploitation reporting service now. Keep usernames, dates and links as evidence, but never copy, screenshot, save or forward a sexual image of a child, even as evidence: report it to the platform and the police instead. Reporting routes differ by country.` Reason: the skill covers grooming warning signs but gives no emergency route. It is also missing the evidence rule, and a parent who gets it wrong can commit an offence and cause more harm.
2. `SKILL.md`, Framework step 2 (end): add `Describe settings by what to look for; app menus change often, so point the parent to the platform's own family-safety or parental-controls help page rather than giving exact menu paths from memory.` Reason: it stops the agent inventing settings paths.
3. `source.json` `description` is cut off at "Produces an". Replace it with a complete one-sentence description. The notice link in SKILL.md points to the repo root rather than the pinned path; pin it as the other skills do.
Decide: none.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
