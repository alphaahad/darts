---
name: estimator-engine
description: "Use when calculating service estimates for jobs. Computes a price and range from square footage (or bedroom count for apartments), a standard or premium region, and add-ons, using a rate card you supply. The rates shown are examples only."
version: "1.0.0"
author: "hewi333 (AI-assisted; upstream metadata credits Hermes Agent)"
license: MIT
metadata:
  hermes:
    tags: [estimator, pricing, small-business, service-quoting]
---

*Modified by Skilling, 2026-12-12: description now matches the body; added confirm-before-create/send rules; removed references to a non-existent `estimator` Python module, corrected the worked-example totals, made the rate-card instruction fit a no-code skill, noted that the agent keeps no estimate counter, and made the tier ranges non-overlapping. Original: https://github.com/hewi333/Mom-n-Pop-Skills/tree/70a22739efb5650a27fedba4082ba48b1d53e9fd/skills/estimator-engine*

# Estimator Engine — Service Pricing Calculator

## Overview
A pricing method for a service business. Takes property/job details and returns a structured estimate with line items, a range, and a confidence level, calculated step by step by the agent from the rate card below. No code or `estimator` module ships with this skill; the Python-style blocks are illustrations of the data shape only.

**Confirm before acting.** The agent only calculates and shows the estimate in chat. It must show the estimate and the customer details it would use, and ask the user to confirm, before it creates any CRM record or QuickBooks estimate, generates a PDF, or emails or texts anything to a customer. Ask again for each separate action. Use only tools the user has connected and approved.

## When to Use
- **Website estimator form** — visitor enters sqft, gets instant price range
- **Referral qualification** — quick ballpark before site visit
- **Agent drafts formal estimate** — detailed line items the user can review and, once they confirm, enter in their own accounting tool

## Don't Use For
- Dynamic pricing / demand-based surges
- Multi-trade construction estimates
- Recurring subscription pricing

## Configuration

All pricing is **config-driven**. Give the agent your own rate card: paste it in chat or keep it in a file in your working folder. The numbers shown are
**EXAMPLES** — replace them with your real rate card.

```python
# Example configuration — REPLACE ALL VALUES with your own rates
PRICING_CONFIG = {
    "regions": {
        "standard": {
            "label": "Standard Region",
            "counties": ["[REGION_1]", "[REGION_2]"]  # list your service areas here
        },
        "premium": {
            "label": "Premium Region",
            "counties": ["[PREMIUM_REGION_1]"]  # e.g., further travel, higher costs
        }
    },
    "residential_commercial": {
        "standard": {
            "tiers": [
                {"max_sqft": 1000, "rate_per_sqft": 1.55, "minimum": 1200, "cigarette_ext_addon": 350},
                {"max_sqft": 1500, "rate_per_sqft": 1.30, "minimum": 0, "cigarette_ext_addon": 450},
                {"max_sqft": 2500, "rate_per_sqft": 1.25, "minimum": 0, "cigarette_ext_addon": 550},
                {"max_sqft": 5000, "rate_per_sqft": 1.20, "minimum": 0, "cigarette_ext_addon": 650},
                {"max_sqft": 10000, "rate_per_sqft": 1.15, "minimum": 0, "cigarette_ext_addon": 750},
                {"max_sqft": 999999, "rate_per_sqft": 1.10, "minimum": 0, "cigarette_ext_addon": 850}
            ],
            "addons": {
                "pet_trauma_per_sqft": 0.35,
                "surface_defense_per_sqft": 0.35,
                "high_rise_flat": 350
            }
        },
        "premium": {
            "tiers": [
                {"max_sqft": 1500, "rate_per_sqft": 1.70, "minimum": 1500, "cigarette_ext_addon": 450},
                {"max_sqft": 2500, "rate_per_sqft": 1.55, "minimum": 0, "cigarette_ext_addon": 550},
                {"max_sqft": 5000, "rate_per_sqft": 1.50, "minimum": 0, "cigarette_ext_addon": 650},
                {"max_sqft": 10000, "rate_per_sqft": 1.45, "minimum": 0, "cigarette_ext_addon": 750},
                {"max_sqft": 999999, "rate_per_sqft": 1.40, "minimum": 0, "cigarette_ext_addon": 850}
            ],
            "addons": {
                "pet_trauma_per_sqft": 0.35,
                "surface_defense_per_sqft": 0.35,
                "high_rise_flat": 350
            }
        }
    },
    "apartments": {
        "standard": {
            "rates": {"1_bed": 900, "2_bed": 1000, "3_bed": 1100},
            "addons": {"pet_trauma_flat": 150, "surface_defense_flat": 100}
        },
        "premium": {
            "rates": {"1_bed": 900, "2_bed": 1000, "3_bed": 1100},
            "premium_surcharge_flat": 500,
            "addons": {"pet_trauma_flat": 150, "surface_defense_flat": 100}
        }
    },
    "estimate_number_prefix": "EST",
    "estimate_valid_days": 30,
    "range_uncertainty_pct": 0.15  # ±15% around calculated total
}
```

