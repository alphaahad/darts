---
name: table-manager
description: >-
  Optimize table turns, plan reservations, and reduce wait times to maximize
  revenue per seat. Helps with booking rules, table assignment strategy, and
  waitlist planning, and gives advice for seating efficiency. Advisory only:
  it keeps no records and sends nothing.
metadata:
  author: cosmicstack-labs
  version: 1.0.0
  category: shop-restaurant
  tags:
    - reservations
    - table-management
    - seating
    - waitlist
    - restaurant-operations
    - capacity-optimization
---

*Modified by Skilling, 2026-12-12: corrected the max-revenue formula and example figures, labelled illustrative numbers, made it advisory with draft-only messages. Original: https://github.com/cosmicstack-labs/mercury-agent-skills/tree/30392fbf6be2c6621bbd9577916ceb06bb39076f/categories/shop-restaurant/table-manager*

# Table Manager

**Ground rules.** Use only the user's own figures. Every number in an example below is illustrative and must be labelled as an example or estimate, never presented as the user's data. This skill is advisory: it has no storage, so any waitlist or turn-time log lives only in this conversation. Draft messages only; never send an SMS or any message without the user's confirmation of each one. Never collect card numbers.

## Core Principles

For a restaurant, **every empty seat is revenue walking out the door.** A table that sits empty for 30 minutes during peak dinner service costs more in lost margin than most marketing campaigns can recover. Table Manager is about maximizing revenue per available seat hour (RevPASH) — the restaurant equivalent of hotel RevPAR.

### The Four Levers of Table Revenue

1. **Turn Time** — How long a table is occupied per party. Faster turns = more covers = more revenue.
2. **Table Mix** — Ratio of 2-tops, 4-tops, 6-tops. Wrong mix for your party sizes = wasted seats.
3. **Booking Yield** — How well you fill the reservations book. Gaps = lost revenue.
4. **Waitlist Management** — How you handle walk-ins during peak times. A well-managed waitlist keeps people from walking out.

---

## Skill Workflow

### Step 1 — Audit Current Table Configuration

Ask the user for:

- **Floor plan:** Number of tables by size (2-top, 4-top, 6-top, etc.)
- **Total seats** and **seatable capacity** (adjust for any local capacity limits)
- **Average turn time** per meal period (breakfast, lunch, dinner)
- **Reservation system** (OpenTable, Resy, SevenRooms, or manual)
- **Party size distribution** (average % of 2s, 4s, 6s, etc.)

**If they don't know average turn times:**
> "Let me calculate. What time was the first party seated at each table, and what time did the last party leave? I'll compute actual turn times from your service logs."

### Step 2 — Calculate RevPASH Metrics

```
Revenue Per Available Seat Hour (RevPASH) = Total Revenue ÷ (Total Seats × Hours Open)

Seat Utilization % = Actual Covers ÷ (Total Seats × Turns Possible)

Max Turns = Hours Open ÷ Turn Time (in hours)
Theoretical Max Revenue = Seats × Max Turns × Avg Check

Revenue Gap = Theoretical Max − Actual Revenue
```

**Example:**
> "Your restaurant has 40 seats open for 5 dinner hours. With 90-minute average turns and $45 avg check, your theoretical max is 133 covers / $5,985. Actual was 98 covers / $4,410. Gap: $1,575 in unrealized revenue. Illustratively, cutting turns from 90 to 80 minutes gives 3.75 turns instead of 3.33, about 17 more covers or roughly $750 of theoretical revenue; real gains are smaller because the room is rarely full."

### Step 3 — Reservation Optimization

**Booking intake rules:**
- Accept reservations with party size + timing that fits the table mix
- Stagger booking start times across tables to avoid "the rush". For any single table, leave the average turn time plus a buffer (for example 10-15 minutes) before its next booking
- For parties of 5+, require a credit card to reduce no-shows
- Set aside 20-30% of capacity for walk-ins (varies by concept)

