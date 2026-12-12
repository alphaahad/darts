# Review record: toolbox-talk-generator

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: upstream SKILL.md (about 560 lines with an embedded Python class), claw.json and instructions.md read in full. The prepared version is a rewrite into plain instructions that keeps the upstream topics and templates. It removes the code, the "30% fewer incidents" quote and the `pip install` line. LICENSE matches the repo root (MIT, DataDrivenConstruction), and the root NOTICE.md confirms SKILL.md files are MIT. I checked the safety facts: OSHA 6 ft construction trigger, "UK has no minimum height", 10 ft / 50 kV power-line clearance, water every 15–20 min, scaffold tag colours site-specific, "100% tie-off" as site policy. All are accurate and none is presented as universal.
Blockers: none
Proposed changes:
1. `SKILL.md` line 14. The disclaimer is written as text for the reader, but nothing tells the agent to pass it on. Replace the first sentence with: "Tell the user that this is general safety information, not a substitute for their site safety plan, their safety officer, or the law where they work, and that a competent person should approve the talk before it is used." Reason: safety-critical output; the caveat has to reach the user, not just sit in the instructions.
2. `CHANGES.md` row 1 and the notice in `SKILL.md`. Add "removed the `homepage` and OpenClaw `metadata` lines (author website link, python3 requirement) from the frontmatter". Reason: this diff is real but not declared anywhere.
Decide: none

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
