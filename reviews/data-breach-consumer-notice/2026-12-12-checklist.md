# Review record: data-breach-consumer-notice

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE AS IS
Checked: The upstream diff matches CHANGES.md: "legally compliant" and "satisfying" are reworded, a not-legal-advice line is added, and the editing log is removed. The repo-root Apache LICENSE is identical, and the repo has no NOTICE file. These are all correct: fraud alert propagation, the separate freeze at each bureau, HIPAA's 60-day ceiling not overriding shorter state deadlines, and the hedged substitute-notice threshold. Counsel review is required in three places, which satisfies R23.
Blockers: none
Proposed changes:
1. (Optional) `SKILL.md` Guidelines: add "Tell the user, with the draft, that it is not legal advice and must be reviewed by an attorney in each affected jurisdiction before it is sent, and do not ask for or repeat full SSNs or account numbers in the conversation." Reason: this makes the R23 statement something the agent says to the user, matching app-privacy-policy-generator, and keeps sensitive data out of the chat.
Decide: none

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
