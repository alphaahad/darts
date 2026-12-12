# Changes from the original

**Skill:** `restaurant-menu`
**Original:** https://github.com/zubair-trabzada/ai-restaurant-claude/tree/fb42fb709be4fe1d1519d53392d1bad69d8a4965/skills/restaurant-menu @ `fb42fb709be4fe1d1519d53392d1bad69d8a4965`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | Added "Honesty rules": every estimate (food cost, margin, popularity, lift, revenue) is labelled as an assumption with the assumption stated; no invented dish history; no unsourced statistics | SAFETY.md R19 (output must not misrepresent guesses as findings) | not yet |
| 2026-12-12 | `SKILL.md` | Template: replaced the invented "Nonna Maria's recipe since 1962" story with a placeholder for the owner's real story; replaced precise unsourced figures (eye-tracking attention %, 30-50% lift, 8-12% ticket lift, +$2.80 check lift, 90%+ margin, $500-$2,000 shoot) with labelled estimates or placeholders; benchmark column renamed to rules of thumb | SAFETY.md R19 | not yet |
| 2026-12-12 | `SKILL.md` | The menu comes from the user first; web lookup only when the user asks, and only for the named restaurant | SAFETY.md R12, principle 3 | not yet |
| 2026-12-12 | `LICENSE` | Added: copied verbatim from the repository root at the pinned commit (the skill folder had none) | CREDITS.md (licence must travel with the files) | not yet |
| 2026-12-12 | `SKILL.md` | Description rubric, Step 4 and example table now reward only true, owner-confirmed origin details; popularity defined by the Kasavana & Smith 70% rule; "zero food cost" add-ons and "raise prices" reworded | Rubric contradicted the honesty rules (R19); method misstated. Note: web lookup uses the agent's own web tool, only when the user asks | Not yet |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```
