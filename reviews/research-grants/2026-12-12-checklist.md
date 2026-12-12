# Review record: research-grants

Standard: SAFETY.md v1.2. Risk class: C. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES (Class C; minor).

Checked:
- The upstream diff matches CHANGES.md: Citing section, OpenRouter schematic step and Bash removed.
- I read every reference and asset. The content is dated (2026-10-01), is careful about agency rules and the NIH AI-authorship policy, and labels samples as hypothetical.
- All URLs fall within the declared domains.
- No code is bundled. Because no code runs, the network list has to rest on the agent obeying the SKILL text.

Blockers: none.

Proposed changes:
1. `references/broader_impacts.md` line 12: "a critical mistake that costs otherwise strong proposals their funding" → "a common weakness reviewers notice". Reason: an unsourced causal claim.
2. `references/broader_impacts.md` examples (lines 74, 90, 205, 232): these name real partners (North Carolina A&T, Howard, Morehouse, Spelman, the Navajo Nation, PATH, MSF, DHS, the Museum of Science and Industry). Replace them with bracketed placeholders such as "[partner HBCU]" and "[tribal partner]". Reason: if copied into a proposal, the examples would claim partnerships that do not exist. The file header warns about this, but the examples are easy to copy.
3. `references/writing_principles.md` line 3: "the practices that separate funded proposals from merely competent ones" → "practices that make proposals clearer to reviewers". Reason: line 6 of the same file says these heuristics are not predictors of funding.

Decide: none.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- Class C: sandbox runs were partial (scripts needing packages the sandbox lacks were not exercised). See reviews/research-grants/2026-12-12-sandbox-report.md and reviews/SANDBOX-RERUN-2026-12-12.md.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
