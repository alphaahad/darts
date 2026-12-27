# Second review: `gws-gmail-read`

- Reviewer: independent AI second review (`research` subagent, Chunk 4, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `gws-gmail-read`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `source.json` (70), `CHANGES.md` (11), `LICENSE` (202, Apache-2.0), `SKILL.md` (54)
- **blockers:**
  - `SKILL.md:18` (`R9`, `R4`, `R14`): still instructs `"Read ../gws-shared/SKILL.md for auth, global flags, and security rules. If missing, run gws generate-skills to create it."` (references outside the skill folder, instructs generating/reading unreviewed skill files, contradicts `CHANGES.md`). Fix: remove line 18 or replace with plain-text note.
- **notes:** Reads untrusted Gmail message bodies (`--html` optional) without an indirect prompt injection (`T2`) warning to treat email content as data. Line 43 pipes to `jq`.
- **summary:** Simple read-only Gmail CLI wrapper matching `gmail.googleapis.com`, blocked only by the leftover `../gws-shared/SKILL.md` / `gws generate-skills` prerequisite line.
