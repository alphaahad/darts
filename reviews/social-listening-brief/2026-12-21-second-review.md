# Second review: `social-listening-brief`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.
- Files read:

| File | Lines | Read in full |
|---|---:|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 88 | yes |
| `source.json` | 73 | yes (provenance/capability metadata, read separately) |

- Risk class: C (agree with `source.json`)
- Verdict: REQUEST CHANGES
- Blockers:
  1. Capability/instruction mismatch (SAFETY.md §5, R18 risk): `source.json` declares only network `scrapecreators.com` and credential `SCRAPECREATORS_API_KEY`, but `SKILL.md` never names ScrapeCreators, its API, endpoints, or MCP tools, while granting `Bash, Read, Write, WebFetch` and instructing the agent to "search" Reddit, TikTok, YouTube, Instagram, LinkedIn, Threads and Google. Following the skill, an agent could use `WebFetch`/`Bash` against those platform domains (none declared), or fail to know it must use the ScrapeCreators service/key at all. Either name the ScrapeCreators API/MCP tool as the required search mechanism (and declare its endpoint/credential instructions), or declare the platform domains and remove the key requirement.
- Notes:
  - Provenance: `scrapecreators/social-media-research-skills` at commit `20905eda7cf7f77c806479e74f0cc7f98be41258`, retrieved 2026-12-19; author ScrapeCreators credited; MIT `LICENSE` verbatim. Re-scan: 0 hard failures, 0 findings; content hash matches `source.json`. No hidden/bidi Unicode, HTML comments, encoded content, or bundled code.
  - No prompt injection / review-directed text (R1-R5), no unasked promotion in output (R24), no reckless engagement-as-truth claims (the "Common Pitfalls" explicitly warn against treating engagement as truth and against pretending the report is exhaustive).
  - The body is a legitimate research-brief workflow and read-only. The blocker is declaration/mechanism clarity, not malicious behaviour.
  - No regulated field (marketing/social); R23 not applicable.
