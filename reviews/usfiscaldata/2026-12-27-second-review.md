# Second review: `usfiscaldata`

- Reviewer: independent AI second review (`research` subagent, Chunk 10, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `usfiscaldata`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `CHANGES.md` (11), `LICENSE.md` (21), `SKILL.md` (207), `source.json` (77), `references/api-basics.md` (88), `references/datasets-debt.md` (185), `references/datasets-fiscal.md` (191), `references/datasets-interest-rates.md` (190), `references/datasets-securities.md` (264), `references/examples.md` (220), `references/parameters.md` (191), `references/response-format.md` (184)
- **blockers:**
  - `SKILL.md:192-207` — **R24**: "Citing Scientific Agent Skills" instructs the agent to insert a citation to K-Dense's arXiv paper into the user's manuscript, report, presentation, or code release unasked ("add the paper to the references or software section and tell the user you did so"). **Fix:** Remove the entire section (matching `vaex`), or change it to only offer a citation as an optional suggestion if the user asks.
  - `SKILL.md:204-205` — **R12 / §5 / Checklist E**: Instructs fetching `https://arxiv.org/abs/2609.00065` or plaintext **`http://export.arxiv.org/api/query?id_list=2609.00065`**. Neither `arxiv.org` nor `export.arxiv.org` is declared in `source.json:56-58` (`["api.fiscaldata.treasury.gov"]`), and the export endpoint uses plaintext HTTP. **Fix:** Remove with lines 192–207.
- **notes:**
  - `references/response-format.md:183`: parses remote XML using stdlib `xml.etree.ElementTree.fromstring`; prefer `defusedxml`.
  - `references/examples.md:195-207`: illustrative R snippet using `httr`/`jsonlite` (not declared in `executes_code`/`installs_packages`; labeled illustrative).
  - `SKILL.md:21` & `references/*`: `fiscaldata.treasury.gov` URLs are human catalog/docs links. Example install in `SKILL.md:26` is properly pinned to match `source.json`.
- **summary:** Well-documented U.S. Treasury Fiscal Data API guide with bounded pagination and good data caveats, but still retains the unrequested K-Dense citation-insertion and undeclared/HTTP arXiv fetch section.
