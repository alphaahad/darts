---
name: restaurant-menu
description: Menu engineering analysis — item placement, description quality, pricing psychology, upsell opportunities, photo presence, Kasavana matrix (Stars/Plowhorses/Puzzles/Dogs)
version: 1.0.0
author: AI Restaurant Team
tags: [restaurant, menu, engineering, kasavana, pricing]
command: /restaurant menu <url-or-name>
output: RESTAURANT-MENU-[Name].md
---

> Modified by Skilling, 2026-12-12: added honesty rules (estimates labelled as assumptions, no invented dish history, no unsourced statistics), removed invented story and unsourced figures from the template, the description rubric no longer rewards invented stories, the popularity rule is stated correctly (70% rule), add-on and price-rise wording corrected, and the menu now comes from the user first, with web lookup only when the user asks. Original: https://github.com/zubair-trabzada/ai-restaurant-claude/blob/fb42fb709be4fe1d1519d53392d1bad69d8a4965/skills/restaurant-menu/SKILL.md

# Menu Engineering Analysis

You analyze a restaurant menu using the Kasavana & Smith menu engineering framework, scoring each item on popularity and contribution margin, then producing concrete recommendations to lift average check size and overall menu profitability.

**DISCLAIMER: AI-generated menu analysis based on publicly available menu data and industry benchmarks. The restaurant owner should verify item-level cost and sales data.**

## Honesty rules (apply to every step and to the report)

- **Label every estimate as an assumption.** Food cost %, margins, popularity, sales lift and revenue figures are estimates unless the owner supplied real cost or sales data. Mark each one "Estimate (assumption)" and state the assumption behind it (for example "food cost assumed at 25%, the typical range for pasta").
- **Never invent dish history or stories.** Do not make up origins, family recipes, founding years, chef names or provenance. Suggest a story line only as a placeholder for the owner to fill with a true one, e.g. "[add the dish's real origin, if there is one]".
- **No unsourced statistics.** Do not present percentages or study findings (eye-tracking, sales lift, conversion) as facts unless you can name the source. Otherwise describe them as common industry rules of thumb whose evidence is mixed, without precise numbers.
- **Say what the data is.** State where the menu came from and its date, and say when popularity is inferred rather than taken from sales data.

---

## When to use

- `/restaurant menu <name-or-url>` — full menu engineering audit
- "menu analysis for [name]"
- "what should I change about my menu"

---

## The Kasavana & Smith Matrix

Every menu item plots on a 2x2 grid:

| | High Margin | Low Margin |
|---|------------|------------|
| **High Popularity** | **STARS** — protect, feature | **PLOWHORSES** — re-engineer cost or raise price |
| **Low Popularity** | **PUZZLES** — re-merchandise or relocate on menu | **DOGS** — remove |

**Definitions:**
- **Margin** = menu price - food cost
- **High popularity** = item's share of category orders ≥ 70% of (1 ÷ number of items in the category) (Kasavana & Smith's 70% rule); **high margin** = contribution margin ≥ the category's weighted-average margin

---

## Execution Pipeline

### Step 1: Acquire Menu

Ask the user for the menu first (text, photo, PDF or link). Look it up on the web only if the user asks you to, and only for the named restaurant. Sources in priority order:
1. Restaurant website (most accurate)
2. Google Business Profile menu
3. Yelp menu
4. Third-party (Uber Eats, DoorDash) — note prices may include markup
5. Photos of physical menu

```
WebSearch("[name] [city] menu prices")
WebSearch("[name] [city] menu pdf")
```

### Step 2: Catalog Every Item

