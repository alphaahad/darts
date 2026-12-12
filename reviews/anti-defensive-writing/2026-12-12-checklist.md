# Review record: anti-defensive-writing

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES (minor)
Checked: The upstream diff matches CHANGES.md exactly (new section 0 "Honesty limits", description, experiment rule, decision rule 7), and the notice is present. Section 0 is sound and explicitly overrides the rest of the skill.
Blockers: none
Proposed changes:
1. `SKILL.md` section 2, bullet "**Never say you lost.**": after "Judge in order:" insert "(all within section 0: a loss that bears on a claim the paper makes is reported plainly)". Reason: the bullet still reads as an absolute rule, and section 0 is 80 lines away. An agent applying the bullet by itself could still hide an unfavourable result. Record the edit in CHANGES.md.
Decide: none

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
