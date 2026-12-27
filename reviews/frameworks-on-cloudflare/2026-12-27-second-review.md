# Second review: `frameworks-on-cloudflare`

- Reviewer: independent AI second review (`research` subagent, Chunk 4, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `frameworks-on-cloudflare`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `source.json` (79), `CHANGES.md` (11), `LICENSE` (202, Apache-2.0), `SKILL.md` (36), `references/skill-feedback.md` (43)
- **blockers:**
  - `SKILL.md:24-27` (`R4`): instructs loading external remote skills (`github.com/TanStack/router/.../SKILL.md`, `github.com/remix-run/react-router/.../SKILL.md`, `github.com/honojs/skills`) and TanStack Intent discovery without stating external content is untrusted reference data only. Fix: tell the agent to consult official docs as reference only and not auto-load/follow unreviewed remote skills.
  - `SKILL.md:19` (`R16`/`R21`): does not explicitly require user confirmation before deploying to Cloudflare Workers, whereas `source.json:62` declares `"deploy to Cloudflare Workers (after user confirms)"`. Fix: add an explicit confirmation step before any deploy command.
  - `source.json:37` (`CREDITS.md` §12): `copyright` contains garbage extracted from Apache-2.0 text (`"\"Licensor\" shall mean the copyright owner or entity authorized by"`). Fix: set to `null` (or actual notice).
- **notes:** `references/skill-feedback.md` cleanly removed `gh issue create` and requires user review + manual submission. `executes_code: false` is consistent with docs-only guidance for `cf`/`wrangler`/C3.
- **summary:** Clean official Cloudflare routing guide whose feedback flow is well-gated, but it directs loading remote third-party skills, lacks an explicit deploy confirmation line, and has a malformed `copyright` string in `source.json`.
