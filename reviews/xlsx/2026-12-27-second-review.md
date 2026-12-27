# Second review: `xlsx`

- Reviewer: independent AI second review (`research` subagent, Chunk 10, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **APPROVE WITH NOTES**

### `xlsx`
- **risk_class_declared:** B | **risk_class_recommended:** B
- **verdict:** `APPROVE WITH NOTES`
- **files_read:** `CHANGES.md` (24), `LICENSE.txt` (202), `SKILL.md` (108), `source.json` (84), `scripts/office/soffice.py` (293), `scripts/recalc.py` (988) (total code: 1,281 lines; max file: 988 — passes R10)
- **blockers:** none
- **notes:**
  - `SKILL.md:108` & `scripts/recalc.py:69,435` & `scripts/office/soffice.py:82`: `defusedxml==0.7.1` is required at runtime (fails closed in `_strip_outside_links` if missing) and listed in `SKILL.md:108`, but omitted from `source.json:61-65` `installs_packages` (which lists only `openpyxl==3.1.5`, `pandas==2.2.3`, `markitdown==0.1.1`).
  - `scripts/office/soffice.py:168`: compiles an embedded C `LD_PRELOAD` socket shim via `gcc` in a private `0o700` temp dir when `AF_UNIX` fails, and `recalc.py` runs `soffice`/`timeout`/`gtimeout` (while `source.json:49` lists only `["python"]`).
  - `scripts/recalc.py:460,717`: `archive.read(part_name)` lacks the 50 MB size guard used in `_uses_web_functions`/`_strip_outside_links`/`_part_that_is_not_xml`.
  - Excellent hardening: external links rewritten to `about:blank` on LibreOffice's private copy, `WEBSERVICE()` blocked unless `--allow-web` is passed after explicit user approval, StarBasic macro placed only in a temp profile, atomic `mkstemp`+`os.replace` writes. "Financial models" section (`SKILL.md:89-105`) covers formatting conventions only (not R23 financial advice).
- **summary:** Exceptionally well-hardened Anthropic spreadsheet skill with offline LibreOffice recalculation; add `defusedxml==0.7.1` to `source.json:installs_packages` for metadata completeness.
