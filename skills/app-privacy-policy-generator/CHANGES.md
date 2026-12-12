# Changes from the original

**Skill:** `app-privacy-policy-generator`
**Original:** https://github.com/rshankras/claude-code-apple-skills/tree/b0ae414a3765452a7f16760f740e30b862ff7f30/skills/legal/privacy-policy @ `b0ae414a3765452a7f16760f740e30b862ff7f30`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | Added a rule to tell the user the output is a draft, not legal advice, and needs lawyer review; added 'Confirm Every Commitment' (ask before stating anything the template asserts, flag contradictions with listed SDKs); removed 'ready-to-use'; asked for a location before writing files; noted the Apple custom-EULA, EU consent-age and UK/other-country gaps; marked sibling skills as 'if installed' | Regulated legal field (R23); template statements that could be false for the user's app (R19) | Not yet |
| 2026-12-12 | `templates.md` | Replaced HTML comments with visible bracketed notes; added [CONFIRM] markers to the anonymity, no-sale, no-profiling, retention and response-time statements; reworded consent-by-use text; added minimum-age and Apple EULA notes; removed 'ready-to-use' | R6 (hidden comments), R19, R23 | Not yet |
| 2026-12-12 | `templates.md` | Removed a duplicated intro sentence; added a GDPR consent note to the 'continued use' line in section 9; added [CONFIRM] markers to the section 6 security list, the COPPA block and the 'We will notify you' line | Second review: duplicate left by our edit; consent-by-use missed in section 9; commitments stated as fact (R19) | Not yet |
| 2026-12-12 | `SKILL.md` | 'Confirm Every Commitment' now says to remove every [NOTE...] line and list open [CONFIRM] items (was: HTML comments, which no longer exist); Health/financial row says the templates have no such section, so draft only from the user's facts, mark [CONFIRM] and flag for lawyer review | Second review: stale instruction; avoid invented legal text for sensitive data | Not yet |

Each changed file also starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```
