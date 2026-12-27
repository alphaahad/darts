# Second review: `aeo-optimizer`

- Reviewer: independent AI second review (`research` subagent, Chunk 1, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `aeo-optimizer`
- **risk_class_declared:** C | **risk_class_recommended:** C (agree conservatively; note read-only built-in web fetch stays Class A under 2026-12-21 rule)
- **verdict:** `REQUEST CHANGES`
- **files_read:** `CHANGES.md` (4), `LICENSE` (21), `SKILL.md` (542), `source.json` (69)
- **blockers:**
  1. `source.json:28-34` vs `SKILL.md:541` (`CREDITS.md` §5, §12, §13) — `SKILL.md:541` credits *"Originally created by Gencay (LearnAIwithMe) — adapted and extended for this library"*, omitted from `source.json.authors`. **Fix:** add Gencay (`role: "original-author"`) to `authors`.
  2. `CHANGES.md:3-4` (`CREDITS.md` §6) — malformed markdown combining a bullet line and a headerless table row. **Fix:** replace with the standard Darts `CHANGES.md` table including header and pinned upstream URL/commit.
- **notes:**
  - `source.json:53` has `network: []` while `SKILL.md:39,45,190` fetch arbitrary user-provided URLs via built-in fetch (inherently unbounded domain list; note this explicitly if remaining Class C).
  - `SKILL.md:190` contains a clear indirect-injection defense from Darts's 2026-12-18 edit.
  - `SKILL.md:264` uses HTML comments (`<!-- AEO Answer Capsule -->`) in generated user output only, not hidden skill instructions (`R6` pass).
- **summary:** Safe content-structuring skill with an effective URL-ingestion injection guard; blocked only on missing original-author credit in `source.json` and malformed `CHANGES.md`.
