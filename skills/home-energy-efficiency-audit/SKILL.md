---
name: audit-home-energy-efficiency
description: Use when assessing a home's energy performance, identifying efficiency upgrades, or preparing for weatherization improvements (US-based method; ask for the user's country first)
source: DOE "Home Energy Score" methodology; RESNET HERS Index standards
tags: [energy-efficiency, home-audit, weatherization, sustainability]
---

*Modified by Skilling, 2026-12-12: removed the self-asserted `verified: true` label, an unconfirmed ENERGY STAR standard citation, the unsourced statistics and the ended federal tax-credit figure; scoped to the US; added professional-testing and hazard notes. Original: https://github.com/jeffreytse/grimoire-core/tree/8556c2c664f41b2c23cea5128104d985b5a2a5f7/skills/home/renovation/skills/audit-home-energy-efficiency*

# Audit Home Energy Efficiency

Systematically evaluate a home's energy performance and produce a prioritized upgrade roadmap with rough payback estimates.

**Scope.** This method is built on United States practice (DOE, IECC, RESNET, SEER/AFUE ratings, US incentive programs). At the start, ask the user which country they are in. Outside the US, say clearly which parts (HERS index, IECC, US incentives, ACH50 targets) do not apply directly and use the local equivalents (for example, the national energy rating scheme and local standards) or ask the user to check them.

**This is general information, not professional advice.** Combustion safety, electrical, asbestos and structural questions need a qualified, certified professional. Say so whenever your findings touch them.

## Why This Approach

A systematic assessment tends to find the highest-return improvements (air sealing and insulation) that owners miss when they focus on visible upgrades such as new windows. The method follows common practice from the DOE Home Energy Score, ENERGY STAR program partners and RESNET-certified raters. Savings and payback figures below are rough rules of thumb that vary a lot with climate, fuel prices and the starting condition of the house; treat them as ballparks and ask the user to confirm with quotes and a certified auditor.

## Steps

1. **Gather 12 months of utility data.** Collect electricity and gas bills; calculate energy use intensity (EUI = total BTU / conditioned sq ft). Establish a baseline before any changes.

2. **Conduct a visual envelope inspection.** Inspect attic insulation depth (R-value), wall insulation type, basement/crawlspace conditions, window age and glazing type, and door weatherstripping. See the hazard check below before anyone disturbs insulation.

3. **Blower door test (or estimate air leakage).** A certified rater uses a blower door to measure ACH50 (air changes per hour at 50 pascals). Commonly cited targets are about 7 ACH50 or less for existing homes and about 3 or less for new construction, but check the target for the user's climate zone and local code. Without equipment, check for drafts at outlets, switches and penetrations. The blower-door test itself should be done by a certified professional.

4. **Inspect the HVAC system.** Note equipment age, SEER/AFUE ratings, filter condition, duct location (conditioned vs. unconditioned space), and duct sealing quality. Check thermostat type.

5. **Assess water heating.** Record water heater age, fuel type, and EF/UEF rating. Check pipe insulation on the first 6 feet of hot and cold lines.

6. **Evaluate lighting and appliances.** Inventory incandescent vs. LED fixtures; note major appliance energy ratings (refrigerator, washer/dryer, dishwasher).

7. **Estimate the HERS index score.** Use RESNET methodology or a certified rater: 100 represents a reference home built to the 2006 IECC; 0 represents net-zero. A lower score means a more efficient home. A calculation from a certified rater is the reliable one; an estimate from an AI is only a rough guide.

8. **Prioritize by payback period.** Rank improvements roughly: air sealing (shortest payback), attic insulation, HVAC replacement, windows (longest). Typical ranges depend heavily on the house; ask for local contractor quotes before presenting any dollar figure as likely. Lead with the highest return.

9. **Identify available incentives.** Check what federal, state and utility incentives currently apply to the user's location and the upgrades in question. Programs and amounts change often and some federal credits have ended, so do not quote figures from memory: send the user to the official programs (for example energy.gov, the ENERGY STAR site, their state energy office and their utility) to confirm what is available now.

10. **Produce a written audit report.** Document findings, recommended measures, estimated costs, estimated annual savings, simple payback, and incentive eligibility for each measure. Label every estimate as an estimate.

## Hazard check before work

- **Attic insulation:** loose-fill insulation that looks like pebbly gray-gold material may be vermiculite, which can contain asbestos. Do not disturb it. Have it tested and handled by a qualified professional.
- **Old wiring:** if the home has knob-and-tube wiring, do not blanket it with insulation. Have a licensed electrician assess it first.
- **Combustion appliances:** see the rules below.

## Rules

- Always establish a pre-retrofit energy baseline before recommending improvements.
- Never recommend window replacement before addressing air sealing and insulation; windows usually have the longest payback of the common upgrades.
- Combustion safety testing (CO and spillage) must accompany any air-sealing work in homes with gas or other combustion appliances, and should be done by a qualified professional.
- Report HERS index relative to local climate zone for accurate benchmarking.
- Recommend a licensed professional for electrical, gas, asbestos and structural questions; never present your own findings as a substitute.

## Common Mistakes

- **Replacing windows first.** Window replacement is costly with a long payback, while air sealing is usually far cheaper with a much shorter one.
- **Ignoring duct leakage.** Ducts in unconditioned attics can lose a significant share of conditioned air; duct sealing often has better return than equipment upgrades.
- **Oversizing replacement HVAC.** Bigger is not better; oversized systems short-cycle, reduce comfort, and increase humidity. Use a Manual J load calculation.
- **Missing combustion safety.** Tightening a home with gas appliances without testing can cause backdrafting and carbon monoxide poisoning risk.

## When NOT to Use

- When a certified energy auditor has already produced a recent report (within 2 years)
- When the home is already net-zero or HERS-rated below 50
- When the goal is purely cosmetic renovation with no systems changes
