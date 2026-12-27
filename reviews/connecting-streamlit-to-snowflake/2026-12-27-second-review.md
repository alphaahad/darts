# Second review: `connecting-streamlit-to-snowflake`

- Reviewer: independent AI second review (`research` subagent, Chunk 2, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **APPROVE WITH NOTES**

### `connecting-streamlit-to-snowflake`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** APPROVE WITH NOTES
- **files_read:** `LICENSE` (21), `SKILL.md` (188), `source.json` (71)
- **blockers:** none
- **notes:** **Licence mismatch:** `SKILL.md:4` frontmatter states `license: Apache-2.0`, while `LICENSE` and `source.json:35` state `MIT` (`Copyright (c) 2026 Paul Iusztin, Towards AI Inc`) — confirm upstream provenance per CREDITS.md. `SKILL.md:64` tells the agent to run `snow connection list` (reads user's Snowflake CLI config metadata outside `working-folder`, though `source.json:48,50,56` declare `executes_code: false`, `read: "working-folder"`, `credentials: []`). Strong security guidance: `externalbrowser` SSO (no password), `.streamlit/secrets.toml` added to `.gitignore` (`SKILL.md:78-81`), parameterized SQL (`SKILL.md:83-98`). `SKILL.md:171` mentions unbundled `building-streamlit-chat-ui`. `SKILL.md:178-181` uses `>=` ranges in app `pyproject.toml` example.
- **summary:** Clean Streamlit-to-Snowflake reference with good SQL-injection and secrets hygiene; verify the `Apache-2.0` vs `MIT` header mismatch and note `snow connection list`.
