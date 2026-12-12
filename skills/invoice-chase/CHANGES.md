# Changes from the original

**Skill:** `invoice-chase`
**Original:** https://github.com/anthropics/knowledge-work-plugins/tree/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/small-business/skills/invoice-chase
**Original licence:** Apache-2.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md`, `reference/v2_sources.md` | One approval no longer covers a whole batch: each recipient's reminder, draft and pay link needs its own approval; a blanket 'send these' triggers a per-recipient check | SAFETY.md R21 | Not yet |
| 2026-12-12 | `SKILL.md` | The mail-connector setup answer is kept for the session only, not stored; the stored output preference was replaced by asking the owner | SAFETY.md R14 (persistent changes) | Not yet |
| 2026-12-12 | `SKILL.md` | Removed the unused WebFetch grant (allowed-tools is now Read) | Least privilege (SAFETY.md principle 3) | Not yet |
| 2026-12-12 | `SKILL.md`, `reference/v2_sources.md` | Replaced links to seven files in ../../shared/ (outside the folder) with a bundled reference/shared-rules.md | SAFETY.md R9; the skill must be self-contained | Not yet |
| 2026-12-12 | `reference/shared-rules.md` (new) | Condensed the parts of the plugin's shared files this skill needs (untrusted content, mailbox ownership, connector neutrality, currency, Airwallex call shapes, owner voice, page style), read at the pinned commit; dropped the rules that store answers or voice profiles between sessions | Self-contained skill without persistent storage (R9, R14); credited to the original files | Not yet |
| 2026-12-12 | `SKILL.md` | Removed the 'build-connector'/Zapier expansion and the offers of other plugin skills that are not bundled | Undeclared capabilities (section 5) | Not yet |
| 2026-12-12 | `reference/gotchas.md` | The PayPal-to-draft fallback applies only to recipients the owner approved earlier | SAFETY.md R21 | Not yet |
| 2026-12-12 | `SKILL.md` | Declaring an earlier gate that was not recorded: creating a Notion page or Canva Doc now needs a named destination and the owner's yes (never overwrites an existing page) | Writes to the owner's account need confirmation | Not yet |
| 2026-12-12 | `reference/gotchas.md` | Internal/test-account check now flags (does not drop) customers on the owner's business domain and names containing Test/Internal/Demo, lists them for the owner to confirm, and skips the domain check for public mail domains | An owner on gmail.com would silently lose every gmail.com customer | Not yet |
| 2026-12-12 | `SKILL.md` | Approval gates: no late fees, interest, credit holds, collection-agency or legal-action wording unless the owner supplies it; suggest an accountant or lawyer | Nothing stopped a firm draft inventing statutory penalties; rules differ by country (R23) | Not yet |
| 2026-12-12 | `reference/tone-matching.md`, `SKILL.md` | "QuickBooks payment history" became "the connected ledger's payment history"; subject lines use `[currency code] [amount]` instead of `$[amount]`; occasionally-late band reads "more than 25% and up to 50%" | Correct for owners not on QuickBooks or USD; at exactly 25% a customer matched two tiers | Not yet |
| 2026-12-12 | `source.json` | `capabilities.filesystem.write` set to `working-folder` | The skill can write DOCX or markdown output | n/a |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```

Added file: `LICENSE`, copied verbatim from the repository root at the pinned commit (the original skill folder had none). The upstream LICENSE file carries a few lines of unrelated text after the Apache-2.0 terms; it is kept verbatim.
