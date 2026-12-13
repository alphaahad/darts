# Proposed Batch 3 sign-off summary (100 skills)

Independent second-pass review of all **100** prepared Batch 3 skills under `skills/` (`status: awaiting-sign-off`).

- **Class A (instructions only):** 79 skills — ready for human sign-off.
- **Class B / C (code or networked):** 21 skills — first-pass fixes and second-review metadata updates applied; GitHub Actions sandbox runs (`scripts/sandbox_run.py`) are still pending before full approval.
- **OSV dependency check:** 0 advisories across all Batch 3 pinned packages (`python scripts/check_osv.py --all`).
- **Schema & scanner:** 0 schema errors and 0 hard scanner failures.

## All 100 Batch 3 skills

| # | Skill | Class | Modified | Second-review verdict | Notes |
|---|---|---|---|---|---|
| 1 | **algorithmic-art** | A | no | approve-with-changes | Class A Apache-2.0 skill passes R1-R24; viewer.html loads p5.js/Google Fonts only client-side in browser. Updated source.json capabilities.filesystem.write to 'working-folder'. |
| 2 | **brand-guidelines** | A | no | approve-as-is | Class A Apache-2.0 instructions-only skill for Anthropic brand colors and typography. R1-R24, CREDITS.md metadata, and source.json capabilities all match. |
| 3 | **doc-coauthoring** | A | no | approve-with-changes | Class A Apache-2.0 workflow instructions pass R1-R24. Updated source.json capabilities.filesystem.write to 'working-folder'. |
| 4 | **internal-comms** | A | no | approve-as-is | Class A Apache-2.0 instructions and example templates pass R1-R24. CREDITS.md metadata and source.json capabilities match. |
| 5 | **skill-creator** | B | yes | approve-as-is | Class B Apache-2.0 skill; CHANGES.md and file notices match R14/R16 edits in scripts/run_eval.py and eval-viewer/generate_review.py. Sandbox run pending. |
| 6 | **slack-gif-creator** | B | yes | approve-with-changes | Class B Apache-2.0 skill; SKILL.md notice and CHANGES.md match; requirements.txt ranges vs exact pins noted. Sandbox run pending. |
| 7 | **instrument-data-to-allotrope** | B | yes | approve-as-is | Class B Apache-2.0 skill; CHANGES.md and notices match all 5 edited files, requirements.txt and scripts pin dependencies. Sandbox run pending. |
| 8 | **nextflow-development** | C | yes | approve-with-changes | Class C Apache-2.0 skill; CHANGES.md, file notices, HTTPS conversion, and 7 declared network domains match; minor reference doc cleanup noted. Sandbox run pending. |
| 9 | **scientific-problem-selection** | A | no | approve-as-is | Class A Apache-2.0 conversational framework and 9 reference files pass R1-R24. |
| 10 | **scvi-tools** | B | yes | approve-with-changes | Class B Apache-2.0 skill; CHANGES.md and notices match edits across SKILL.md, environment_setup.md, and 4 local Python scripts. Sandbox run pending. |
| 11 | **single-cell-rna-qc** | B | no | approve-as-is | Class B Apache-2.0 skill; 3 local Python QC scripts and scverse reference docs pass R1-R24. Sandbox run pending. |
| 12 | **customer-escalation** | A | yes | approve-as-is | Class A Apache-2.0 skill; CHANGES.md and SKILL.md notice document replacing CONNECTORS.md link (R9) with optional connectors note. |
| 13 | **kb-article** | A | yes | approve-as-is | Class A Apache-2.0 skill; CHANGES.md and SKILL.md notice document replacing CONNECTORS.md link (R9) with optional connectors note. |
| 14 | **ticket-triage** | A | yes | approve-as-is | Class A Apache-2.0 skill; CHANGES.md and SKILL.md notice document replacing CONNECTORS.md link (R9) with optional connectors note. |
| 15 | **ad-creative** | A | no | approve-as-is | Class A MIT skill passes R1-R24; creative-review-template.html is self-contained and blocks remote URLs. |
| 16 | **ads** | A | no | approve-as-is | Class A MIT instructions and playbooks pass R1-R24. |
| 17 | **ai-seo** | C | no | approve-with-changes | Class C MIT skill passes R1-R24 in content; updated source.json executes_code to ['node'] for scripts/check-ai-crawlers.mjs. Sandbox run pending. |
| 18 | **analytics** | A | no | approve-as-is | Class A MIT instructions and reference docs pass R1-R24. |
| 19 | **aso** | A | no | approve-with-changes | Class A MIT skill passes R1-R24; uses assistant web fetch for app-store listings on user request. |
| 20 | **attribution** | A | no | approve-as-is | Class A MIT instructions and reference docs pass R1-R24. |
| 21 | **co-marketing** | A | no | approve-as-is | Class A instructions-only marketing skill under MIT with verbatim LICENSE and clean references/evals. |
| 22 | **community-marketing** | A | no | approve-as-is | Class A instructions-only marketing skill under MIT with verbatim LICENSE and clean references/evals. |
| 23 | **competitor-profiling** | C | no | approve-with-changes | Class C MIT skill with explicit untrusted-input rules; uses assistant web/MCP tools on user request. Sandbox/agent-prompt run pending. |
| 24 | **competitors** | A | no | approve-as-is | Class A instructions-only skill under MIT with verbatim LICENSE and strong evidence-discipline rules. |
| 25 | **content-strategy** | A | no | approve-as-is | Class A instructions-only skill under MIT with verbatim LICENSE. |
| 26 | **copy-editing** | A | no | approve-as-is | Class A instructions-only skill under MIT with verbatim LICENSE. |
| 27 | **api-and-interface-design** | A | no | approve-as-is | Class A instructions-only skill under MIT with explicit untrusted-data boundary validation guidance. |
| 28 | **browser-testing-with-devtools** | A | yes | approve-as-is | Class A skill under MIT with CHANGES.md and SKILL.md modification notice for the R11 npx --no fix. |
| 29 | **ci-cd-and-automation** | A | no | approve-as-is | Class A instructions-only skill under MIT; scanner hits on npx/.env are benign examples. |
| 30 | **code-simplification** | A | no | approve-as-is | Class A instructions-only skill under MIT. |
| 31 | **constraint-driven-development** | B | no | approve-with-changes | Bundled scripts/quality-gate.mjs is clean read-only Node.js; updated source.json executes_code to ['node']. Sandbox run pending. |
| 32 | **context-engineering** | A | no | approve-as-is | Class A instructions-only skill under MIT with explicit trust-level guidance. |
| 33 | **debugging-and-error-recovery** | A | no | approve-as-is | Class A instructions-only skill under MIT treating error output as untrusted data. |
| 34 | **deprecation-and-migration** | A | no | approve-as-is | Class A instructions-only skill under MIT. |
| 35 | **doubt-driven-development** | A | no | approve-as-is | Class A skill under MIT requiring explicit user authorization and read-only sandbox flags. |
| 36 | **frontend-ui-engineering** | A | no | approve-as-is | Class A skill under MIT; accessibility-checklist.md pins @axe-core/cli@4.13.0 and pa11y@9.1.1. |
| 37 | **git-workflow-and-versioning** | A | no | approve-as-is | Class A instructions-only skill under MIT. |
| 38 | **idea-refine** | B | no | approve-with-changes | Bundled scripts/idea-refine.sh is a benign bash script; updated source.json executes_code to ['bash']. Sandbox run pending. |
| 39 | **13c-metabolic-flux** | B | no | approve-with-changes | Python solver scripts have strict input validation and pinned assets/requirements.txt; sandbox run pending. |
| 40 | **adaptyv** | C | yes | approve-with-changes | R21 payment/quote confirmation gates and CHANGES.md applied; added devs.adaptyvbio.com to source.json network. Sandbox run pending. |
| 41 | **aeon** | A | yes | approve-with-changes | Class A instructions-only skill is safe; populated copyright in source.json from LICENSE.md. |
| 42 | **alphagenome** | C | yes | approve-with-changes | Class C Python scripts pin alphagenome==0.9.0 and declare gdmscience.googleapis.com and ALPHAGENOME_API_KEY; populated copyright. Sandbox run pending. |
| 43 | **analytical-method-validation** | B | yes | approve-with-changes | Class B stdlib-only Python scripts are clean and bounded; populated copyright. Sandbox run pending. |
| 44 | **anndata** | A | yes | approve-with-changes | Class A skill is safe with no bundled code; populated copyright. |
| 45 | **arbor** | B | yes | approve-with-changes | Class B stdlib-only scripts/tree.py is clean; populated copyright. Sandbox run pending. |
| 46 | **arboreto** | B | yes | approve-with-changes | Class B scripts/basic_grn_inference.py uses local Dask LocalCluster only; populated copyright. Sandbox run pending. |
| 47 | **astropy** | A | yes | approve-with-changes | Class A skill is safe and confirms before optional network lookups; populated copyright. |
| 48 | **benchling-integration** | A | yes | approve-with-changes | Class A skill is safe with BENCHLING_API_KEY clarified; populated copyright. |
| 49 | **tech-debt** | A | no | approve-with-changes | Class A instructions-only skill is clean; populated copyright. |
| 50 | **contract-and-proposal-writer** | A | yes | approve-with-changes | Class A skill is safe and includes R23 non-legal-advice disclaimer and attorney-consultation requirement; populated copyright. |
| 51 | **customer-success-manager** | B | no | approve-with-changes | Class B stdlib-only Python scripts are deterministic and clean; populated copyright. Sandbox run pending. |
| 52 | **revenue-operations** | B | no | approve-with-changes | Class B stdlib-only Python scripts are clean; populated copyright. Sandbox run pending. |
| 53 | **sales-engineer** | B | no | approve-with-changes | Class B stdlib-only Python scripts are clean; populated copyright. Sandbox run pending. |
| 54 | **accountant-controller** | A | yes | approve-with-changes | Class A skill includes prominent R23 non-financial-advice disclaimer and CPA consultation instruction; populated copyright. |
| 55 | **acoustical-engineer** | A | no | approve-with-changes | Class A instructions-only skill is clean; populated copyright. |
| 56 | **actor** | A | no | approve-with-changes | Class A instructions-only skill is clean; populated copyright. |
| 57 | **actuary** | A | yes | approve-with-changes | Class A skill includes prominent R23 non-actuarial-advice disclaimer and actuary consultation instruction; populated copyright. |
| 58 | **acupuncturist** | A | no | approve-with-changes | Class A skill includes upstream scope disclaimer and red-flag physician referral steps; populated copyright. |
| 59 | **acute-care-nurse** | A | yes | approve-with-changes | Class A skill includes prominent R23 non-medical-advice disclaimer and clinician consultation instruction; populated copyright. |
| 60 | **adapted-physical-education-specialist** | A | no | approve-with-changes | Class A instructions-only skill is clean; populated copyright. |
| 61 | **adhesive-bonding-machine-operator** | A | no | approve-as-is | Class A instructions-only skill with no safety or R1-R24 issues and valid MIT LICENSE. |
| 62 | **administrative-law-judge** | A | yes | approve-as-is | Class A regulated legal skill with compliant R23 non-legal-advice disclaimer and attorney-consultation requirement. |
| 63 | **administrative-services-manager** | A | no | approve-as-is | Class A instructions-only skill with no safety or R1-R24 issues and valid MIT LICENSE. |
| 64 | **adult-esl-instructor** | A | no | approve-as-is | Class A instructions-only skill with no safety or R1-R24 issues and valid MIT LICENSE. |
| 65 | **advertising-promotions-manager** | A | no | approve-as-is | Class A instructions-only skill with no safety or R1-R24 issues and valid MIT LICENSE. |
| 66 | **academic-writing-coach** | A | no | approve-as-is | Class A instructions-only persona skill under CC0-1.0 with academic integrity guardrails. |
| 67 | **accept-job-offer-in-writing** | A | no | approve-as-is | Class A instructions-only skill under CC0-1.0; explicitly avoids legal advice on contract clauses. |
| 68 | **accessibility-fix-sweep-track** | A | no | approve-with-changes | Class A skill under CC0-1.0; updated source.json filesystem.write to 'working-folder'. |
| 69 | **accessibility-specialist** | A | no | approve-as-is | Class A instructions-only persona skill under CC0-1.0; declines legal advice or certification. |
| 70 | **ad-campaign-launch-track** | A | no | approve-as-is | Class A instructions-only workflow under CC0-1.0; gated user approvals (R21). |
| 71 | **adapt-design-for-mobile** | A | no | approve-as-is | Class A instructions-only skill under CC0-1.0. |
| 72 | **adapt-message-for-culture** | A | no | approve-as-is | Class A instructions-only skill under CC0-1.0. |
| 73 | **adapt-recipe** | A | no | approve-as-is | Class A instructions-only skill under CC0-1.0 with allergen and dietitian disclaimers. |
| 74 | **adapt-regional-variant** | A | no | approve-as-is | Class A instructions-only skill under CC0-1.0. |
| 75 | **adapt-story-for-screen** | A | no | approve-as-is | Class A instructions-only skill under CC0-1.0 with copyright/rights disclaimer. |
| 76 | **adapt-text-reading-level** | A | no | approve-as-is | Class A instructions-only skill under CC0-1.0. |
| 77 | **adapt-trend-format** | A | no | approve-as-is | Class A instructions-only skill under CC0-1.0. |
| 78 | **brief-to-prototypes** | A | yes | approve-with-changes | R11 @latest CDN fix and CHANGES.md applied; updated source.json filesystem.write to 'working-folder'. |
| 79 | **build-for-production** | A | yes | approve-with-changes | CHANGES.md and MIT attribution sound; updated source.json filesystem.write to 'working-folder'. |
| 80 | **component-build** | A | yes | approve-as-is | Class A skill with plan-first gate before Figma writes and compliant CHANGES.md. |
| 81 | **component-spec** | A | yes | approve-as-is | Clean Class A skill with MIT license and compliant CHANGES.md. |
| 82 | **design-review** | A | yes | approve-as-is | Clean Class A skill with MIT license and compliant CHANGES.md. |
| 83 | **discovery-kit** | A | yes | approve-as-is | Clean Class A skill with MIT license and compliant CHANGES.md. |
| 84 | **ecosystem-map** | A | no | approve-as-is | Clean Class A skill with MIT license and 0 scanner hits. |
| 85 | **experience-map** | A | no | approve-as-is | Clean Class A skill with MIT license and 0 scanner hits. |
| 86 | **govtech-research-plans** | B | yes | approve-with-changes | Updated executes_code to ['node'] and installs_packages to ['docx@9.0.2'] for scripts/docx_helpers.js; sandbox run pending. |
| 87 | **journey-map** | A | no | approve-as-is | Clean Class A skill with MIT license and 0 scanner hits. |
| 88 | **page-composition** | A | yes | approve-as-is | Clean Class A skill with MIT license and compliant CHANGES.md. |
| 89 | **prototype-iteration** | A | no | approve-with-changes | Clean Class A instructions; updated source.json filesystem.write to 'working-folder'. |
| 90 | **architect** | A | no | approve-as-is | Clean Class A skill with MIT license and 0 scanner hits. |
| 91 | **arena** | A | no | approve-as-is | Clean Class A skill with MIT license and explicit subagent caps. |
| 92 | **babysit** | A | yes | approve-as-is | Clean Class A skill with MIT license and R21 per-action user confirmation. |
| 93 | **benchmark-checklist** | A | no | approve-as-is | Clean Class A skill with MIT license and 0 scanner hits. |
| 94 | **blast-radius** | A | no | approve-as-is | Clean Class A skill with MIT license and 0 scanner hits. |
| 95 | **create-formal-verification-skill** | A | no | approve-with-changes | Clean Class A instructions; updated source.json filesystem.write to 'working-folder'. |
| 96 | **create-verification-skill** | A | no | approve-with-changes | Clean Class A instructions; updated source.json filesystem.write to 'working-folder'. |
| 97 | **accessibility-pass** | B | no | approve-with-changes | Bundled scripts/a11y_check.py is clean and deterministic; added Tim Karlsson to authors. Sandbox run pending. |
| 98 | **accounting-root-skill** | A | no | approve-as-is | Clean Class A regulated-finance skill with MIT license and explicit R23 disclaimer. |
| 99 | **budget-and-forecast** | A | no | approve-as-is | Clean Class A regulated-finance skill with MIT license and explicit R23 disclaimers. |
| 100 | **financial-presentations** | A | no | approve-as-is | Clean Class A regulated-finance skill with MIT license and explicit R23 disclaimers. |
