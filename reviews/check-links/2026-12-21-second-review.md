# Second review: `check-links`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.
- Files read:

| File | Lines | Read in full |
|---|---:|---|
| `skills/check-links/SKILL.md` | 13 | yes |
| `skills/check-links/LICENSE` | 75 | yes |
| `skills/check-links/source.json` | 72 | yes |

- Risk class: B (agree with `source.json`; conservative — the skill bundles no code but invokes an npm script)
- Verdict: APPROVE WITH NOTES
- Blockers: none
- Notes:
  - Provenance: PolyForm-Noncommercial-1.0.0 (valid SPDX id), non-commercial licence permitting redistribution with notice; `LICENSE` is the verbatim PolyForm text with the `Required Notice:` line; `labels` includes `non-commercial`. Pinned commit; `content_sha256` matches a fresh scan. Hidden-Unicode check clean; 0 scanner hits.
  - Content: 13 lines. Tells the agent to run `npm run linkcheck -- <folder>` (`.` default), then for each broken link read the surrounding file and explain what it points at, why it is broken, and a likely fix; asks the agent not to change files in `samples/`. No bundled scripts, no fetch-and-obey instructions, no hidden content, no reviewer-directed text.
  - Capability caveat: the link checker is the user's own project script, not part of this folder. Link checkers commonly issue HTTPS requests to each link to test it, and may write caches; the declaration says `network: []` and `filesystem.write: none`. That is not observable in the reviewed bytes (the skill contains no URLs), but the declaration is a claim about behaviour the skill cannot guarantee. Recommend wording the declaration/description to state that the skill runs the project's own `linkcheck` script and inherits its behaviour (which may include outbound requests), rather than asserting no network.
  - R23/R24: not regulated; no promotion.
