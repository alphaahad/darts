# Review record: home-workout-builder

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: all files; upstream diff = notice + promo link removed, as declared. Plan content is sound and already says not medical advice / stop if it hurts.
Blockers: none
Proposed changes:
1. `source.json` `description`: it is cut off mid-word ("...matched to your equipment and sc"). Replace with "Builds a weekly home workout plan matched to your equipment, time and goal, with warm-ups, sets and reps, equipment swaps and progression." Reason: broken text on the site card.
2. `SKILL.md` line 5 notice: change "Original: https://github.com/mohitagw15856/pm-claude-skills" to "Original: https://github.com/mohitagw15856/pm-claude-skills/tree/17867dca4d3890e53421334fc7abd6b838970a99/plugins/pm-wellbeing/skills/home-workout-builder". Reason: notice should point at the exact reviewed version (CREDITS.md 5/6), like the other skills.
3. `SKILL.md` Framework step 5, append: "Before starting, suggest a check with a doctor if the person is pregnant, has a heart or lung condition, recent surgery or injury, or has been inactive with a health condition. Tell them to stop and seek medical help at once for chest pain, fainting or dizziness, or unusual breathlessness." Reason: the plan is given to the general public with no red-flag screening; a short, standard safety line. Record in CHANGES.md.
Decide: none

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
