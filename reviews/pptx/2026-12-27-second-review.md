# Second review: `pptx`

- Reviewer: independent AI second review (`research` subagent, Mega Office, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `pptx`

- **id:** `pptx`
- **risk_class_declared:** `B`
- **risk_class_recommended:** `B` (local Python/Node scripts + LibreOffice/`gcc` shim fallback; no runtime network calls; pinned fallback installs require user approval)
- **verdict:** `REQUEST CHANGES`
- **files_read:**
  - Docs & metadata: `SKILL.md` (273 lines), `CHANGES.md` (22), `LICENSE.txt` (202, byte-identical Apache-2.0 to `docx`), `source.json` (90).
  - Code (15 `.py` + 1 `.js` files, **4,905 total lines**, max single file 887 — **passes `R10`**): `scripts/__init__.py` (0), `scripts/add_slide.py` (463), `scripts/apply_theme.js` (107), `scripts/clean.py` (309), `scripts/slide_text.py` (132), `scripts/thumbnail.py` (311), plus `scripts/office/` which is **byte-identical** to `docx/scripts/office/` except line 1's comment URL in `soffice.py` (293).
  - Schemas (39 `.xsd` files, 19,730 lines): byte-identical to `docx/scripts/office/schemas/` (standard OOXML/MCE schemas, clean; same Dublin Core `schemaLocation` notes in `opc-coreProperties.xsd` and byte-0 UTF-8 BOM in the 3 ECMA OPC `.xsd` files).
  - Note on file count: 60 files total (59 excluding `CHANGES.md`).
- **blockers:**
  1. **`scripts/add_slide.py:90-94,100,126,135,141` — Checklist C ("File access stays within the declared scope", path traversal):** `parse_source(source)` only checks `source.startswith("slideLayout") and source.endswith(".xml")`, and otherwise treats `source` as a slide name. `duplicate_slide` performs `shutil.copy2(slides_dir / source, slides_dir / dest)` (and copies `rels_dir / f"{source}.rels"`) with no check against `/`, `\`, `..`, or absolute paths — a traversal/absolute `source` copies any readable file into the deck's `ppt/slides/`. `create_slide_from_layout` likewise accepts e.g. `slideLayout/../...xml` and embeds it into `.rels`. *Fix:* validate `source` (and `after`) with `re.fullmatch(r"(?:slide|slideLayout)\d+\.xml", name)` (or reject path separators/absolute paths and assert `(base_dir / name).resolve().parent == base_dir.resolve()`).
  2. **`scripts/office/validators/base.py:168,195,225,339,437,457,539,594,743,799,859`, `docx.py:81,127,178,199,217,271,345,351,386,426`, `pptx.py:106,107,152,159,260,308,346,392,403,454,499` — Checklist C / `SAFETY.md` §3 T14 (XML entity expansion & local-file entity resolution):** Identical to `docx` — default `lxml.etree.parse`/`fromstring` without `resolve_entities=False, no_network=True, load_dtd=False` on untrusted OOXML XML. *Fix:* use the same shared `SAFE_XML_PARSER` helper across all `lxml.etree` call sites in `base.py`, `docx.py`, and `pptx.py`.
  3. **`source.json:51-75` & `SKILL.md` — `SAFETY.md` §5 (capability declaration accuracy):** `installs_packages` lists only the 5 npm packages and omits the 4 pinned pip packages listed in `SKILL.md:273` (`python-pptx==1.0.2`, `Pillow==11.3.0`, `defusedxml==0.7.1`, `lxml==5.3.0`). `executes_code` omits invoked local binaries (`soffice`/LibreOffice, `gcc` fallback in `soffice.py:169`, `pdftoppm`, `zip`). Also `destructive_actions` claims `"SKILL.md tells the agent to pass --output unless the user asked for an in-place edit"`, which is copied from `docx` — `pptx/SKILL.md` notes `-o` only for `add_slide.py` (line 86) and does not include the same warning for `apply_theme.js` (overwrites `deck.pptx` in place without a 3rd arg, line 29) or `clean.py` (deletes unreferenced files in place, line 28). *Fix:* align `source.json` and add a brief keep-the-original note in `pptx/SKILL.md`.
- **notes:**
  - `CHANGES.md:21` flags offline-pinned versions (`pptxgenjs@3.12.0`, `react-icons@5.4.0`, `react@18.3.1`, `react-dom@18.3.1`, `sharp@0.33.5`, plus pip deps) — run OSV check before final sign-off (`R17`).
  - `scripts/thumbnail.py:191-211`: neither `run_soffice` nor `pdftoppm` passes `timeout=`; line 64 (`cols = min(args.cols, MAX_COLS)`) has no lower bound check (`cols <= 0` causes division/chunk error).
  - `scripts/apply_theme.js`: loads `jszip` safely from beside `pptxgenjs` (no cwd search), validates 6-digit hex colors, escapes XML name characters, and sanitizes control/bidi characters via `shown()` (line 37) before returning XML strings to the model — nice defense! Minor DoS note: `zip.file(name).async("string")` has no decompressed-size cap.
  - `scripts/slide_text.py`: uses `python-pptx`'s `Package.open(path)` cleanly; verify upstream `python-pptx==1.0.2` parser safety if processing untrusted decks, and keep standard prompt-injection caution when reading extracted slide text/notes.
  - `scripts/clean.py`: uses `defusedxml.minidom` and `opc_target` throughout and includes `RefusedToClean` safety guards; no symlink checks inside `unpacked_dir`.
  - `scripts/office/soffice.py` and `SKILL.md` match `CHANGES.md` accurately.
  - No `R1–R9`, `R11–R16`, `R19–R24` issues found. No hidden Unicode, no network imports/calls, no `eval`/`exec`/`shell=True`, no credential reads.
- **summary:** The `pptx` skill is free of malicious code, prompt injection, hidden content, and network activity, and shares the same hardened `soffice.py` as `docx` plus strong design/escaping hygiene in `apply_theme.js` and `clean.py`. Three straightforward fixes are needed before sign-off: constrain `source`/`after` filenames in `add_slide.py` to prevent path traversal into `shutil.copy2`, use a hardened `lxml.etree.XMLParser` across `validators/{base,docx,pptx}.py`, and align `source.json` + `SKILL.md`'s in-place-edit disclosures with the actual scripts.