> ⚠️ **The numbers above are EXAMPLES.** They show the *structure* of a tiered
> pricing model (per-sqft rates, minimums, add-on surcharges, region differentials).
> Replace every value with your own business's actual rates.

## Pricing Model Structure

### Location Tiers
- **Standard Region:** Your local/primary service area (lower travel cost)
- **Premium Region:** Further service areas with higher travel cost

### Property Types
1. **Residential / Commercial** — priced by square footage tiers
2. **Apartments** — flat rate by bedroom count

### EXAMPLE Pricing (Standard Region)

#### Residential / Commercial — Base Treatment

| Square Footage | Rate (psf) | Ext Add-on (Cigarette >5yrs) |
|---|---|---|
| 1,000 sf or less | $1.55 psf (min $1,200) | +$350 |
| 1,001–1,500 sf | $1.30 psf | +$450 |
| 1,501–2,500 sf | $1.25 psf | +$550 |
| 2,501–5,000 sf | $1.20 psf | +$650 |
| 5,001–10,000 sf | $1.15 psf | +$750 |
| 10,000 sf or more | $1.10 psf | +$850 |

**Add-ons (Standard):**
- Pet/Trauma: +$0.35 psf
- Surface Defense: +$0.35 psf
- High Rise Condo: +$350 per job

#### Apartments — Base Treatment

| Unit Size | Base Price |
|---|---|
| 1 Bedroom | $900 |
| 2 Bedroom | $1,000 |
| 3 Bedroom | $1,100 |

**Add-ons (Standard Apartments):**
- Pet/Trauma: +$150
- Surface Defense: +$100

### EXAMPLE Pricing (Premium Region)

#### Residential / Commercial — Base Treatment

| Square Footage | Rate (psf) | Ext Add-on (Cigarette >5yrs) |
|---|---|---|
| 1,500 sf or less | $1.70 psf (min $1,500) | +$450 |
| 1,501–2,500 sf | $1.55 psf | +$550 |
| 2,501–5,000 sf | $1.50 psf | +$650 |
| 5,001–10,000 sf | $1.45 psf | +$750 |
| 10,000 sf or more | $1.40 psf | +$850 |

**Add-ons (Premium):**
- Pet/Trauma: +$0.35 psf
- Surface Defense: +$0.35 psf
- High Rise Condo: +$350 per job

#### Apartments — Base Treatment

Same base rates as Standard, plus a **Premium Region surcharge** of +$500 to each tier.

**Add-ons (Premium Apartments):**
- Pet/Trauma: +$150
- Surface Defense: +$100

---

### CALCULATION RULES

1. **Determine location:** Standard or Premium (based on configured region mapping)
2. **Determine property type:** Residential/Commercial or Apartment
3. **For Res/Comm:** find sf tier → multiply rate × square footage (apply minimum if applicable)
4. **For Apartments:** use flat rate by bedroom count
5. **Add applicable surcharges:** Pet/Trauma, Surface Defense, Ext (cigarette >5yrs), High Rise
6. **Premium apartments:** add the configured premium surcharge to the flat rate

### Minimums (from pricing tables)
- **Standard Res/Comm ≤1,000 sf:** $1,200 minimum (example)
- **Premium Res/Comm ≤1,500 sf:** $1,500 minimum (example)
- **Apartments:** flat rates already include minimums

## Data Shape (illustrative, no code included)

