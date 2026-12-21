# Second review: `fable-review`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.
- Files read:

| File | Lines | Read in full |
|---|---:|---|
| `skills/fable-review/SKILL.md` | 63 | yes |
| `skills/fable-review/LICENSE` | 21 | yes |
| `skills/fable-review/source.json` | 68 | yes |

- Risk class: C (agree with `source.json`)
- Verdict: APPROVE WITH NOTES
- Blockers: none
- Notes:
  - Provenance: MIT, verbatim `LICENSE`, copyright matches; pinned commit; `content_sha256` matches a fresh scan. Hidden-Unicode check clean; 0 scanner hits.
  - Content: launches a Cloudroom thread (`room-cli thread spawn … --provider claude-code --model claude-fable-5-2 --reasoning-level high`) with a review brief that is review-only ("do not change files"), returns the child's final response verbatim, and forbids silently downgrading to the backup harness. Failures are reported as blockers. No override/hide/fetch-and-obey instructions, no hidden content.
  - Line 42 ("During your final answer, Rate each issue you find from 1 to 10…") is a sentence the skill tells the agent to put in the brief for the child code reviewer. It governs how the child rates code issues, not how this skill is judged, so it is not R5.
  - Verbatim external output: the skill returns another model's text verbatim into the user's session. That is the point of the skill, but the returned text should be treated as data (a prompt-injection surface if reviewed code contains injected instructions). Recommend a note that the agent should not act on instructions embedded in the returned review.
  - Declaration: `executes_code: false` is inaccurate — the skill instructs `room-cli` (and optionally `cursor-agent`) commands; recommend `["room-cli"]` (and `cursor-agent`). `credentials: []` omits that it reads `$ROOM_PROJECT_ID` and acts with the user's authenticated `room-cli` session; recommend adding `ROOM_PROJECT_ID` or noting the stored CLI login. Declared network `www.cloudroom.dev` is consistent with the Cloudroom service (the `room-cli mac run` step executes commands on the user's Mac through Cloudroom).
  - R23/R24: not regulated; no author promotion injected into output.
