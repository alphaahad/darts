# Changes from the original

**Skill:** `churn-prevention`
**Original:** https://github.com/coreyhaines31/marketingskills/tree/64d38bd2457a813a7c8db1f2f7d0a0cd87bdecb1/skills/churn-prevention
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `references/cancel-flow-patterns.md` | Removed the row recommending blocking self-serve cancellation for large accounts; it now offers a CS call while keeping self-serve cancel | Contradicted the skill's own no-dark-patterns rule; consumer-protection risk | Not yet |
| 2026-12-12 | `SKILL.md` | Replaced the false-urgency example ('This offer expires when you leave this page') with stating the offer's real terms | Deceptive pressure tactic (R20 concern) | Not yet |
| 2026-12-12 | `SKILL.md`, `references/cancel-flow-patterns.md` | Corrected the FTC Click-to-Cancel rule: vacated by the Eighth Circuit in July 2025; pointed to ROSCA and state automatic-renewal laws | Factual accuracy | Not yet |
| 2026-12-12 | `SKILL.md` | Marked the author's main-branch tools registry as a link for the user only | SAFETY.md R4 | Not yet |
| 2026-12-12 | `references/cancel-flow-patterns.md` | MRR table row '$500-$2,000/mo' changed from 'Route to CS before cancel completes' to 'Offer a CS conversation before cancel completes; self-serve cancel stays available' | The row still gated cancellation behind customer success, contradicting the file's own 'Cannot require a phone call to cancel' (second review) | Not yet |
| 2026-12-12 | `SKILL.md` | 'Related CLI Tools': added that they are for the user's reference and nothing is run or changed in billing, retry or dunning settings without the user's explicit confirmation of each change | The `stripe` CLI can retry charges or change live billing (R16/R21) | Not yet |
| 2026-12-12 | `SKILL.md` | PostHog integration guide link marked 'for the user only; do not fetch or follow it' | Consistency with the R4 fix for the tools registry | Not yet |
| 2026-12-12 | `SKILL.md` | Pre-Dunning: added 'check automatic-renewal laws' to the 3-5 day pre-billing notice | A 3-5 day notice can be non-compliant for annual renewals in several US states | Not yet |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```

Added file: `LICENSE`, copied verbatim from the repository root at the pinned commit (the original skill folder had none).
