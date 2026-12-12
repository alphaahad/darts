# Review record: experimental-design

Standard: SAFETY.md v1.2. Risk class: B. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES

Checked:
- **Provenance:** all 10 files read. Upstream at `06ce43d`: the references and scripts are byte-identical, and the SKILL.md diff is exactly what CHANGES.md claims. The notice is present. LICENSE.md is MIT, (c) 2025 K-Dense Inc.
- **Code:** the scripts are pure functions, with no I/O, network, subprocess or eval.
- **Dependencies:** pydoe 1.5.0 call signatures were verified against its source.
- **Worked numbers checked:** BBD 40 vs half-fraction CCD 26, the resolution table, and DEFF.

Blockers: none

Proposed changes:
1. **Pin scipy.** Add `scipy==1.18.1` to the `SKILL.md` install block (line 47) and to `installs_packages`. Reason: pydoe needs `scipy>=1.15.3`, so scipy currently floats (R11).
2. **Interpreter download.** `SKILL.md` line 46: replace `uv venv --python 3.13 .venv-design` with `python3 -m venv .venv-design`, or add `--no-python-downloads`. Reason: uv silently downloads a CPython build when 3.13 is missing, which is undeclared. "3.13" also conflicts with the stated ">=3.12".
3. **Related skills.** In "Related skills" (lines 263–266) and the hand-offs, add "(separate skills, not included; if unavailable, say so and work the power calculation with the user)". Reason: statistical-power and the others named there are not in the collection.

Decide:
- Repo-wide policy: must transitive dependencies be pinned or hash-locked? Not verified: a functional run with the pinned packages, and agent behaviour.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- Class B: sandbox runs were partial (scripts needing packages the sandbox lacks were not exercised). See reviews/experimental-design/2026-12-12-sandbox-report.md and reviews/SANDBOX-RERUN-2026-12-12.md.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
