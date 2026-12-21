# Second review: `substack-notes-scraper`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.
- Files read:

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 186 | yes |
| `CHANGES.md` | 11 | yes |
| `LICENSE` | 21 | yes |
| `source.json` | 74 | yes (separately, for provenance/capability metadata) |

Also read: `reviews/substack-notes-scraper/2026-12-18-scan.json`; re-scanned with `python -I scripts/scan_skill.py skills/substack-notes-scraper` (0 hard failures; 0 hits; domains `substack.com`, `github.com` from the notice).

- Risk class: C declared; **B** is the right class. The only network use is read-only `WebFetch` of a public Substack page (SAFETY.md §4: read-only use of the built-in fetch stays Class A), plus Python code the agent writes to build the `.xlsx` in the working folder (Class B). Over-classifying is not a safety problem; recorded as a note.
- Verdict: REQUEST CHANGES
- Blockers:
  1. **Dependency not declared and not pinned (SAFETY.md §5, checklist D, R11 risk).** Step 8 (line 124) requires Python's `openpyxl`, but `capabilities.installs_packages` is `[]` and the instructions never say how to obtain it or how to behave if it is missing. An agent that finds it absent will most likely run an unpinned `pip install openpyxl` (or `pandas`), which is R11. Fix: declare a pinned package (e.g. `openpyxl==3.1.5`) in `installs_packages` and add an instruction to install that exact version only if missing (or state "must already be installed").
- Notes:
  - Provenance: MIT licence verbatim, matches `source.json` (Copyright (c) 2026 Mohit Aggarwal); commit `37d4b5ba…` pinned; modified per `CHANGES.md` (promotional line with the author's `mohitagw15856.github.io` link removed — confirmed absent from the current file; scan hit was against the pre-modification copy).
  - Instructions are clean: no override/hide/skip text, no reviewer-directed text, no hidden/encoded content, no fetch-and-obey.
  - The anti-patterns are sound: "Do not attempt to access private or subscriber-only notes — this skill is for public Notes content only" (line 177), 2-second rate limit and backoff on rate-limit responses (lines 93, 175), don't hallucinate/export silently if the page failed (line 168). Only public page content is read; the workbook is written inside the working folder, matching `filesystem.write`.
  - Line 12 ("Credit: Originally created by a Substack newsletter author — adapted and extended for this library") is vague and slightly inconsistent with the named author in `source.json`; cosmetic.
  - The pagination loop (step 3) is bounded by date window / no-new-content, so no unbounded loop; no code is bundled, so the agent writes the script fresh each run — acceptable for Class B but means the only executable code is model-generated from the instructions.
