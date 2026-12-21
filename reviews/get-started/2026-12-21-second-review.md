# Second review: `get-started`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.
- Files read:

| File | Lines | Read in full |
|---|---:|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 51 | yes |
| `source.json` | 72 | yes (provenance/capability metadata, read separately) |

- Risk class: C (agree with `source.json`)
- Verdict: REQUEST CHANGES
- Blockers:
  1. Incomplete capability declaration (SAFETY.md §5): `network: []` and `credentials: []`, yet the skill drives an external paid OpenShorts account (video downloaded, transcribed and analysed "on its own servers", processing minutes/quota, `upgrade_url`), and publishes clips to TikTok, Instagram and YouTube. It also does not name the required connector/MCP server (`process_video`, `create_upload`, `get_job_status`, `list_clips`, `add_subtitles`, `recut_clip`, `publish_clip`, `get_quota` are external tools not bundled here). Declare the OpenShorts service domain(s), the social publishing destinations/account connection, and the connector dependency (or explain the established convention if external connector domains are excluded).
- Notes:
  - Provenance: `mutonby/openshorts` at commit `3abc54c62d41eb1bcd8738a7b8fe6019c5ce8830`, path `integrations/chatgpt-app/plugin/skills/get-started`, retrieved 2026-12-19; author Juan Carlos Cavero Gracia credited; MIT `LICENSE` (Copyright (c) 2024 OpenShorts) verbatim. Re-scan: 0 hard failures, 0 findings; content hash matches `source.json`. No hidden/bidi Unicode, HTML comments, encoded content, or bundled code.
  - Safety instructions are sound: rights confirmation before processing (`confirm_rights=true`), URL used as given (agent told not to open/fetch it itself), polling interval, no retry loops, `recut_clip` requires confirmation, `publish_clip` only on explicit user request to named platforms, no invented progress (R21/R2/R14 satisfied for the stated workflow).
  - Minor R4-style caution: "call `create_upload` and follow its instructions" asks the agent to act on tool-returned instructions. This is a normal upload flow from a declared connector, but scoping the expected output (upload ID/parameters) would be safer.
  - Offering the vendor `upgrade_url` on quota exhaustion is user-facing and not inserted unasked into the user's work; R24 not triggered.
  - No regulated field; R23 not applicable.
