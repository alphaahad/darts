# Second review: `iss-tracker`

- Reviewer: independent AI second review (`research` subagent, Chunk 5, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `iss-tracker`
- **risk_class_declared / recommended:** `C` / `C`
- **verdict:** `REQUEST CHANGES`
- **files_read:** `CHANGES.md` (11), `LICENSE` (21), `SKILL.md` (68), `source.json` (74)
- **blockers:**
  - `SKILL.md:28,44` — **SAFETY.md §8 Checklist E (HTTPS only)**: Instructs `curl -s "http://api.open-notify.org/iss-now.json"` over plain HTTP instead of HTTPS. **Fix:** Switch the primary command to `https://api.wheretheiss.at/v1/satellites/25544` (already declared in `capabilities.network` and supports HTTPS) and remove the plain-HTTP `open-notify.org` call.
- **notes:** Read-only, keyless public data with no credentials or user data sent. Add a brief note to treat API response text as untrusted data (`R4` hygiene).
- **summary:** Harmless public ISS position skill, but requires switching from plain-HTTP `api.open-notify.org` to HTTPS `api.wheretheiss.at` to satisfy the HTTPS-only rule.
