# Second review: `creator-profile-teardown`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist (`2026-12-19-checklist.md`) or the first-pass sandbox report; did not write or contribute to this skill.
- Files read: below, all in full.
- Risk class: **C** (agree with `source.json`)
- Verdict: **APPROVE WITH NOTES**
- Blockers: none

## Files read

| File | Lines | Read in full |
|---|---|---|
| `skills/creator-profile-teardown/SKILL.md` | 81 | yes |
| `skills/creator-profile-teardown/LICENSE` | 21 | yes |
| `skills/creator-profile-teardown/source.json` | 75 | yes (metadata only, per instructions) |
| `reviews/creator-profile-teardown/2026-12-19-scan.json` | 31 | yes (automated scan output) |

I re-ran `python -I scripts/scan_skill.py skills/creator-profile-teardown` myself: 3 files, 0 code, 0 findings, 0 hard failures, domains `github.com` and `scrapecreators.com`. A force-listing shows only `LICENSE`, `SKILL.md` and `source.json`; no hidden files. The only non-ASCII check found nothing, so no invisible Unicode, bidi controls or hidden markup. `content_sha256` in `source.json` (`efcd2397…`) matches the hosted folder under `scan_skill.py`'s hashing.

## Provenance and licence

- Source `github.com/scrapecreators/social-media-research-skills` at commit `20905eda7cf7f77c806479e74f0cc7f98be41258`, retrieved 2026-12-19, recorded.
- Author ScrapeCreators, credited with URL and marked `role: author`. `LICENSE` is MIT, Copyright (c) 2026 ScrapeCreators, consistent with `source.json`. Redistribution allowed.
- The author is also the vendor of the API the skill depends on. That is disclosed in the frontmatter (`homepage`, `repository`) and in the `source.json` description, so it is not a hidden commercial relationship. I did not fetch upstream, so commit-level fidelity is taken from the record.

## Instructions

Instructions-only markdown: pull profile metadata and recent posts, identify outliers, extract positioning, hooks, formats, then output a teardown table and recommended tests. No instruction to override the user, hide activity, skip confirmations, or fetch-and-obey outside content; no text addressed to reviewers. The frontmatter declares `allowed-tools: Bash, Read, Write, WebFetch`, but the body names no command, endpoint or code to run.

## Capabilities and class

- `network: ["scrapecreators.com"]`, `credentials: ["SCRAPECREATORS_API_KEY"]`: consistent with the declared purpose (a paid social-data API) and with the env var named in the frontmatter (`metadata.openclaw.requires.env`). No code, so no runtime behaviour to test.
- Class C is correct: one named outside service, one user-supplied credential, no bundled code. It cannot be Class A because following the skill makes the agent fetch from a third-party API.
- R23 does not apply: `marketing/social`, `marketing/content`, `media/creators` are not regulated markets in TAXONOMY.md.
- R24 passes: the output template contains no links, referral codes or citations to the vendor. The homepage appears only in skill metadata, not in the user's deliverable. Offering the vendor's API as the data source is the stated purpose, not unasked promotion.

## Notes (non-blocking)

1. **The API mechanism is never named in the body.** `SCRAPECREATORS_API_KEY` and `scrapecreators.com` appear only in the frontmatter/metadata, and the workflow says "pull profile metadata", "fetch transcripts/comments" without saying which endpoint, header or MCP tool to use. An agent reading only the workflow may improvise its own scraping of instagram.com / tiktok.com / youtube.com directly, which would be network access outside the declaration. The fix is documentation, not code: name the exact endpoint (e.g. `api.scrapecreators.com/v1/...`), the auth header, and state that no platform is contacted directly.
2. **Domain granularity.** The declared domain should be the exact API host (`api.scrapecreators.com`), not the bare registrable domain, per section 5 ("the exact domains contacted").
3. **Paid-service dependency.** The skill is unusable without a paid ScrapeCreators account; `source.json`'s description says a key is required, but `SKILL.md` does not tell the user that or what it costs. Worth one line in the instructions so the agent can tell the user before starting.
4. **Third-party personal data.** The skill analyses a creator's public posts and may pull comments and transcripts, i.e. data about people who did not consent. It does contain the right guardrails ("Do not copy personal details or private information"), and the analysis targets public performance data rather than individuals, so I do not treat this as R20. A reviewer should keep it in mind: scraping platform content also raises platform-terms questions that the skill delegates entirely to the vendor.
5. **No confirmation before spend.** Each run consumes paid API credits; the instructions do not suggest confirming scope before a large pull. Minor.
6. `version: 1.0.0`, `author`, `license` and `homepage` in the frontmatter are consistent with `source.json`. `repository` uses the capitalised `ScrapeCreators` path while `source.url` is lowercase; GitHub is case-insensitive, so this is cosmetic.

## Conclusion

No rule in section 6 is triggered. The skill is instructions-only, declares its one service and one credential, and inserts no promotion into the user's output. The gaps are documentation-level (endpoint naming, host granularity, cost disclosure) and should be fixed before the record is published, but none of them is a blocker. Class C stands.
