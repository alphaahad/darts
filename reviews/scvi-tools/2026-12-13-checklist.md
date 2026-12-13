# Review record: scvi-tools

Standard: SAFETY.md v1.2. Risk class: B. Date: 2026-12-13.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass fixes and independent second review completed on 2026-12-13).

## Second review (independent AI reviewer)
Verdict: APPROVE WITH CHANGES
Notes: Class B Apache-2.0 skill; CHANGES.md and notices match edits across SKILL.md, environment_setup.md, and 4 local Python scripts. Sandbox run pending.

## Limits of this review
- Class B: GitHub Actions sandbox run (`scripts/sandbox_run.py`) is pending before sign-off.
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
