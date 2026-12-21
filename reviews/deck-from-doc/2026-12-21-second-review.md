# Second review: `deck-from-doc`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.
- Files read:

| File | Lines | Read in full |
|---|---:|---|
| `skills/deck-from-doc/SKILL.md` | 73 | yes |
| `skills/deck-from-doc/LICENSE` | 21 | yes |
| `skills/deck-from-doc/CHANGES.md` | 11 | yes |
| `skills/deck-from-doc/source.json` | 72 | yes |

- Risk class: C (agree with `source.json`)
- Verdict: APPROVE WITH NOTES
- Blockers: none
- Notes:
  - Provenance: MIT, verbatim `LICENSE` with matching copyright; commit pinned; `content_sha256` matches a fresh scan. Hidden-Unicode check clean; 0 scanner hits.
  - Modification recorded: Darts notice at the top of `SKILL.md`, `CHANGES.md` entry, `modified: true`. The notice says "removed promotional or dangling external references" while `CHANGES.md` lists only the removed browser-promo line — align the two if anything else was removed. R24 check: no author promotion remains in the instructions or output format.
  - Content: builds a real `.pptx` from the user's Drive/Docs document via the Google Drive/Docs connector and presentation tooling; guardrails forbid inventing data or recommendations not in the source; a missing connector/template falls back and is reported. No override/hide/reviewer-directed instructions, no hidden content.
  - Remote actions: reads the user's document through the connector and at the end only "offer[s] to save it to Drive" — no unrequested remote write. Declared network `drive.google.com`, `docs.google.com`; `credentials: []` (connector OAuth is handled by the harness, not an env var) — consider noting that the connector acts with the user's Google account.
  - The `pptx` skill / "presentation tooling in the sandbox" and `python` execution are by name, not bundled; `executes_code: ["python"]` is a reasonable declaration. Note that the file relies on another skill not in this folder.
  - R23/R24: not regulated; promotion removed.
