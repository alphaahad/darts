# Second review: `air-quality`

- Reviewer: independent AI second review (`research` subagent, Chunk 1, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `air-quality`
- **risk_class_declared:** C | **risk_class_recommended:** C (agree — calls two Open-Meteo HTTPS APIs via `curl`)
- **verdict:** `REQUEST CHANGES`
- **files_read:** `CHANGES.md` (11), `LICENSE` (21), `SKILL.md` (71), `source.json` (71)
- **blockers:**
  1. `source.json:47` (`SAFETY.md` §5) — `capabilities.executes_code: false` under-declares running `curl` (`SKILL.md:3,17,28,46`). **Fix:** set `executes_code: ["curl"]` (or `["bash", "curl"]`).
- **notes:**
  - `source.json:52-55` accurately declares `air-quality-api.open-meteo.com` and `geocoding-api.open-meteo.com` (HTTPS, keyless).
  - Listed in `everyday/health-fitness` (not one of the three regulated markets in `TAXONOMY.md`: `finance`, `legal`, `health`). Even so, `SKILL.md:32,47,61` includes appropriate advisory disclaimers routing sensitive/medical decisions to official local monitoring.
  - Recommend URL-encoding user-provided location names in the geocoding URL (`SKILL.md:22`) and adding `--max-time` to the `curl` call (`SKILL.md:28`).
- **summary:** Concise, keyless Open-Meteo air-quality checker with proper modeled-data and advisory caveats; needs `executes_code` updated to declare `curl`.
