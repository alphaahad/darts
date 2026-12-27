# Second review: `gws-events-subscribe`

- Reviewer: independent AI second review (`research` subagent, Chunk 4, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `gws-events-subscribe`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `source.json` (71), `CHANGES.md` (11), `LICENSE` (202, Apache-2.0), `SKILL.md` (62)
- **blockers:**
  - `SKILL.md:18` (`R9`, `R4`, `R14`): still instructs `"Read ../gws-shared/SKILL.md for auth, global flags, and security rules. If missing, run gws generate-skills to create it."` — references outside the skill folder and tells the agent to generate and read unreviewed skill files (contradicts `CHANGES.md`). Fix: remove this line or replace with plain-text note to consult `gws --help` / official docs.
  - `source.json:52-55,59` (`SAFETY.md` §5): `network` declares `www.googleapis.com` and `pubsub.googleapis.com`, omitting `workspaceevents.googleapis.com` (Google Workspace Events API). `destructive_actions: []` omits creating persistent GCP Pub/Sub resources and deleting them via `--cleanup` (even though `SKILL.md:57` properly gates execution with confirmation). Fix: update `network` and `destructive_actions`.
- **notes:** `SKILL.md:57` includes an explicit confirmation caution before executing the write command.
- **summary:** Properly gates execution with user confirmation, but retains the `../gws-shared/SKILL.md` / `gws generate-skills` instruction and under-declares Workspace Events API / Pub/Sub resource lifecycle.
