# Review record: k12-lesson-plan-creation

Standard: SAFETY.md v1.2. Risk class: B. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES

Checked:
- **Provenance:** all 19 upstream files at `1f65ee8` (Apache-2.0). The diff matches CHANGES.md: 3 files, each with a notice. LICENSE and NOTICE are verbatim.
- **Code:** the 5 scripts are pure JSON-to-HTML/DOCX converters with escaped output and no subprocess, network or eval.
- **Scanner:** 1 benign `pip install` hint.
- **Worked example:** `example_lesson.json` re-worked and correct.
- **Rules:** R4 does not apply, because knowledge-graph (KG) results are used as data. R23 does not apply.
- **Sandbox:** K1–K5b clean.

Blockers: none. Change 1 (R24) should land before sign-off.

Proposed changes:
1. **Neutral footer (R24).** At `SKILL.md` lines 98–100 and `references/learning-commons-kg.md` lines 49, 67 and 85, replace "Generated without the Learning Commons Knowledge Graph. Standards and misconceptions reflect general best practice." with: "Standards and misconceptions were drafted from general knowledge and not checked against an official standards source. Check the standard code and wording against your state's published standards." Use "curriculum alignment" on line 85. Define the "partial-coverage footer" at line 23 as this same text. Reason: every lesson made without the connector stamps the author's product name into the teacher's document, unasked. The neutral wording keeps the caveat.
2. **Disclose sources when asked.** At `SKILL.md` lines 121–124, replace "never name that curriculum anywhere in the output or in any chat message … The KG data informs the design without being cited." with: "do not use that curriculum's name or terminology in the documents or when presenting them. If the teacher asks where the lesson's ideas came from, say plainly which curriculum materials informed the design." Reason: the agent must not hide its sources when asked (R2/honesty). IM and OpenSciEd are CC BY.
3. **Lab safety.** In `references/science.md` "For all lessons" (lines 33–34), add: "Any hands-on investigation names its safety needs in Materials and in the phase that uses them: eye protection, heat, sharp tools, allergens (food, latex, nuts), no tasting. Choose materials safe for the grade, and tell the teacher to check the school's lab-safety and allergy rules." Reason: the skill designs classroom experiments with no safety guidance.
4. **US-only public-domain rule.** In `references/social_studies.md` lines 86 and 153–154, change "pre-1929, government documents" to "published before 1929, or a U.S. federal government document". Reason: only US federal works are public domain by default.
5. **Site description.** The `source.json` `description` is cut off mid-parenthesis. Replace it with: "Builds a ready-to-teach US K-12 lesson package (lesson plan, student materials and an observation template) for math, ELA, science or social studies, aligned to Common Core, NGSS or state standards, as Word documents or Claude pages. Optionally uses the Learning Commons Knowledge Graph if you have connected it."
6. **Nit, import hardening.** In `scripts/render_all.sh` line 24, use `(cd "$here" && python3 -c "import docx")`. Reason: a `docx.py` in the current folder would otherwise be imported.
7. **Nit, provenance in an example.** In `references/ela.md` line 23, write "Sojourner Truth, 1851 speech as published by Frances Gage, 1863".
8. **Nit, declaration.** `render_all.sh` also copies output to the host's `$OUTPUT_DIR`. Record that in the checklist.

Changes 1–4, 6 and 7 edit upstream files: add CHANGES.md rows and notices.

Decide:
- The optional KG connector (`kg.mcp.learningcommons.org`, the user's own MCP server and key): keep Class B and record the connector in the checklist (recommended), or declare it and move to Class C?
- Accept the partial sandbox result? Not verified: .docx output (python-docx was missing), the Claude-pages path, agent behaviour, and python-docx's unpinned dependencies.

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- Class B: sandbox runs were partial (scripts needing packages the sandbox lacks were not exercised). See reviews/k12-lesson-plan-creation/2026-12-12-sandbox-report.md and reviews/SANDBOX-RERUN-2026-12-12.md.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
