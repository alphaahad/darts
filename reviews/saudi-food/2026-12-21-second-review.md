# Second review: `saudi-food`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.
- Files read:

| File | Lines | Read in full |
|---|---:|---|
| `skills/saudi-food/SKILL.md` | 124 | yes |
| `skills/saudi-food/LICENSE` | 21 | yes |
| `skills/saudi-food/source.json` | 76 | yes |

- Risk class: C (agree with `source.json`)
- Verdict: APPROVE WITH NOTES
- Blockers: none
- Notes:
  - Provenance: MIT, `LICENSE` is the verbatim MIT text and matches `copyright` in `source.json`; commit pinned; `content_sha256` matches a fresh read-only scan; re-scan 0 hits / 0 hard failures. Hidden-Unicode check clean (only Arabic text and punctuation).
  - Content (Arabic): a guide to Foodics, HungerStation, Jahez and Careem. The only commands are five read-only `curl -X GET` calls to `api.foodics.com/v5/{products,orders,branches,inventory-items}` and `api.hungerstation.com/v1/orders`, authenticating with `FOODICS_TOKEN` and `HUNGERSTATION_TOKEN`. Other hosts in the file (`console.foodics.com`, `dash.foodics.com`, `developer.hungerstation.com`, `integration-portal.jahez.net`, `docs.careemnow.com`) appear only as onboarding/docs pointers for the user and are not contacted by the agent. No instruction to override the user, hide activity, or follow fetched content (R1–R5 clear). No promotion in output (R24 clear).
  - Credentials: two user-supplied env vars, one per declared service (allowed maximum). Note that interpolating `${FOODICS_TOKEN}` / `${HUNGERSTATION_TOKEN}` into the curl argv exposes the token to the process list and shell history; consider reading the header from the environment in a way that keeps it out of argv, or warn the user. Tokens are not written to disk or output.
  - Declaration: `executes_code: false` understates the skill — every action is a `curl` CLI invocation. Recommend `executes_code: ["curl"]` (consistent with how `list-connections` declares `pa`). Declared network and credentials otherwise match the file.
  - Credit wording: `SKILL.md` frontmatter says `author: Mousa Abu Mazin`, while `source.json` credits `Musa` with `Copyright (c) 2026 Musa the Carpenter` and the repo is `moshe-ship/hurmoz`. Reconcile the names or note that they refer to the same person.
  - R23: not a regulated-field skill (services/food-service); N/A.
