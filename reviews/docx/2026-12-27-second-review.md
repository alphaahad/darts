# Second review: `docx`

- Reviewer: independent AI second review (`research` subagent, Mega Office, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `docx`

- **id:** `docx`
- **risk_class_declared:** `B`
- **risk_class_recommended:** `B` (local Python/Node scripts + LibreOffice/`gcc` shim fallback; no runtime network calls; pinned fallback installs require user approval)
- **verdict:** `REQUEST CHANGES`
- **files_read:**
  - Docs & metadata: `SKILL.md` (96 lines), `CHANGES.md` (23), `LICENSE.txt` (202, Apache-2.0, unfilled appendix placeholder noted in `CHANGES.md`), `source.json` (85).
  - Code (15 `.py` files, **4,401 total lines**, max single file 887 — **passes `R10`**): `scripts/__init__.py` (1), `scripts/accept_changes.py` (139), `scripts/comment.py` (368), `scripts/merge_runs.py` (310), `scripts/office/soffice.py` (293), `scripts/office/validate.py` (216), `scripts/office/helpers/__init__.py` (129), `scripts/office/helpers/pptx_chart.py` (283), `scripts/office/helpers/pptx_slide.py` (100), `scripts/office/helpers/pptx_theme.py` (114), `scripts/office/validators/__init__.py` (15), `scripts/office/validators/base.py` (887), `scripts/office/validators/docx.py` (519), `scripts/office/validators/pptx.py` (549), `scripts/office/validators/redlining.py` (478).
  - XML templates (5 files, 3 lines each, clean namespace declarations only): `scripts/templates/{comments,commentsExtended,commentsExtensible,commentsIds,people}.xml`.
  - Schemas (39 `.xsd` files, 19,730 lines under `scripts/office/schemas/`): standard ECMA-376 / ISO-IEC 29500-4:2016 / Microsoft OOXML / MCE schemas; all contain `<xs:schema>`/`<xsd:schema>`, zero `<!DOCTYPE`/`<!ENTITY`/`<script`/`javascript:`, zero suspicious comments, zero symlinks. Spot-checked `opc-coreProperties.xsd` (lines 7–10 import Dublin Core HTTP `schemaLocation` URLs; blocked at runtime by lxml's default `no_network=True`, matching `base.py:29` ignore entry) and `mc.xsd` (standard docx4j-derived minimal MCE schema). Leading UTF-8 BOM (`0xFEFF`) at byte 0 only in `opc-contentTypes.xsd`, `opc-coreProperties.xsd`, `opc-relationships.xsd`.
  - Note on file count: 63 files total (62 excluding `CHANGES.md`).
- **blockers:**
  1. **`scripts/office/validators/base.py:168,195,225,339,437,457,539,594,743,799,859`, `docx.py:81,127,178,199,217,271,345,351,386,426`, `pptx.py:106,107,152,159,260,308,346,392,403,454,499` — Checklist C / `SAFETY.md` §3 T14 (XML entity expansion & local-file entity resolution):** All call `lxml.etree.parse(...)` or `lxml.etree.fromstring(...)` with lxml's default parser (`resolve_entities=True` in `lxml==5.3.0`), whereas `comment.py`, `merge_runs.py`, `validate.py`, `redlining.py`, and `soffice.py` all use `defusedxml`. On untrusted OOXML input (`SKILL.md:58`), internal DTD subsets can trigger entity expansion DoS or resolve local `file://` general entities, with parsed text/attribute previews echoed to stdout (e.g., `docx.py:94-102,135,283`, `pptx.py:356`). *Fix:* define one shared parser in `base.py` (`SAFE_XML_PARSER = lxml.etree.XMLParser(resolve_entities=False, no_network=True, load_dtd=False, dtd_validation=False)`) and pass `parser=SAFE_XML_PARSER` to every `lxml.etree.parse`/`fromstring` call (including `_load_schema` at `base.py:21`).
  2. **`source.json:51-66` — `SAFETY.md` §5 (incomplete capability declaration):** `installs_packages` lists only `["docx@9.0.2"]` and omits the pinned Python packages stated in `SKILL.md:96` and `CHANGES.md:13` (`defusedxml==0.7.1`, `lxml==5.3.0`). `executes_code` lists `["python", "node"]` without noting invoked local binaries (`soffice`/LibreOffice, `gcc` conditional fallback in `soffice.py:169`, `pandoc`, `pdftoppm`, `zip`). *Fix:* add `defusedxml==0.7.1`, `lxml==5.3.0` to `installs_packages` (or explicitly note they are preinstalled/user-approved pip deps) and document the invoked local CLI tools in `source.json`.
- **notes:**
  - `CHANGES.md:22` flags offline-pinned versions (`docx@9.0.2`, `defusedxml==0.7.1`, `lxml==5.3.0`) — run OSV check before final sign-off (`R17`).
  - `scripts/accept_changes.py:138`: `if "Error" in message:` causes exit code 1 if the user's input or output filename contains `"Error"`; check `message.startswith("Error:")` instead.
  - `scripts/accept_changes.py:57-79`: unlike `soffice.py`'s `_without_outside_links` (which only runs for `_DRAWN_FORMATS`), `accept_changes.py` opens the `.docx` directly in LibreOffice with a fresh profile/macro; consider running external-link stripping or documenting the risk.
  - `scripts/office/soffice.py:105-137` and `helpers/__init__.py:85-95` (`safe_extract`): symlink and path-traversal checks are solid, and `_cut_outside_links` rewrites non-http(s)/mailto external `.rels` targets to `about:blank` (note: `_without_outside_links` caps `.rels` reads at 32 MiB, while zip-member streaming and `safe_extract` have no total decompressed-size cap — minor zip-bomb DoS risk).
  - `scripts/office/soffice.py` & `scripts/accept_changes.py` & `SKILL.md` all match their `CHANGES.md` entries and carry proper modification notices.
  - `scripts/office/helpers/__init__.py:122-125`: `os.umask(0)` temporarily in `rezip` (fine for single-threaded CLI, non-thread-safe in general).
  - No `R1–R9`, `R11–R16`, `R19–R24` issues found. No hidden Unicode, no network imports/calls, no `eval`/`exec`/`shell=True`, no credential reads.
- **summary:** The `docx` skill is clean of malicious behavior, injection, hidden content, and network access, and the Skilling hardening in `soffice.py` (private `0o700` shim dir with `atexit` cleanup, private LibreOffice profile, external-link stripping) and `accept_changes.py` (private profile, honest timeout error) matches `CHANGES.md`. Two fixable issues block sign-off: the validator modules still parse untrusted OOXML XML with default `lxml.etree` (`resolve_entities=True`), and `source.json` omits the pinned Python packages and invoked local binaries.
