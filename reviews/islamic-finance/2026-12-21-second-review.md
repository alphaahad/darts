# Second review: `islamic-finance`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.
- Files read:

| File | Lines | Read in full |
|---|---:|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 84 | yes |
| `source.json` | 71 | yes (provenance/capability metadata, read separately) |

- Risk class: C (agree with `source.json`)
- Verdict: REQUEST CHANGES
- Blockers:
  1. **Capability declaration mismatch (SAFETY.md §5, R18):** the body instructs `curl -s "https://api.gold-api.com/price/XAU"`, but `source.json` declares `executes_code: false` and `SKILL.md` frontmatter declares `prerequisites.commands: []`. The sibling `arabic-poetry` skill declares `executes_code: ["curl"]` for the same pattern. Set `executes_code` to `["curl"]` and add `curl` to the prerequisite commands.
- Notes:
  - Provenance: `moshe-ship/hurmoz` at commit `e053ba8a324984b326710769151d4ae155e40041`, retrieved 2026-12-19; MIT `LICENSE` (Copyright (c) 2026 Musa the Carpenter) verbatim. Minor credit inconsistency: `SKILL.md` frontmatter says `author: Mousa Abu Mazin` while `LICENSE`/`source.json` say Musa / Musa the Carpenter — align the name.
  - Re-scan: 0 hard failures, 0 findings; content hash matches `source.json`. No hidden/bidi Unicode, HTML comments, encoded content, or bundled code. Declared network `api.gold-api.com` matches the only command; HTTPS GET, no credentials, no filesystem access, no persistence, no destructive action. Failure fallback ("check gold price manually") is present.
  - **R23 (finance is a regulated market):** the skill's rules explicitly tell the agent not to issue a fatwa, to attribute views to scholars, to say "consult your sharia adviser", to mark zakat calculations as approximate, and to note that sharia classifications differ between bodies. That is sufficient to avoid presenting output as professional advice / a substitute for a qualified professional. Recommendation (non-blocking): also add an explicit note that outputs are not financial or tax advice and that a licensed financial/zakat professional should be consulted for investment and zakat decisions.
  - The three screening sites (`musaffa.com`, `islamicly.com`, `finispia.com`) are listed as informational sources, not referral links or codes, and the skill does not tell the agent to insert them into user output; R24 not triggered.
  - No prompt injection, concealment, confirmation bypass, or reviewer-directed text (R1-R5).