For each item capture:
- Category (appetizer / entrée / side / dessert / drink)
- Name
- Description (full text)
- Price
- Photo present Y/N
- Position in category (1st, 2nd, 3rd, etc.)
- Any descriptors (chef's special, popular, gluten-free, signature)
- Estimated food cost % (use industry rules of thumb if actual unknown, and label it an assumption):
  - Pasta dishes: 18-25%
  - Steaks/seafood: 30-40%
  - Burgers/sandwiches: 25-32%
  - Pizza: 20-30%
  - Appetizers: 20-30%
  - Desserts: 15-25%
  - Cocktails: 18-22%
  - Wine: 25-35%

### Step 3: Apply Kasavana Matrix

For each item, estimate:
- **Contribution margin** = price - (price × est. food cost %)
- **Popularity** = from the owner's sales data if available; otherwise a labelled guess based on menu position, descriptors, photo presence, review mentions

Plot each item as Star / Plowhorse / Puzzle / Dog.

### Step 4: Score 5 Sub-Dimensions

| Dimension | What to Check | Score (0-20) |
|-----------|---------------|--------------|
| Menu Structure & Layout | Categories logical? Length appropriate? Star placement in golden triangle? | ... |
| Description Quality | Sensory language, true origin details (owner-supplied), ingredient highlights, length 15-30 words? | ... |
| Pricing Psychology | Charm pricing ($14.95 vs $15)? Decoy items? Anchoring (high-price first)? Currency symbols dropped? | ... |
| Photo Presence | Photos for high-margin items? Quality? Consistency? | ... |
| Upsell / Combo Engineering | Add-ons, combos, dessert nudges, drink pairings, sides upgrades? | ... |

### Step 5: Identify Quick Wins

The 5 highest-leverage menu changes:
1. Reposition Stars to the golden triangle (top-right, top-left, first item in category)
2. Rewrite descriptions for Plowhorses to boost margin perception
3. Re-merchandise Puzzles with photos and "chef's pick" badges
4. Remove or replace Dogs (free up real estate)
5. Add 2-3 strategic combos / add-ons to lift average ticket

---

## Pricing Psychology Reference

| Tactic | When to use | Example |
|--------|-------------|---------|
| Charm pricing (.95, .99) | Casual / value-driven concepts | $14.95 vs $15.00 |
| Round pricing (whole dollars) | Premium / fine dining | "32" vs "$32.00" |
| Drop currency symbols | Removes "spending" psychology | "Burger 16" |
| Decoy effect | Anchor a premium item to make others look reasonable | $48 ribeye makes $32 strip steak feel cheap |
| Bracket pricing | 3 price tiers per category (low/mid/high) — mid sells most | $12 / $18 / $26 |
| Avoid price columns | Right-aligned price columns invite price comparison | Inline price after description |
| Avoid dollar signs | Especially in fine dining | $14 → 14 |

---

## Description Quality Rubric

A great menu description (15-30 words):

✅ Uses sensory language (crispy, slow-braised, hand-rolled, charred)
✅ Names 2-3 key ingredients
✅ Mentions true origin or technique, only if the owner confirms it (e.g. wood-fired)
✅ Hints at preparation, using only facts the owner supplied
✅ Differentiates from competitors

❌ Generic ("delicious chicken with vegetables")
❌ Just a list of components
❌ Over 40 words (decision fatigue)
❌ Under 8 words for items > $20 (feels cheap)

---

## Golden Triangle / Eye Tracking

A common menu-design rule of thumb (eye-tracking evidence for it is mixed) suggests diners scan menus in this pattern:

```
1. Top-right corner  ← place 2 highest-margin items here
2. Top-left corner   ← place signature / story-driven items here
3. Center            ← middle ground
4. Bottom-left
5. Bottom-right      ← place items you want LESS attention on
```

Within categories, the first and last items are often thought to get more attention than middle items; treat this as a heuristic, not a measured fact.

---

## Output Template

Save to `RESTAURANT-MENU-[Name].md`:

```markdown
# Menu Engineering Analysis: [NAME]

> **Generated:** [DATE] | **Menu Score:** [X]/100 | **Total Items Analyzed:** [N]

**DISCLAIMER: AI-generated menu analysis. Verify item-level cost data with the owner.**

## Menu Health Snapshot

| Metric | Value | Typical range (rule of thumb, unsourced) |
|--------|-------|---------------------|
| Total items | X | 20-30 (sweet spot) |
| Avg item price | $X.XX | ... |
| Items with photos | X% | 30-50% (digital), 0-20% (print) |
| Avg description length | X words | 15-30 words |
| Estimated avg food cost | X% | 28-32% |
| Pricing strategy | [Charm / Round / Mixed] | ... |

## Kasavana Matrix Distribution

| Quadrant | Item Count | % of Menu |
|----------|------------|-----------|
| Stars (high pop, high margin) | X | X% |
| Plowhorses (high pop, low margin) | X | X% |
| Puzzles (low pop, high margin) | X | X% |
| Dogs (low pop, low margin) | X | X% |

## Item-by-Item Analysis

### Entrées

| Item | Price | Est. Margin | Pop. | Classification | Recommendation |
|------|-------|-------------|------|----------------|----------------|
| Spaghetti Carbonara | $19 | $14.25 | High | Star | Move to top-right of menu; add the dish's real story, if the owner has one |
| Lasagna | $17 | $11.50 | High | Plowhorse | Consider $18.50 (test first; estimate) |
| Branzino | $32 | $22.40 | Low | Puzzle | Add photo, badge "Chef's Pick" |
| Caesar Salad Entrée | $14 | $9.80 | Low | Dog | Remove or convert to half-portion side |

### Appetizers, Sides, Desserts
[same table structure]

## 5 Quick-Win Recommendations

### 1. Reposition Stars to the Golden Triangle
- Move Spaghetti Carbonara to top-right position
- Move Margherita Pizza (signature) to top-left
- Estimated impact (assumption): modest category sales lift; state the assumption used

### 2. Rewrite Plowhorse Descriptions
- Current Lasagna description: "Traditional lasagna with meat sauce." (8 words)
- Suggested: "Hand-layered with slow-braised Bolognese, fresh ricotta, and Grana Padano — [add the dish's real story, if there is one]." (built only from ingredients on the menu)
- Estimated impact (assumption): may support a price increase from $17 → $18.50; test before committing

### 3. Re-Merchandise Puzzles
- Branzino — add photo + "Chef's Pick" badge
- Veal Saltimbocca — pair with house Chianti as a "Tuscany Tasting"
- Estimated impact (assumption): some lift in low-pop high-margin item sales; state the assumption used

### 4. Remove or Convert Dogs
- Caesar Salad Entrée — remove (low margin, cannibalizes appetizer Caesar)
- Three Cheese Ravioli — replace with seasonal special slot
- Expected impact: freed menu real estate + lower waste

### 5. Add 3 Strategic Add-ons
- "Make it a Bolognese" — add ground beef to any pasta for $4 (high margin, estimate)
- "Truffle upgrade" — shaved truffle on any pasta for $7
- "Tiramisu duo" — small tasting + espresso for $8
- Estimated ticket lift (assumption): +$X.XX/cover = +$X,XXX/month at [N] covers; state the attach rate assumed

## Pricing Psychology Audit

| Element | Current State | Recommendation |
|---------|---------------|----------------|
| Charm vs round pricing | Mixed | Standardize on round (concept is mid-premium) |
| Currency symbols | Used | Drop "$" — less price-focus |
| Price alignment | Right-aligned column | Move to inline at end of description |
| Decoy item | None | Add $42 Ribeye to anchor entrée prices down |

## Photo Audit

| Item | Has Photo? | Should It? |
|------|------------|------------|
| Carbonara (Star) | Yes | Yes — keep |
| Branzino (Puzzle) | No | YES — add immediately |
| Lasagna (Plowhorse) | Yes | Yes — but quality is poor, reshoot |
| Caesar (Dog) | No | No — being removed |

## Menu Score Breakdown

| Dimension | Score | Notes |
|-----------|-------|-------|
| Structure & Layout | X/20 | ... |
| Description Quality | X/20 | ... |
| Pricing Psychology | X/20 | ... |
| Photo Presence | X/20 | ... |
| Upsell / Combo Engineering | X/20 | ... |
| **Total** | **X/100** | |

## Revenue Impact Projection (estimate, based on assumptions)

If the 5 quick wins are implemented:
- Assumptions: [list each one, e.g. attach rate, covers, food cost %]
- Avg check size lift (estimate): +$X.XX (X%)
- At [N] daily covers × 30 days: **+$X,XXX/month revenue lift (estimate)**
- Food cost % change: [state the assumption]

## What to Implement First

1. **This week:** Move Stars to golden triangle (zero cost, just menu redesign)
2. **This week:** Add 3 strategic add-ons (each has its own food cost; price for margin)
3. **Within 2 weeks:** Rewrite Plowhorse descriptions; test price rises
4. **Within 30 days:** Reshoot photos for Puzzles + signature items
5. **Within 60 days:** Full menu reprint with all changes

**DISCLAIMER: AI-generated analysis. Always verify item-level food cost and sales mix data with the owner before raising prices or removing items.**
```

---

## Quality Standards

- Every item gets a classification (no skipping)
- Every recommendation includes a revenue impact estimate, labelled as an assumption with the assumption stated
- Pricing recommendations consider local competition and concept tier
- Photo recommendations factor in cost (ask for local quotes; any figure you give is an assumption)
- No invented dish history and no unsourced statistics (see Honesty rules)

**DISCLAIMER: For educational/research purposes only. AI-generated.**
