# Second review: `runway-monte-carlo`

- Reviewer: independent AI second review (`research` subagent, Chunk 7, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `runway-monte-carlo`
- **risk_class_declared:** B | **risk_class_recommended:** B
- **verdict:** `REQUEST CHANGES`
- **files_read:** `source.json` (72), `LICENSE` (21), `CHANGES.md` (11), `SKILL.md` (59), `scripts/runway_sim.py` (159). (Total code: 159 lines.)
- **blockers:**
  - `source.json:6`, `SKILL.md:1-59` — **R23** (regulated market: `finance/fpa`): `finance` is marked **regulated** in `TAXONOMY.md`, yet `SKILL.md` does not instruct the agent to state that outputs are modelling/informational only (not professional financial advice) and to say when a qualified financial professional (e.g., CFO, accountant, or financial advisor) should be consulted. **Fix:** Add an explicit `R23` disclaimer and instruction in `SKILL.md`, record in `CHANGES.md`, and update the top notice.
- **notes:**
  - `scripts/runway_sim.py:122-123`: Opens `--config` without a context manager (`json.load(open(a.config))`) and calls `setattr(a, k.replace("-", "_"), v)` for arbitrary JSON keys — consider allow-listing valid parameter names and using `with open(...)`.
  - `scripts/runway_sim.py:117-118`: `--horizon` and `--sims` have no upper bounds (minor T14 resource note).
  - `scripts/runway_sim.py:46,74`: Clean stdlib-only zip/XML `.xlsx` writer with proper XML escaping; formula cell is hardcoded.
- **summary:** Zero-dependency Monte Carlo simulator is clean and honest about model limits, with `CHANGES.md` properly maintained. Only the missing `R23` not-financial-advice / consult-a-professional instruction in `SKILL.md` blocks approval.
