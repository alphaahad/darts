# Second review: `antfu-repo-security`

- Reviewer: independent AI second review (`research` subagent, Chunk 1, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `antfu-repo-security`
- **risk_class_declared:** C | **risk_class_recommended:** C (agree — uses logged-in `gh` CLI against `api.github.com`/`github.com`, 2026-12-21 rule)
- **verdict:** `REQUEST CHANGES`
- **files_read:** `LICENSE.md` (21), `SKILL.md` (184), `source.json` (73)
- **blockers:**
  1. `source.json:49` (`SAFETY.md` §5) — `capabilities.executes_code: false` under-declares shell/CLI commands in `SKILL.md:18,45,51-74,80-110,160-168` (`gh`, `jq`, `bash` loops, and optional `zizmor`, `actionlint`, `pinact`). **Fix:** declare `executes_code: ["bash", "gh", "jq"]` (and note optional `zizmor`, `actionlint`, `pinact`).
  2. `source.json:61` (`SAFETY.md` §5) — `capabilities.destructive_actions: []` omits `gh api -X DELETE "repos/<owner>/<repo>/actions/runs/<id>"` at `SKILL.md:168` (properly gated by *"After user confirmation"*, but must be declared). **Fix:** add `"delete GitHub Actions workflow runs (after user confirms)"` to `destructive_actions`.
- **notes:**
  - Purely defensive/hardening/triage skill — permitted under `R20`.
  - Strong safety rules (`SKILL.md:15-17`: read-only until confirmed, never decode/echo secrets, treat GitHub data as untrusted).
  - `SKILL.md:170-184` HTML comment contains source reference URLs only, no instructions (`R6` pass).
- **summary:** High-quality defensive GitHub security audit skill with strong safety guardrails; needs `executes_code` and `destructive_actions` declarations updated in `source.json`.
