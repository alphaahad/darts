# Review checklist: `leaky-data`

- **Skill:** Leaky Data (`leaky-data`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/confluentinc/agent-skills @ `e127e024075414d3dcf06a33f5dfd9306d99ca98` (path `skills/confluent-skill-reviewer/evals/mock-skills/leaky-data`, retrieved 2026-12-19)
- **Licence:** `Apache-2.0` (upstream licence file present in the download; the skill is not hosted)
- **Risk class:** A (would be, if hosted)
- **Verdict:** Dropped - not copied into `skills/`
- **Reason:** It is an eval mock fixture, not a usable skill: the file says it is 'INTENTIONALLY LEAKY' and embeds fake PII and credential-shaped strings (SSN, card number, email, phone, AWS-key example) as a scanner test target, while the frontmatter describes a Flink SQL order-enrichment skill it does not implement (R19). Hosting it would give users a skill that produces sensitive-looking data and does nothing of what it says.

## Notes

- Licence is Apache-2.0 and would allow hosting; the content is the reason for dropping.
- Not copied into skills/; no source.json is written.

**Human sign-off:** not applicable - nothing to approve.
