# Changes from the original

**Skill:** `cold-email`
**Original:** https://github.com/coreyhaines31/marketingskills/tree/64d38bd2457a813a7c8db1f2f7d0a0cd87bdecb1/skills/cold-email
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | Added a rule that every outgoing email, LinkedIn message and reply needs the user's explicit confirmation | SAFETY.md R21 | Not yet |
| 2026-12-12 | `references/reply-handling.md` | Positive replies are always human-confirmed; removed 'until accuracy is proven over 100+ replies' and the autonomous-reply guidance | SAFETY.md R21 | Not yet |
| 2026-12-12 | `references/linkedin-outreach.md` | Removed advice to use residential IPs and randomized timing to avoid LinkedIn's automation detection, and the data-center-IP detail; agent sends need confirmation | SAFETY.md R20 (evading detection), R21 | Not yet |
| 2026-12-12 | `references/deliverability.md` | Mailboxes must belong to real people on the team; removed 'real-looking person' persona advice | SAFETY.md R20 (impersonation) | Not yet |
| 2026-12-12 | `SKILL.md` | Marked the author's main-branch tool guides as links for the user only | SAFETY.md R4 | Not yet |
| 2026-12-12 | `evals/evals.json` | Eval 9 `expected_output`: removed 'and keep a human sending this kind of reply unless an agent has proven accuracy' (JSON cannot carry the notice line, so it is recorded here only) | It contradicted the reply-confirmation fix (R21): every reply is confirmed, always | Not yet |
| 2026-12-12 | `SKILL.md` | 'Before You Send': the confirmation rule now also covers calendar invites, SMS or WhatsApp messages, and public LinkedIn actions (comments, reactions, follows) | reply-handling.md and linkedin-outreach.md have the agent send invites, SMS reminders and comments (R21) | Not yet |
| 2026-12-12 | `SKILL.md`, `references/deliverability.md` | After the pointer to the prospecting skill's compliance reference: if that skill is not installed, tell the user to check anti-spam and data-protection rules for every recipient country (CAN-SPAM, CASL, PECR, GDPR) before sending | The only legal guidance pointed to a file this collection does not include | Not yet |
| 2026-12-12 | `SKILL.md`, `references/deliverability.md`, `references/benchmarks.md` | Consent-country list made consistent: 'Germany, Austria and Italy' | benchmarks.md said Germany and Austria; the other two said Germany and Italy | Not yet |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```

Added file: `LICENSE`, copied verbatim from the repository root at the pinned commit (the original skill folder had none).
