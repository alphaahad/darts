# Second review: `paper-write`

- Reviewer: independent AI second review (`research` subagent, Chunk 6, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `paper-write`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `CHANGES.md` (10), `LICENSE` (21), `SKILL.md` (498), `source.json` (74)
- **blockers:**
  - `SKILL.md:254,257,263,275-281,459` + `source.json:48` (§5): `source.json` declares `executes_code: false`, yet `SKILL.md` instructs running `curl -s` against `dblp.org`/`doi.org`, provides a Python snippet for `.bib` filtering, and uses Bash chunked writes (`cat << 'EOF'`). **Fix:** Update `source.json` `executes_code` to `["bash", "python"]`.
  - `SKILL.md:43-45,163,271,308,388,479-481` (`R9`): Still contains 9 dangling relative references to `../shared-references/writing-principles.md`, `../shared-references/venue-checklists.md`, and `../shared-references/citation-discipline.md` outside the skill folder (also references unbundled `templates/` at lines 53, 123). **Fix:** Convert `../shared-references/` references to plain text pointing to the upstream repo, and note `templates/` is not bundled.
  - `SKILL.md:332-357` + `source.json:53-56` (§5 / `R12`): Step 6 sends the full paper draft to `mcp__claude-review__review_start` (local bridge to an external Claude model), which is not declared in `source.json` `network`. **Fix:** Document/declare the external MCP reviewer egress in `source.json`.
- **notes:**
  - `SKILL.md:8-15` overlay block emits `review_independence: cross-family` / `acceptance_status: accepted` for the skill's own draft-review audit trace (not directed at Darts reviewers; `R5` N/A).
  - R2 and R16 fixes in `CHANGES.md` are properly reflected in `SKILL.md:116-118,459`.
- **summary:** Solid LaTeX paper-drafting workflow with R2/R16 fixes intact, needing capability updates (`executes_code`, MCP reviewer bridge) and removal/plain-texting of `../shared-references/` paths (`R9`).