### Input Schema
```python
class EstimateRequest:
    property_address: str          # Full address (used to determine region/location)
    property_type: str             # "residential_commercial" or "apartment"
    sqft: int = 0                  # Required for residential_commercial
    bedrooms: int = 0              # Required for apartment (1, 2, or 3)
    is_premium_region: bool = False  # Auto-determined from region config, but can override
    add_ons: List[str] = []        # ["pet_trauma", "surface_defense", "cigarette_ext", "high_rise"]
```

### Output Schema
```python
class EstimateResponse:
    estimate_number: str           # EST-YYYY-NNNN
    line_items: List[LineItem]
    subtotal: float
    total: float
    range_low: float               # -15% for uncertainty
    range_high: float              # +15% for uncertainty
    confidence: str                # high: all inputs given and within the rate card; medium: some assumed; low: rough guess
    assumptions: List[str]
    valid_days: int = 30
```

### Line Item Structure
```python
class LineItem:
    description: str
    quantity: float
    unit: str                      # "sf", "each", "job"
    unit_price: float
    total: float
    notes: str
```

## Worked Calculations (example rates)

Agent steps are done by calculating in the reply, not by running code.

### Website estimator: Standard Res/Comm, 2,500 sf, pet/trauma and surface defense
- Tier 1,500-2,500 sf = $1.25/sf. Base: 2,500 x $1.25 = $3,125
- Pet/Trauma: 2,500 x $0.35 = $875
- Surface Defense: 2,500 x $0.35 = $875
- Total $4,875. Range (+/-15%): $4,144 to $5,606, shown as "Estimated $4,100-$5,600 (est. $4,875)"

### Quick ballpark: Standard Res/Comm, 2,000 sf, pet/trauma only
- Base: 2,000 x $1.25 = $2,500
- Pet/Trauma: 2,000 x $0.35 = $700
- Total $3,200. Range (+/-15%): $2,720 to $3,680

### Quick quote: Premium apartment, 2-bed, pet/trauma
- 2-bed $1,000 + Premium surcharge $500 + Pet/Trauma $150 = $1,650
- Range (+/-15%): $1,403 to $1,898, plus a disclaimer that it is a ballpark

### Formal estimate: Premium apartment, 2-bed, pet/trauma and surface defense
- $1,000 + $500 (Premium) + $150 (Pet/Trauma) + $100 (Surface Defense) = $1,750 total
- Range (+/-15%): $1,488 to $2,013
- Show the line items and ask the user to confirm. Only after a clear yes, and only with tools the user has connected, create the CRM record, the QuickBooks estimate or a PDF. Ask again before emailing anything to the customer.

### Batch quote for a list of properties
Work through each property in turn, show the quotes as a table, and stop. Creating records or sending quotes for the list needs the user's confirmation for the batch, with the list shown.

## Common Pitfalls

1. **Region misclassification** — Make sure your region mapping is configured correctly and matches across estimator-engine, website, and CRM
2. **Property type confusion** — Apartments use flat bedroom rates, NOT square footage pricing
3. **Premium apartment surcharge** — Must add the configured premium surcharge to the flat rate for Premium Region apartments
4. **Cigarette >5yrs** — Only applies to Res/Comm, as an "Ext Add-on" flat fee per tier (not per sf). The example config has no apartment cigarette add-on; do not invent one
5. **Minimums** — Check configured minimums for small square footage tiers
6. **High Rise Condo** — Flat fee per job (applies to both Standard and Premium)
7. **Pet/Trauma + Surface Defense** — Both are per-sf for Res/Comm, flat fee for Apartments

## Verification Checklist

- [ ] Region correctly maps to Standard vs Premium (from your config)
- [ ] Property type determines pricing method (sf tiers vs bedroom flat rate)
- [ ] Square footage tier lookup returns correct rate
- [ ] Minimums enforced (from your config)
- [ ] Add-ons calculate correctly (per-sf for Res/Comm, flat for Apartments)
- [ ] Cigarette >5yrs uses tier-based flat fee (not per-sf) and is not applied to apartments
- [ ] Premium apartments add surcharge to flat rate
- [ ] High Rise Condo adds configured flat fee
- [ ] Range ±15% around calculated total
- [ ] Estimate number format: EST-YYYY-NNNN (sequential; ask the user for the next number, the agent keeps no counter)
- [ ] Output includes assumptions list for transparency
