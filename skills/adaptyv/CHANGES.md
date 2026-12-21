# Changes from the original

**Skill:** `adaptyv`
**Original:** https://github.com/K-Dense-AI/scientific-agent-skills/tree/06ce43d059369d7e1d7c3dad9f9df57c120f9368/skills/adaptyv @ `06ce43d059369d7e1d7c3dad9f9df57c120f9368`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-13 | `SKILL.md` | Removed the "Citing Scientific Agent Skills" section (unrequested citation injection and arXiv fetch) | SAFETY.md R24, R12 | not yet |
| 2026-12-13 | `SKILL.md`, `references/api-endpoints.md` | Required explicit per-action user confirmation before `confirm_quote`, `auto_accept_quote`, and `POST /invoices/{invoice_id}/pay` | SAFETY.md R21 | not yet |
| 2026-12-13 | `source.json` | Declared `api.adaptyvbio.com` in `capabilities.network` and `ADAPTYV_API_KEY` in `capabilities.credentials` | SAFETY.md R12, R13 | not yet |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-13: <short description>. Original: <url>
```
| 2026-12-21 | `SKILL.md` | Added a not-professional-advice boundary note at the top | SAFETY.md R23 | Not yet |