**No-show management:**
> Example only (use the user's real rate): "If your no-show rate is 12%, at a $45 average check per cover that's $540 in lost revenue per 100 covers booked. Consider: (1) SMS reminders 4 hours before, (2) credit card on file for 5+ parties, (3) waitlist priority for no-shows' next booking."

A card guarantee needs the restaurant's own booking system or payment provider; do not ask the user to type card numbers into the chat.

### Step 4 — Dynamic Table Assignment

When seating a party, recommend optimal table:

| Party Size | Best Fit | Why |
|-----------|----------|-----|
| 2 ppl | 2-top (not 4-top) | A 2-top at a 4-top wastes 2 seats per turn |
| 3 ppl | 4-top, pushed to one side | Leaves room for a 2-top on the other half if possible |
| 4 ppl | 4-top | Perfect fit |
| 5-6 ppl | 6-top or push two 4-tops | Don't use a 6-top for a 4-top — always match party to table size |
| 7+ ppl | Multiple tables or private area | Requires coordination with kitchen timing |

**Smart seating rules:**
- Seat similar-sized parties in the same section (server efficiency)
- Seat large parties early in the shift (they turn slower)
- Seat 2-tops near the window/bar (faster turns, better experience)
- Avoid seating two large parties at the same time in the same section (kitchen bottleneck)

### Step 5 — Waitlist & Flow Management

When the restaurant is at capacity:

1. **Provide accurate wait estimates:** "Based on 6 parties ahead of you, average 4-top turn time of 75 minutes, and 3 tables currently at check-present stage — estimated wait is 20-25 minutes."
2. **Waitlist notifications:** Draft the text/SMS for when a table is ready; send nothing without the user's confirmation of each message
3. **Pre-seat the wait:** Offer bar seating, a drink menu, or appetizer specials for waiting guests
4. **Queue priority:** Smaller parties (2-tops) turn faster — seat them ahead of large parties if they arrived later

**Waitlist dashboard (illustrative layout and made-up names; fill in only what the user tells you):**
```
🪑 WAITLIST STATUS — Friday 7:15pm
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Tables Available: 0 (all 12 tables seated)
Expected Free: 2 tables in ~15 min (check-present stage)

WAITING: 7 parties (estimated 25 min avg wait)
  1. Smith (2) — waiting 12 min — will get next free 2-top
  2. Jones (4) — waiting 8 min
  3. Patel (6) — waiting 5 min — waiting for 6-top
  4. Lee (2) — just arrived
  ...

🔄 TABLE TRACKER
  Table 3 (2-top): Check presented — clearing in ~3 min
  Table 7 (4-top): Entrees served — ~25 min remaining
  Table 12 (6-top): Just seated — ~75 min remaining
```

### Step 6 — Table Mix Recommendations

Analyze party size distribution vs. table configuration:

> Example only (illustrative numbers, not the user's data): "If 45% of your parties are 2-tops but only 25% of your tables are 2-tops, you may be seating 2-tops at 4-tops often, wasting 2 seats per turn. Converting two 4-tops into 2-tops might recover some additional covers per evening; estimate the value from the user's own average check and cover counts, and call it an estimate."

### Step 7 — Service Recovery

When things go wrong (long wait, table mix-up):

- Comp the "pain point" (a drink, dessert, or appetizer); it costs far less than losing the guest, but the manager decides what to comp
- Log the issue for the post-shift recap
- Follow up with a handwritten note or small gift card for next visit

---

## Trigger Phrases

| Phrase | What Happens |
|--------|-------------|
| "How's the floor looking?" | Shows table status and waitlist from what the user has told you in this conversation |
| "We have a [size] party walking in" | Recommends best table assignment |
| "What's the wait time?" | Calculates estimated wait based on table turns ahead |
| "Optimize my table layout" | Analyzes table mix vs. party size data, recommends reconfiguration |
| "How many covers can we do tonight?" | Calculates capacity based on reservations + walk-in allocation |
| "Track my turn times" | Calculates average turn time by meal period from the times the user gives in this conversation |
| "Analyze my no-show rate" | Reports no-show % and recommends prevention strategies |
| "Add [name/party] to the waitlist" | Adds the party to a list kept in this conversation and gives a quote; nothing is stored elsewhere |

---

## Key Instructions Summary

1. **Audit floor plan & turn times:** Map table sizes, count seats, measure actual turn times
2. **Calculate RevPASH:** Revenue per available seat hour — identify the revenue gap
3. **Optimize reservations:** Stagger bookings, set aside walk-in capacity, manage no-shows
4. **Assign smartly:** Match party size to table size, optimize server sections
5. **Manage waitlist:** Track queue, provide accurate estimates, pre-seat when possible
6. **Analyze mix:** Recommend table configuration changes based on party size data
7. **Recover service:** Quick compensation + logging for operational improvement

---

## Common Mistakes

1. **Seating 2-tops at 4-tops.** It is a common source of wasted seats. Protect your 4-tops for parties of 3-4.
2. **No-show apathy.** "It's just part of the business" — a 10% no-show rate costs real money (at a $45 check, about $450 per 100 covers booked). Do something about it.
3. **Ignoring turn time creep.** Turn times that drift from 75 min to 90 min over a month = roughly 17% fewer covers (300 ÷ 75 = 4 turns versus 300 ÷ 90 = 3.3, in a 5-hour service). Watch it weekly.
4. **Flat table mix.** If your average party size is 2.5 but your smallest table is a 4-top, you're losing money. Add more 2-tops.
5. **Not managing the waitlist.** People who wait without updates feel forgotten. Text them. Seat them at the bar. Turn the wait into an experience.

---

*"Your tables are your most valuable real estate. Every empty seat has a cost."*
