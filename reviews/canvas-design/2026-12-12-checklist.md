# Review record: canvas-design

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES (minor)
Checked:
- The upstream diff matches CHANGES.md: the R1 wording is fixed, there are no font downloads, and the invented user quote is removed.
- Removing Instrument Serif is the right call. All 52 remaining TTF files have a TrueType header, and every family has its OFL text. IBMPlexSerif-OFL.txt is identical to IBMPlexMono-OFL.txt.
- LICENSE.txt is identical to upstream.

Blockers: none
Proposed changes:
1. `SKILL.md`, after the fonts paragraph (line 112), add: "Render the canvas with a local script using libraries already installed (for example Python with Pillow or reportlab). Do not install packages or download anything without asking the user first." Reason: the skill has the agent write and run rendering code ("Go back to the code") but never names the command. Class A requires the commands to be named and local, and without this line an agent may `pip install` unpinned packages. Record it in CHANGES.md.
2. source.json: `review` has no `sandbox_report` key, unlike the other records. Add `"sandbox_report": null` for consistency.
Decide: Should agent-written rendering code be declared as `executes_code: ["python"]`, or does it stay `false` because the skill bundles no code? Apply one rule across the collection.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
