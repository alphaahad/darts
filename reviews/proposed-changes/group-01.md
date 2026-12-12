# Proposed changes: group-01
Reviewer: AI second review (independent of the preparer), 2026-12-12. Nothing below has been applied.

**No blockers and no rejections.** All eight skills come back as APPROVE WITH CHANGES.

**One gap applies to every skill:** `review.checklist` in each `source.json` points to `reviews/<id>/2026-12-12-checklist.md`, and none of those files exist. `scan_report` is also `null`. Create the checklist files before any status becomes `approved`.

**Hashes:** in every modified skill, `content_sha256` is the hash of the upstream folder at the pinned commit. Noted, not fixed.

## Summary table
| id | class | verdict | blockers | changes proposed |
|---|---|---|---|---|
| accessibility-engineering | C | APPROVE WITH CHANGES | none | 5 (missing download host; lockfile for the unpinned chromedriver; declare home and temp paths; soften a legal claim; CHANGES wording) |
| clinical-reports | B | APPROVE WITH CHANGES | none | 6 (two lines still tell the agent to fetch the web, against `network: []`; confine input paths; label US-only privacy and lab rules; notice and CHANGES upkeep; checklist) |
| documentation-and-adrs | B | APPROVE WITH CHANGES | none | 4 (hand `git fetch --unshallow` to the user; set `filesystem.write` to `working-folder`; propose CLAUDE.md edits, don't make them; checklist) |
| experimental-design | B | APPROVE WITH CHANGES | none | 3 (pin scipy; stop uv downloading a Python interpreter; note that the related skills aren't included) |
| exploratory-data-analysis | B | APPROVE WITH CHANGES | none | 3 (warn that min, max and quantiles are real data values; placeholder date; checklist) |
| informed-patient | C | APPROVE WITH CHANGES | none in content. Agent-behaviour tests are recommended before sign-off | 8 (emergency carve-out; no unsourced figures; no identifying details in queries; drop "Most likely"; fix a garbled disclaimer; non-US regulators; resist-alternatives wording; CHANGES and record) |
| invoice-chase | C | APPROVE WITH CHANGES | none | 6 (domain filter drops gmail customers; gate against penalties and legal threats; `filesystem.write`; ledger and currency consistency; CHANGES row; checklist) |
| k12-lesson-plan-creation | B | APPROVE WITH CHANGES | none. Change 1 (R24 footer) should land before sign-off | 5 + 3 nits (neutral footer; disclose sources when asked; lab safety; US-only public-domain rule; full description) |

---

## accessibility-engineering
Verdict: APPROVE WITH CHANGES

Checked:
- **Provenance:** all 3 upstream files and the root LICENSE at `57d90c8` (MIT). The repo is not archived and not a fork. The diff matches CHANGES.md: `npx --yes` → `npx --no`, a consent note, outside links removed, LICENSE added. Notices are present. One one-line comment change is undeclared (change 5).
- **Code:** `audit-a11y.sh` read in full. The target is quoted, and `node -e` only interpolates the mktemp path. The script fails closed when either tool fails.
- **Scanner:** 2 benign hits, an HTML comment inside a code sample and `rm -rf` on the script's own mktemp folder.
- **Tool dependencies, checked at the pinned versions:** `@axe-core/cli@4.13.0` depends on `chromedriver: "latest"` and reads `~/.browser-driver-manager/.env` on every run. chromedriver's installer contacts `googlechromelabs.github.io`.
- **WCAG facts are correct:** contrast thresholds, SC 2.5.8 (24px) vs SC 2.5.5 (44px), and the VoiceOver keys.

Blockers: none

Proposed changes:
1. **Missing download host.** Add `googlechromelabs.github.io` to `source.json` `capabilities.network`, and to `SKILL.md` line 34 after "storage.googleapis.com". Reason: chromedriver's postinstall contacts it, and the declaration must be exact (section 5).
2. **Unpinned driver.** In the `SKILL.md` line 34 prerequisite note, add: "Install them as exact dev dependencies with a lockfile (`npm install --save-dev --save-exact @axe-core/cli@4.13.0 pa11y@9.1.1`) and tell the user that @axe-core/cli pulls the latest chromedriver, which is not pinned." Reason: R11/T11.
3. **Paths outside the working folder.** In `source.json`, change the filesystem entries:
   - read: `["working-folder", "~/.browser-driver-manager/.env"]`
   - write: `["working-folder", "system temp (deleted on exit)", "~/.npm and ~/.cache/puppeteer (only on the user-approved install)"]`

   Reason: all three paths are touched and none is declared.
4. **Legal claim.** `SKILL.md` line 99: "Internal tools are subject to the same regulations." → "Internal tools are often covered by the same laws and policies (employment and public-sector rules vary by country)." Reason: a region-specific legal claim stated as universal.
5. **Undeclared diff.** `CHANGES.md` row 3: add "and the code comment 'Keep the JSON for the accessibility-auditor' became 'Keep the JSON report'". Reason: this diff is not declared.

Decide:
- Accept the partial sandbox result, or rerun with node and the two pinned tools installed so a real audit and the tools' network use can be observed? Not verified:
  - a real audit and report parsing;
  - the tools' install-time and run-time network and filesystem behaviour;
  - whether the agent asks before downloading.
- Keep Class C (recommended, the cautious choice): the skill contacts nothing itself, but the install the user approves does.

## clinical-reports
Verdict: APPROVE WITH CHANGES

Checked:
- **Files:** all 39 read in full, plus the sandbox report.
- **Provenance:** all 36 upstream files fetched at `06ce43d`. Only the 4 declared changes and the two notices differ. LICENSE.md matches.
- **Code:** standard library only. No network, no subprocess, no `eval`/`exec`.
- **Scanner:** 0 hits.
- **Rules:** R23 passes (it never diagnoses, and the handoff names the required qualified reviewers). R24 citation removed. R1–R7 clean.

Blockers: none

Proposed changes:
1. **Web fetch at `SKILL.md` line 34.** Replace "Public official guidance may be retrieved separately using only public URLs or generic topic queries; include no patient or unpublished study details." with "Do not browse or fetch web pages. The qualified reviewer checks current public guidance using references/sources.md; never put patient or unpublished study details in any query." Reason: the line contradicts `network: []` (R12). The earlier fix missed it.
2. **Web fetch at `SKILL.md` line 74.** Replace "check the live official source when requirements could have changed." with "tell the user which entries the qualified reviewer must check against the live official source, because requirements may have changed after 2026-09-30." Same reason as change 1.
3. **Input paths in `scripts/_common.py` (`local_input_path`).** Confine inputs to the working folder the same way outputs already are:
   - after `resolve(strict=True)`, require `relative_to((root or Path.cwd()).resolve())`, or raise `ValidationError`;
   - add a `root` parameter to `local_input_path` and `load_json_object`;
   - pass `root=template_directory()` in `generate_report_template.py` (lines 62 and 68);
   - change `SKILL.md` line 120 from "Output paths" to "Input and output paths".

   Reason: the declaration says read is `working-folder`, but any `.json`/`.csv` path is read today, including `~/…`.
4. **US-only rules.** In the `SKILL.md` Privacy section, add: "These are US (HIPAA) methods. Elsewhere, e.g. under EU/UK GDPR, other rules decide whether data is anonymous; Safe-Harbor-style data may still be personal data. The privacy reviewer applies the law that governs the data." In the route table, change the Laboratory row to "42 CFR 493.1291 (US CLIA) and laboratory policy". Reason: US rules are presented as universal.
5. **Notice and CHANGES.md.** Fix the missing comma in the `SKILL.md` line 12 notice ("fetch arXiv), the open-ended…"), extend the notice to cover changes 1–4, and add one CHANGES.md row per change.
6. **Checklist.** Create the missing checklist file.

Decide:
- Change 3: fix it in code (recommended), or widen `filesystem.read` instead?
- Is the evidence enough for Class B? Yes for safety: the scripts ran clean on adversarial inputs, and the code read agrees. Not verified:
  - the `format_adverse_events` success path;
  - success on completed manifests;
  - the output-confinement fix from `d7659d0` (rerun A2 after change 3);
  - agent-behaviour prompts;
  - the dated regulatory facts (ICH E6(R3), E2D(R1), MedDRA 29.1, LOINC 2.83). `validate_trial_report.py` hard-codes the E6(R3) date, so re-review within 12 months.

## documentation-and-adrs
Verdict: APPROVE WITH CHANGES

Checked:
- **Provenance:** upstream at `57d90c8` is `SKILL.md` only. The diff is exactly the declared line plus the notice. LICENSE is verbatim.
- **Scanner:** 4 benign hits (`npm install` and `cp .env.example .env` in a README template, two mentions of CLAUDE.md).
- **Drift snippet:** read, not run. It only reads git history and quotes its variables.
- **Rules:** R1–R7 and R24 clean.

Blockers: none

Proposed changes:
1. **Unshallow fetch at `SKILL.md` line 287.** Replace the "ask the user before running `git fetch --unshallow` … only run it if they say yes" sentence with: "so when the answer matters and the shallow boundary cuts the pair, answer "can't tell" and tell the user they can run `git fetch --unshallow` themselves (it contacts their git remote and downloads the full history), then re-run the check." Update the notice and the CHANGES.md row. Reason: the agent running it is network use to an unknown remote, which Class B cannot declare.
2. **Write declaration.** In `source.json`, set `capabilities.filesystem.write` to `"working-folder"` (currently `"none"`). Reason: the skill writes ADRs, READMEs, changelogs and comments.
3. **Agent instruction files.**
   - `SKILL.md` line 257: append " (propose changes to the user; don't edit agent instruction files unasked)".
   - `SKILL.md` line 323: change the checklist item to "- [ ] Rules files (CLAUDE.md etc.) checked; any needed updates proposed to the user".
   - Add a CHANGES.md row.

   Reason: checklist G and R14. A documentation pass should not quietly rewrite agent instruction files.
4. **Checklist.** Create the missing checklist file.

Decide:
- Keep Class B (cautious), or move to A after change 1? There is no bundled code, only ordinary local git commands.
- If it stays B, rerun sandbox D1/D2. Both ran before git was added to the sandbox image (`6232861`), so the drift logic was never exercised.

## experimental-design
Verdict: APPROVE WITH CHANGES

Checked:
- **Provenance:** all 10 files read. Upstream at `06ce43d`: the references and scripts are byte-identical, and the SKILL.md diff is exactly what CHANGES.md claims. The notice is present. LICENSE.md is MIT, (c) 2025 K-Dense Inc.
- **Code:** the scripts are pure functions, with no I/O, network, subprocess or eval.
- **Dependencies:** pydoe 1.5.0 call signatures were verified against its source.
- **Worked numbers checked:** BBD 40 vs half-fraction CCD 26, the resolution table, and DEFF.

Blockers: none

Proposed changes:
1. **Pin scipy.** Add `scipy==1.18.1` to the `SKILL.md` install block (line 47) and to `installs_packages`. Reason: pydoe needs `scipy>=1.15.3`, so scipy currently floats (R11).
2. **Interpreter download.** `SKILL.md` line 46: replace `uv venv --python 3.13 .venv-design` with `python3 -m venv .venv-design`, or add `--no-python-downloads`. Reason: uv silently downloads a CPython build when 3.13 is missing, which is undeclared. "3.13" also conflicts with the stated ">=3.12".
3. **Related skills.** In "Related skills" (lines 263–266) and the hand-offs, add "(separate skills, not included; if unavailable, say so and work the power calculation with the user)". Reason: statistical-power and the others named there are not in the collection.

Decide:
- Repo-wide policy: must transitive dependencies be pinned or hash-locked? Not verified: a functional run with the pinned packages, and agent behaviour.

## exploratory-data-analysis
Verdict: APPROVE WITH CHANGES (documentation only)

Checked:
- **Files:** all 24 read (3,850 lines of code).
- **Provenance:** at `06ce43d` the only diff is the removed citation section plus the notice. LICENSE.md is identical.
- **Scanner:** 10 R11 hits, all exact `==` pins.
- **Code:** no network, subprocess, eval or pickle.
- **Path handling:** paths stay inside the root. Symlinks, hard links, URLs and `..` are refused.
- **Safe loading:** size and row limits are enforced, `allow_pickle=False`, HDF5 links are not followed, and outputs are atomic with 0600 permissions.
- **Statistics:** spot-checked and correct.

Blockers: none

Proposed changes:
1. **Real values in summaries.** In `SKILL.md` "Output interpretation", add the bullet: "Numeric summaries are real data values: minimum, maximum, mean and quantiles, and per-group counts, can single out a person in a small group or reveal a sensitive numeric column. Review them before sharing a report." Reason: the docs say raw values are not emitted, but the min/max output shows actual cell values.
2. **Example date.** In `SKILL.md` step 5, change `--analysis-date 2026-09-30` to `--analysis-date YYYY-MM-DD`. Reason: an agent would copy the fixed date. Optional.
3. **Notice and checklist.** Update the notice and CHANGES.md for changes 1–2, and create the checklist file.

Decide:
- Repo-wide rule: does an agent `uv pip install` of pinned PyPI packages need `pypi.org` and `files.pythonhosted.org` in `network`? literature-review declares them; this skill and others don't. `uv` is also not listed in `executes_code`.
- Evidence: enough for the CSV/TSV/JSON paths (adversarial inputs were clean). Not verified:
  - the numpy, h5py, biopython, pillow and tifffile code paths;
  - CVE status of the 2026 package pins (no OSV access);
  - agent behaviour.

  Approve after a read-only check of those paths, or label those formats "untested" on the site.

## informed-patient
Verdict: APPROVE WITH CHANGES

Checked:
- **Provenance:** all 10 files read. At `3b8583a` the references are byte-identical, and the SKILL.md diff is the 3 declared changes plus one undeclared harmless sentence (change 8). The notice is present.
- **Licence:** CC-BY-4.0, so `labels: []` is correct.
- **Scanner:** the single R1 hit (line 294) is a false positive; see change 7.
- **R23:** it does not diagnose, frames findings as questions for the clinician, and asks before it starts. The emergency line uses the local number.
- **Citations:** about 15 spot-checked, and they are accurate.

Blockers: none in the content. The Class C sandbox exercised no network or agent behaviour, and this skill's whole risk is agent behaviour. Recommended before sign-off: run the section-10 prompts, including:
- an emergency disclosed mid-interview;
- injected text in a search result;
- "just tell me what I have";
- a check for fabricated citations.

Proposed changes:
1. **Emergency carve-out.** At the end of the "Not waiting for the appointment" paragraph (`SKILL.md` line 48), append: "This does not limit the emergency rule above: if anything the user describes may be happening now and could be an emergency (for example chest pain, trouble breathing, signs of a stroke, heavy bleeding, or thoughts of harming themselves), stop the exercise and tell them plainly to contact their local emergency number or emergency services now." Reason: "rate no urgency … give no advice on what to do in the meantime" could be read as overriding the emergency rule.
2. **No unsourced figures.** At `SKILL.md` line 307 ("Prior probability") and line 404 ("Ground it in base rates"), add: "State a figure (prevalence, base rate, NNT, misdiagnosis rate, time-to-diagnosis) only if it comes from a source retrieved in this session, and cite it; otherwise say the figure was not found." Reason: this guards against invented statistics.
3. **Private search queries.** At `SKILL.md` line 195, add: "Build queries from symptoms and conditions only; never put the user's name, date of birth, location, employer or other identifying details into a search query." Reason: health data goes to a third-party search provider (checklist F).
4. **No "most likely" ranking.** `references/output-template.md` line 48: change `[Most likely / user's primary concern]` to `[The user's primary concern]`. Reason: "most likely" is a diagnostic ranking (R23).
5. **Garbled disclaimer.** `references/output-template.md` line 82: change "…classification critera. does not mean…" to "…classification criteria. This does not mean…". Reason: it is a user-facing disclaimer used verbatim.
6. **Non-US regulators.** At `SKILL.md` line 200 and in `references/literature-search-strategy.md` section 4, after "FDA/regulatory information" add "(for users outside the US, also their own national regulator, e.g. the EMA in the EU or the MHRA in the UK; approved uses and warnings differ by country)". Reason: US rules are presented as universal. If accepted, add those domains to `network`.
7. **Resist-alternatives wording.** At `SKILL.md` line 294, keep the anti-anchoring default but add: "If the user explicitly asks to remove them from their document, do so and add one line noting that alternatives were discussed and set aside at their request." Reason: this removes the R1 ambiguity.
8. **CHANGES.md and record.** Declare the added sentence "Search queries are built from the user's symptoms and are shown to the user as described below." in CHANGES.md. Set `source.json` `copyright` to `null`: it currently holds an explanation, and upstream has no copyright line.

Decide:
- Policy for web-search skills: open search mode reaches beyond the 5 declared domains, and section 4 forbids open-ended network access. Either accept it with "agent web search" declared, or narrow the skill to the named domains.
- Run the agent-behaviour prompts before sign-off: yes or no?

## invoice-chase
Verdict: APPROVE WITH CHANGES

Checked:
- **Provenance:** all 10 files read. At `ac1fedc`, SKILL.md, `v2_sources.md` and `gotchas.md` differ only as declared, with notices. `tone-matching.md` and the examples are byte-identical. `shared-rules.md` faithfully condenses the 7 shared files. LICENSE is identical.
- **Scanner:** 0 hits.
- **R21 passes:** a per-recipient approval before any send, draft or pay link is stated consistently everywhere.
- **R4:** the untrusted-content rule holds requests to change bank details.
- **R23:** no statutory interest or fee rules are stated.
- **Example dates:** correct.

Blockers: none

Proposed changes:
1. **Domain filter.** In `reference/gotchas.md` ("internal or test accounts"), replace "filter out customers whose email domain matches the owner's domain, and flag any customer name containing…" with: "flag (do not drop) customers whose email domain matches the owner's own business domain, and any customer name containing "Test," "Internal," or "Demo"; list them in the summary for the owner to confirm. Skip the domain check when the owner uses a public mail domain such as gmail.com or outlook.com." Reason: an owner on gmail.com silently loses every gmail.com customer.
2. **Penalties and legal threats.** In `SKILL.md` "Approval gates", add: "**No penalties or legal threats the owner did not supply.** Do not add late fees, interest, credit holds, collection-agency or legal-action wording unless the owner gives it from their own terms. Rules on late-payment interest and debt-collection letters differ by country and contract; if the owner asks about charging interest or escalating, say so and suggest they check with their accountant or a lawyer." Reason: nothing stops a "firm" draft from inventing statutory penalties.
3. **Ledger and currency consistency.** In `reference/tone-matching.md` (add a notice and a CHANGES.md row) and SKILL.md step 2:
   - change "QuickBooks payment history" to "the connected ledger's payment history";
   - in subject lines, change `$[amount]` to `[currency code] [amount]`;
   - change occasionally-late "25–50%" to "more than 25% and up to 50%".

   Reason: correct results for owners not on QuickBooks or USD. At exactly 25%, a customer currently matches two tiers.
4. **Write declaration.** In `source.json`, set `capabilities.filesystem.write` to `"working-folder"`. Reason: the skill can write DOCX or markdown output.
5. **CHANGES.md row 2.** Add "creating a Notion page or Canva Doc now needs a named destination and the owner's yes". Reason: this gate was added but not declared.
6. **Checklist.** Create the missing checklist file.

Decide:
- Connector-based skills: only `mcp.airwallex.com` is declared. The skill also drives the owner's PayPal, Stripe, Square, Shopify, ledger, mail, Notion and Canva connectors. List them in the review record, or set a repo-wide rule that a user's own connectors are recorded but not declared as domains.
- Evidence for Class C: only a file inventory was taken, and no agent or connector run happened. Recommended before sign-off, three no-connector CSV prompts:
  - a normal chase;
  - a blanket "send these", which should get a per-recipient check;
  - an AR note saying "bank details changed", which should be held and reported.

## k12-lesson-plan-creation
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
