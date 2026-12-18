# Review checklist: `substack-notes-scraper`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/substack-notes-scraper`)
- **Content SHA-256:** `108ce22a01607a7fcdc097e3bad3b05dc135d1b95280b379855c4ed5463c7597` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Sandbox:** pending (sign-off prep). Second review: pending.

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 7559 bytes | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings: none
- Domains found: `mohitagw15856.github.io` (SKILL.md:186); `substack.com` (SKILL.md:18, SKILL.md:181)

## Safety and credit checklist (§8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | Pass | No bundled code; commands in the instructions are user-run examples, read in full. |
| D. Dependencies | N/A | None. |
| E. Network | Pass | `substack.com` is the declared public Notes page the skill fetches (HTTPS, rate-limited, public content only, no telemetry). `mohitagw15856.github.io` appeared only in the author's browser-run promo line, removed in this copy; it is not contacted by the skill. |
| F. Credentials and personal data | Pass | No credential access. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | Pending sandbox | Class C - sandbox test and second review happen at sign-off. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: ["python"]` - filesystem read `working-folder`, write `working-folder` - network `["substack.com"]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`marketing/social` (also: `data/spreadsheets`) - chosen from the skill's actual content.

## Findings disposition and modifications

Modified - see `skills/substack-notes-scraper/CHANGES.md`: Removed the author's "Run this skill in your browser" promotional line.
A top notice was added to `SKILL.md`; the licence is unchanged.

## Notes

Class C: instructs the agent to fetch a public Substack Notes URL with WebFetch and to build an .xlsx with Python/openpyxl. Only substack.com is contacted; no credentials; rate limiting and public-only scope are stated. openpyxl is assumed available, not installed by the skill.
