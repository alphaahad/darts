# Review record: i-have-adhd

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE AS IS
Checked: SKILL.md, agents/gemini.toml, agents/openai.yaml, records; byte-identical to upstream. User-invoked only (`disable-model-invocation`, `allow_implicit_invocation: false`). Its "persistence" rule is user-revocable, it explicitly yields to the harness system prompt, and it keeps destructive-action confirmation, so no R1–R3 issue. The toml "Install: copy to ~/.gemini/commands" line is a user install note, not an agent instruction.
Blockers: none.
Decide: none.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).

## Re-grade, 2026-12-21

Re-graded under the 2026-12-21 rule (network through the agent's own tools): kept **Class A**. The matches are documentation or code examples for the user's own application, or local commands; the agent does not change remote state or use user credentials as part of the skill.
