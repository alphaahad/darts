# Review record: write-grant-application

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE AS IS
Checked: upstream diff matches CHANGES.md (only the `source:` catalogue link removed; notice present). agents/openai.yaml is unchanged and harmless. The CC0 LICENSE matches the repo root. The skill forbids invented statistics and results, defers ambiguous rules to the funder, and needs no capabilities.
Blockers: none
Proposed changes: none. Optional cosmetic: the `Original:` URL in the SKILL.md notice and in CHANGES.md points to the repo root; it could point to `/tree/88b52b6…/skills/write-grant-application` like the other skills do.
Decide: none

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
