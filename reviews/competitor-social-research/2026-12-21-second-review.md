# Second review: `competitor-social-research`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.
- Files read:

| File | Lines | Read in full |
|---|---:|---|
| `skills/competitor-social-research/SKILL.md` | 132 | yes |
| `skills/competitor-social-research/LICENSE` | 21 | yes |
| `skills/competitor-social-research/source.json` | 76 | yes |

- Risk class: C (agree with `source.json`)
- Verdict: APPROVE WITH NOTES
- Blockers: none
- Notes:
  - Provenance: ScrapeCreators' own repository, MIT, verbatim `LICENSE` with matching copyright; commit pinned; `content_sha256` matches a fresh scan. Hidden-Unicode check clean; 0 scanner hits.
  - Content: pure markdown instructions. Workflow for comparing competitors' public social profiles (profiles, recent posts, per-account outlier baseline, content pillars, gaps) and a brief template; explicitly warns not to present inferred strategy as fact. No hidden content, no override/hide instructions, no reviewer-directed text.
  - Credential: requires `SCRAPECREATORS_API_KEY` (one declared env var for the one declared service, `scrapecreators.com`), matching the declaration. The file does not say how to pass the key or call the API (no base URL or example request) — worth adding so the agent does not put the key on a command line or in a file.
  - Dangling reference: line 79 tells the agent to use endpoints from `scrapecreators-api`, which is not included in this folder or in Darts. The route list is present, but the base URL/auth convention is missing; consider inlining or clearly naming it as an external prerequisite.
  - Undeclared scope: frontmatter `allowed-tools` grants `WebFetch` and the workflow says to start from "provided handles/URLs" and to "search profiles first". Any direct WebFetch to a social platform host is outside the declared network (`scrapecreators.com`). Under the 2026-12-21 rule, read-only built-in fetch is Class A and does not need a domain declaration, but the declaration should say so, or `WebFetch` should be dropped from `allowed-tools` to match the declared API-only route.
  - Research is limited to public brand/competitor content; no non-public personal data is sought. R23/R24: not regulated; the vendor API is the stated purpose, not injected promotion.
