# Review record: obsidian-markdown

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE AS IS
Checked: SKILL.md and 3 references read. Identical to upstream at 9c9560a, LICENSE verbatim, hash matches. The syntax is accurate against Obsidian's docs as I know them. The only links are to help.obsidian.md, as references.
Blockers: none
Proposed changes: none
Decide: add the `verified-creator` label? `obsidianmd` is Obsidian's official org, which fits CLAUDE.md's "official publisher of the tool".

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
