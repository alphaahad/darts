# Second review: `huggingface-papers`

- Reviewer: independent AI second review (`research` subagent, Chunk 4, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `huggingface-papers`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `source.json` (78), `LICENSE` (201, Apache-2.0), `SKILL.md` (239)
- **blockers:**
  - `SKILL.md:99-120,174-217` (`R21`/`R16`, `SAFETY.md` §5): documents three authenticated `POST` write endpoints (`POST /api/settings/papers/claim`, `POST /api/papers/index`, `POST /api/papers/{PAPER_OBJECT_ID}/links`) with no explicit user confirmation gate, while `source.json:4,62` describes the skill as read-only lookup with `destructive_actions: []`. Fix: require explicit user confirmation before calling any POST endpoint and update `source.json` `destructive_actions` / description.
  - `source.json:36` (`CREDITS.md` §12): `copyright` contains garbage extracted from Apache-2.0 text (`"\"Licensor\" shall mean the copyright owner or entity authorized by"`). Fix: set to `null`.
- **notes:** `SKILL.md:231-232` falls back to `arxiv.org` (declare if fetched via `curl` rather than built-in web fetch). Fetched paper markdown/PDFs carry `T2` indirect prompt injection risk.
- **summary:** Useful HF Paper Pages API reference whose three authenticated write endpoints lack user confirmation and declaration in `source.json`, alongside the malformed `copyright` field.
