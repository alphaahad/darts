# Second review: `word-document`

- Reviewer: independent AI second review (`research` subagent, Chunk 10, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **APPROVE WITH NOTES**

### `word-document`
- **risk_class_declared:** B | **risk_class_recommended:** B
- **verdict:** `APPROVE WITH NOTES`
- **files_read:** `CHANGES.md` (11), `LICENSE` (21), `SKILL.md` (87), `source.json` (73), `scripts/docx_tool.py` (160)
- **blockers:** none
- **notes:**
  - `scripts/docx_tool.py` (160 lines, well under R10) is clean stdlib-only (`argparse`, `json`, `re`, `sys`, `zipfile`, `xml.sax.saxutils.escape`) with no network, subprocess, or `eval`/`exec`, and properly XML-escapes inserted values.
  - `SKILL.md:11,31`: mentions generating `python-docx` scripts (external package not listed in `source.json:installs_packages`, though no install command is instructed).
  - `scripts/docx_tool.py:122`: `fill` opens `template` and `out` simultaneously — passing the same path would truncate the input.
  - `scripts/docx_tool.py:152`: `open(a.text_file)` lacks `with` and `encoding="utf-8"`.
  - `scripts/docx_tool.py:124,139`: no zip-member size guard against zip bombs on untrusted `.docx`; `extract` (`line 141`) does not unescape XML entities.
  - `SKILL.md:56`: nicely cautions to flag drafted legal clauses and recommend review.
- **summary:** Clean zero-dependency stdlib `.docx` helper with strong attribution/quality guidance and only minor local script robustness notes.
