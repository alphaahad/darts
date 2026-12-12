# Worked Example — Medical Bill Decoder

*Modified by Skilling, 2026-12-12: corrected the vaccine-administration flag (not unbundling), removed the invented price range and outcome range, removed the false claim that a review stops collections, stated the US scope, aligned the disclaimer. Original: https://github.com/mohitagw15856/pm-claude-skills/tree/17867dca4d3890e53421334fc7abd6b838970a99/plugins/pm-decoders/skills/medical-bill-decoder/references/worked-example.md*

## The brief

(US example: US billing codes, EOB and hospital rules.)

Devon got a $2,340 bill after an ER visit for a cut requiring stitches (in-network hospital, insured, $1,500 deductible mostly unmet). The bill has five lines with codes he doesn't recognize, and the EOB says "patient responsibility: $2,340." He asks: "is any of this wrong, and do I just… pay it?"

## The output

### Bill Decode: Riverside General ER — visit of March 12

**The verdict:** Don't pay yet. Two lines deserve a question (the $1,240 visit level and the $210 administration charge), one (the $215 "supplies" line) needs an itemized check, and this bill qualifies you to ask about financial assistance *before* any payment.

**Line-by-line decode**

| Line | Code | Plain English | Billed | Flag |
|---|---|---|---|---|
| ER visit level 4 | 99284 | "Moderately complex ER visit" | $1,240 | 🟡 Level check — stitches for a simple laceration is often a level 3 (99283); level 4 requires more complexity than the note may support |
| Laceration repair | 12002 | Stitching a 2.6–7.5cm cut | $580 | 🟢 Matches the treatment |
| Tetanus vaccine | 90714 | The shot itself | $95 | 🟢 Normal |
| Vaccine admin | 96372 | A code for giving an injection or shot | $210 | 🟡 Check the code and the price — vaccine administration is normally billed with its own vaccine-administration code, so ask billing why this code was used, and why the fee is more than double the cost of the vaccine itself. Ask for the facility's price for this service rather than assuming a range |
| Supplies, misc | — | Unitemized "supplies" | $215 | 🔴 No code, no itemization — you're entitled to a line-level breakdown |

**What to do, in order**
1. **Request the fully itemized bill** (script below) — "supplies, misc" and the visit-level coding can't be evaluated without it, and hospitals routinely adjust when asked.
2. **Ask about the two flags** — the level-4 code against the visit notes, and the $210 administration charge and its code. Also note that the EOB shows the full billed amount as patient responsibility for an in-network visit; ask the insurer why no network discount was applied.
3. **Ask about financial assistance** — in the US, non-profit hospitals must have a financial-assistance policy, and asking costs nothing. Also ask the billing office, in writing, to hold the account from collections while it is under review.
4. Only then discuss a payment plan on what remains — never on the pre-review number.

**The scripts**
- *Itemized bill:* "I'm requesting a fully itemized bill with CPT/HCPCS codes for every line, including the 'supplies' entry, before making any payment."
- *Coding question:* "The visit is coded 99284. Could you review whether the documentation supports level 4 rather than 99283? Please have coding review it."
- *The call:* "I'd like to resolve this today. Given the coding questions on two lines, what adjustment can you offer? I'm also requesting your financial-assistance application."

**Outcome:** no one can promise a result. Corrections and assistance can reduce a bill, but the amount is unknown until the hospital and insurer respond. Keep every payment deadline on the bill in view: do not assume a dispute stops collections unless the billing office confirms a hold in writing.

*This is a plain-language reading of a bill, not medical, legal or financial advice. Billing rules vary by country, state and plan; confirm anything important with your insurer, your state insurance regulator, a patient advocate or another qualified professional.*

## Why it's shaped this way

- **Every code becomes English first** — the entire premise: nobody can dispute what they can't read.
- **Flags target two common problems** — visit-level upcoding and a questionable administration code or fee — and ask for the facility's own prices rather than quoting an unsourced "typical" range.
- **"Supplies, misc" is flagged for what's missing** rather than guessed at — the skill demands itemization before judgment, never invented breakdowns.
- **The order of operations puts assistance before payment plans** — sequencing is the judgment; paying first forfeits leverage the skill exists to preserve.
- **Scripts are quotable verbatim** — the deliverable is words to say, because the phone call is where the money moves.
- **No outcome is promised** — honest expectations, per the anti-patterns.
