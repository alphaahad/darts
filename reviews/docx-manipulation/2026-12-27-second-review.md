# Second review: `docx-manipulation`

- Reviewer: independent AI second review (`research` subagent, Chunk 3, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### 8. `docx-manipulation`
- **risk_class_declared:** B | **risk_class_recommended:** B
- **verdict:** `REQUEST CHANGES`
- **files_read:** `source.json` (72 lines), `SKILL.md` (385 lines), `LICENSE` (21 lines)
- **blockers:**
  - `SKILL.md:378` & `source.json:58` (`SAFETY.md` `R11`, §5): Instructs unpinned `pip install python-docx`, while `source.json` declares `installs_packages: []`. **Fix:** Either replace line 378 with an instruction asking the user to install `python-docx` themselves, or pin to a verified `python-docx==<version>` and declare it in `source.json` `installs_packages`; add `CHANGES.md`, modification notice in `SKILL.md`, and set `modified: true`.
- **notes:**
  - `SKILL.md:33-39` frontmatter lists `mcp.server: office-mcp` tools not referenced in the body or `source.json`.
  - Minor snippet bugs: missing imports for `RGBColor` (line 172), `OxmlElement`/`qn` (lines 203-204), `datetime` (line 237); `para.text = ...` (line 274) discards run formatting.
- **summary:** Standard `python-docx` reference guide with no malicious patterns, blocked only by the unpinned `pip install python-docx` instruction.
