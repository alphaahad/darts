# Second review: `nse-options`

- Reviewer: independent AI second review (`research` subagent, Chunk 6, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **APPROVE WITH NOTES**

### `nse-options`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `APPROVE WITH NOTES`
- **files_read:** `CHANGES.md` (7), `LICENSE` (661; lines 1–40 + tail verified AGPL-3.0), `skill.json` (26), `SKILL.md` (108), `source.json` (75)
- **blockers:** none
- **notes:**
  - `SKILL.md:29-30,42-43,54-55` contacts `https://www.nseindia.com` (minor: `source.json:58` lists `nseindia.com`; consider adding `www.nseindia.com`).
  - Upstream licence conflict (`SKILL.md:7` Apache-2.0, `skill.json:6` MIT, `LICENSE` AGPL-3.0) properly documented in `CHANGES.md:7`, adopting most restrictive `AGPL-3.0` with `copyleft` label.
  - `skill.json:5` lists `"author": "local"` (upstream metadata quirk).
  - `Invoke-WebRequest` snippets lack `-UseBasicParsing` (Windows PS 5.1 reliability note). Uses `User-Agent: Mozilla/5.0` to obtain NSE session cookie for public JSON API.
- **summary:** Read-only PowerShell queries against NSE's public HTTPS options chain JSON API. Properly includes `R23` regulated-finance disclaimer and SEBI-registered adviser note plus `R21` per-order confirmation rule (`SKILL.md:108`).
