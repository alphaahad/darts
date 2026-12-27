# Second review: `cohort-curve-model`

- Reviewer: independent AI second review (`research` subagent, Chunk 2, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `cohort-curve-model`
- **risk_class_declared:** B | **risk_class_recommended:** B
- **verdict:** REQUEST CHANGES
- **files_read:** `CHANGES.md` (11), `LICENSE` (21), `SKILL.md` (60), `source.json` (73), `scripts/cohort_model.py` (177)
- **blockers:**
  - `SKILL.md` (entire file) — R23: `source.json:8` includes `finance/fpa`, which `TAXONOMY.md:26` marks **regulated** (`finance`). While statistical caveats exist (`R² < 0.9`, "if the current shape holds"), `SKILL.md` lacks explicit instructions to tell the user the output is informational (not professional financial advice) and when to consult a qualified finance professional.
- **notes:** `scripts/cohort_model.py` (177 lines) is clean, zero-dependency stdlib Python with strong input validation (`normalize_observed`) and XML escaping (`escape()`); matches `source.json` capabilities exactly (`executes_code: ["python"]`, `network: []`). Minor hardening: `scripts/cohort_model.py:138` has no upper bound on `--horizon` (resource use, T14) and overwrites `a.out` silently. `CHANGES.md` present; R24 promo line cleanly removed.
- **summary:** Clean, safe zero-dependency Class B Python script and skill; add the required R23 regulated-finance disclaimer / consult-a-professional instruction to `SKILL.md` (or verify whether `finance/fpa` categorization applies).
