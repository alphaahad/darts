# Review record: security-and-hardening

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: SKILL.md and both references in full. The author's files are byte-identical to the pinned commit; only LICENSE was added, and it matches the root. The scanner hits are explanatory (`.env` guidance, install and audit commands in tables). The technical content is careful and correct: the SSRF limits are stated, and the destructive-path code checks out.
Blockers: none
Proposed changes:
1. `source.json` `description` is cut off mid-sentence ("...accepts untrusted data, "). Replace it with: `Hardens code against vulnerabilities: threat modelling, OWASP Top 10 controls, secrets, dependency and supply-chain checks, personal-data handling and LLM-feature risks. Use when building or auditing features that take untrusted input, handle authentication, sessions or personal data, or call third-party services.`
2. In `source.json`, change `capabilities.filesystem.write` from `"none"` to `"working-folder"`. Reason: the skill's purpose is to change the user's code. It also tells the agent to edit `.gitignore` and to write and commit install-script policy (`.npmrc`, `.yarnrc.yml`, `package.json`).
3. In `SKILL.md`, under "Ask First (Requires Human Approval)", add the bullet `- Running package installs or audits (npm/pnpm/yarn install, audit, audit signatures): they contact the package registry and an install can run dependency scripts`. Reason: these are the only agent-run commands that are not local (SAFETY.md checklist B: commands named, local and appropriate, with outward-facing steps confirmed). The `network: []` declaration then stays honest for a Class A skill. Needs the notice, a CHANGES.md row and `modified: true`.
4. In `references/hardening-patterns.md` line 9, replace `For the 2021 ordering, see the quick-reference table` with `For the 2025 numbering, see the quick-reference table`. Reason: the table it points to is explicitly the 2025 edition, so the line is self-contradictory.
5. In `SKILL.md` lines 147 and 152, the skill points to the `observability-and-instrumentation` and `debugging-and-error-recovery` skills, which are not in this collection. Add "(if installed)" after each. Reason: the references dangle.
Decide: none

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
