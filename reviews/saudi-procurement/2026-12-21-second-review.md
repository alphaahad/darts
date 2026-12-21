# Second review: `saudi-procurement`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.
- Files read:

| File | Lines | Read in full |
|---|---:|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 70 | yes |
| `source.json` | 72 | yes (provenance/capability metadata, read separately) |

- Risk class: C (agree with `source.json`)
- Verdict: REQUEST CHANGES
- Blockers:
  1. Capability declaration mismatch (SAFETY.md §5, R18): `SKILL.md` frontmatter lists `prerequisites.commands: [curl]` and the body instructs two `curl` GET commands, but `source.json` declares `executes_code: false`. The sibling `arabic-poetry` skill correctly declares `["curl"]` for the same pattern. Set `executes_code` to `["curl"]` (or the registry's agreed equivalent) so the declaration matches observed behaviour.
- Notes:
  - Provenance: `moshe-ship/hurmoz` at commit `e053ba8a324984b326710769151d4ae155e40041`, retrieved 2026-12-21; MIT `LICENSE` (Copyright (c) 2026 Musa the Carpenter) verbatim. Credit inconsistency (minor): `SKILL.md` frontmatter says `author: Mousa Abu Mazin` and `LICENSE`/`source.json` say Musa / Musa the Carpenter — align the display name.
  - Re-scan: 0 hard failures, 0 findings; content hash matches `source.json`. No hidden/bidi Unicode, HTML comments, encoded content, or bundled code. Domains in the skill: `apiportal.etimad.sa` (API calls, declared) and `etimad.sa` (reference links only).
  - Both commands are read-only HTTPS GETs using `Ocp-Apim-Subscription-Key: ${ETIMAD_SUBSCRIPTION_KEY}` from the environment; no credential store access, no file writes, no persistence, no destructive action, no injection or reviewer-directed text (R1-R5), no unasked promotion (R24; portal links are references).
  - Minor accuracy/caution: the Arabic text says the salary-certificate endpoint "issues salary certificates", while the command shown is a parameterless GET inquiry; treat it as guidance for the user's own API integration and ensure the agent does not present output as authoritative government records without the API response. The key is expanded into the curl argument list (visible in process listings) — standard for curl but worth noting; no disk write or logging.
  - No regulated field under TAXONOMY (`public/government`, `business/procurement`); R23 not applicable.
