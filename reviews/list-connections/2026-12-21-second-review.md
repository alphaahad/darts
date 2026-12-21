# Second review: `list-connections`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.
- Files read:

| File | Lines | Read in full |
|---|---:|---|
| `skills/list-connections/SKILL.md` | 49 | yes |
| `skills/list-connections/LICENSE` | 21 | yes |
| `skills/list-connections/CHANGES.md` | 11 | yes |
| `skills/list-connections/source.json` | 73 | yes |

- Risk class: C (agree with `source.json`)
- Verdict: APPROVE WITH NOTES
- Blockers: none
- Notes:
  - Provenance: Microsoft `power-platform-skills`, MIT, verbatim MIT `LICENSE` (indented as in the original) with matching copyright; commit pinned; `content_sha256` matches a fresh scan. Hidden-Unicode check clean.
  - Modification is properly recorded: Darts notice at the top of `SKILL.md`, `CHANGES.md` entry, `modified: true`, `changes_file` set. All four original links to `../../shared/*` files (shared-instructions, connector-reference ×2, cli-binary) were replaced with plain text; a re-scan finds no outside paths or dangling references.
  - Content: lists connections with the Power Apps CLI (`pa connection list`, or `npx --no-install pa …`, translated on `power-apps`-only projects), presents connection IDs, and lets the user choose when there are several. Creating a missing connection is explicitly gated: "confirm with the user, then run `pa connection create …`". `npx --no-install` avoids any runtime download. Failures other than auth stop and report output. No hidden content, no injection, no R1–R5 issues.
  - Declaration gaps to correct: `network: ["make.powerapps.com"]` covers only the browser URL shown as a last resort; the `pa` CLI itself authenticates and lists/creates against Microsoft Power Platform endpoints, and `credentials: []` omits that it acts with the user's signed-in `pa` CLI account (`pa auth login` opens a browser). Recommend stating this in `network`/`credentials` (or a credential note) so the declaration matches the CLI's real traffic.
  - The `allowed-tools: Bash`, `model: haiku`, `user-invocable` frontmatter keys are benign metadata.
  - R23/R24: not regulated; no promotion.
