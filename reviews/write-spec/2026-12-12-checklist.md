# Review record: write-spec

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: upstream diff matches CHANGES.md (the CONNECTORS.md link replaced; notice present). The LICENSE is the verbatim repo-root Apache-2.0, including the stray trailing text, which is declared. The connectors are the user's own and read-only, so `network: []` is consistent with the other Anthropic plugin skills.
Blockers: none
Proposed changes:
1. `SKILL.md`, acceptance-criteria checklist example, line 214. "SSO login links to existing account if email matches" models a known account-takeover pattern. Replace it with "SSO login links to an existing account only when the identity provider has verified the email and the organisation's domain is verified". Reason: PMs copy example criteria straight into real specs.
Decide: none

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
