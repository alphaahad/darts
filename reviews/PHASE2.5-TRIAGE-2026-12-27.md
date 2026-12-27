# Phase 2.5 duplicate & low-usefulness triage, 2026-12-27

Read-only analysis of the 6 pairs in [DUPLICATES-2026-12-21.md](DUPLICATES-2026-12-21.md)
and the score-1 skills in [USEFULNESS-2026-12-21.md](USEFULNESS-2026-12-21.md).
**No skills were edited or deleted here** — these are recommendations for the
maintainer's option cards. Counts below are from the current working tree
(2,716 approved), so a few descriptions already differ from the 21 Dec snapshot.

## Decision summary (for option cards)

| # | Item | Recommendation | One-line reason |
|---|---|---|---|
| 1 | `market-research` ↔ `product-research` (and the 4 other research-ops pairs) | **Differentiate description**, keep all 4 skills | Source descriptions were overwritten with identical R13 audit notes; the SKILL.md bodies and 3 unique scripts each are distinct. |
| 2 | `doc-coauthoring` ↔ `getsentry-doc-coauthoring` | **Merge-or-retire** the Getsentry fork (or keep both explicitly as upstream + attributed fork) | SKILL.md bodies are identical apart from a 5-line Attribution footer; no unique behaviour. |
| 3 | `seo-ai-visibility` | **Minimal edit to 3/3** | Restore the real trigger description in `source.json`; add a concrete output-format line to `SKILL.md`. |
| 4 | `smb-router` | **Minimal edit to 3/3** | Restore the real trigger description in `source.json`; label the existing recommendation shape as an output format. |
| 5 | `stripe-docs` | **Minimal edit to 3/3** | Description is already good; add a short example-output line to `SKILL.md`. |

## Duplicate pairs: actual content vs description overlap

### Research-ops cluster (5 of the 6 flagged pairs)

Pairs: `market-research` ↔ `product-research` (1.00),
`clinical-research` ↔ `product-research` (0.67),
`clinical-research` ↔ `market-research` (0.67),
`product-research` ↔ `research-finance` (0.62),
`market-research` ↔ `research-finance` (0.62).

- **Author/source (all four):** `alirezarezvani` / `github.com/alirezarezvani/claude-skills`,
  paths `research-ops/skills/<id>` @ `40b19f35dbeb989f87fae219f700cbc7af635a61`,
  MIT, Class B, category `engineering/fullstack`.
- **Cause of the 0.62–1.00 overlap is description-only.** All four `source.json`
  descriptions currently hold QA notes rather than a skill description:
  - `market-research`, `product-research`:
    `config_loader.py / onboard.py default to writing config in ~/.config/research-ops/ (R13).` (identical, 89 chars)
  - `clinical-research`:
    `Has R23 clinical disclaimer, but config_loader.py / onboard.py default to writing config in ~/.config/research-ops/ (R13).`
  - `research-finance`:
    `Has R23 decision-support disclaimers, but config_loader.py / onboard.py default to writing config in ~/.config/research-ops/ (R13).`
  Their `SKILL.md` frontmatter descriptions are distinct, specific and within the
  500-character schema limit (e.g. `market-research` = TAM/SAM/SOM, survey sample
  sizes, segmentation; `product-research` = study design, saturation, insight
  synthesis; `clinical-research` = endpoints, power, phase-gate feasibility;
  `research-finance` = R&D budgets, burn/runway, capex vs opex).
- **Actual SKILL.md overlap:** ~0.52–0.53 line similarity (`difflib`), entirely
  from the shared 147-line research-ops scaffold. All four share 3 helper scripts
  (`ar_evaluator.py`, `config_loader.py`, `onboard.py`), but each has 3 unique
  domain scripts and unique references/assets:
  - `market-research`: `market_sizer.py`, `sample_size_planner.py`, `segmentation_scorer.py`
  - `product-research`: `study_designer.py`, `saturation_planner.py`, `insight_synthesizer.py`
  - `clinical-research`: `endpoint_selector.py`, `sample_size_estimator.py`, `phase_gate_scorer.py`
  - `research-finance`: `program_budget_planner.py`, `burn_runway_tracker.py`, `capex_vs_opex_router.py`
- **Recommendation:** **differentiate description + keep all four.** Replace the
  four `source.json` descriptions with the corresponding `SKILL.md` frontmatter
  descriptions; that alone drops all 5 pairs below the 0.6 shingle threshold and
  raises `market-research` and `product-research` from usefulness 1/3 to 2/3.
- **Related finding for the maintainer (out of scope here):** the audit note in
  those descriptions points to a real R13 issue in approved Class B skills —
  `config_loader.py` and `onboard.py` default to writing under
  `~/.config/research-ops/`. That declaration/behaviour mismatch deserves a
  separate review decision, not a silent description-only fix.

### `doc-coauthoring` ↔ `getsentry-doc-coauthoring` (0.67)

- **Authors/sources:** `anthropics` / `github.com/anthropics/skills`, path
  `skills/doc-coauthoring` @ `c82f95bc9d46711013adb11f692bcd915f559ce0`
  (verified creator), vs `getsentry` / `github.com/getsentry/skills`, path
  `skills/doc-coauthoring` @ `c6bfe453920f579a497019f3b03e8adbf182c32d`.
  Both Apache-2.0, Class A, `media/technical-writing`.
- **Actual SKILL.md overlap:** 375 vs 379 lines; `difflib` shows **only one
  hunk**: the Getsentry copy appends a 5-line `## Attribution` section referencing
  `anthropics/skills`. The workflow text is byte-for-byte identical.
  `getsentry-doc-coauthoring`'s `source.json` description also ends mid-sentence
  with `This workflow helps...`.
- **Recommendation:** **merge-or-retire `getsentry-doc-coauthoring`**, keeping the
  Anthropic original (verified creator, earlier commit, no derived-content
  questions). If the maintainer prefers to keep a credited GetSentry fork for
  source diversity, label it explicitly as an attributed derivative and fix its
  truncated description; otherwise retire with a dated record in `DECISIONS.md`,
  preserving attribution on the Anthropic entry.

## Score-1 usefulness skills: minimal edits to reach 3/3

Rubric in `scripts/score_usefulness.py`: trigger clarity (40–600 chars with
"use when/for/this/to" or an action-verb opening) + non-overlap + testability
(>=3 list/numbered steps or >=2 `##`/`###` headings, **and** the literal word
`example`, `output`, `template` or `format` in `SKILL.md`). All three score-1
skills below currently have non-overlap = 1, so each needs trigger + testability.

### `seo-ai-visibility` (1/3: trigger 0, distinct 1, testable 0)
- `anthropics` / `anthropics/knowledge-work-plugins`, `marketing/seo`, Apache-2.0, Class A.
- `source.json` description is the placeholder `Skill for seo-ai-visibility.`
  (28 chars), while `SKILL.md` frontmatter has a 903-char, very concrete
  trigger ("Use this whenever the owner talks about being found online…",
  naming "SEO audit", "GEO", "AEO", "AI search visibility", etc.).
- `SKILL.md` already has 12 headings and 31 bullet/numbered steps (Step 1–7),
  but none of the rubric's words `example|output|template|format` appear, so
  testability scores 0.
- **Minimal edit:** set `source.json.description` to a <=600-char "Use when…"
  condensation of the frontmatter trigger (keeping the distinct SEO + AI-answer
  triggers), and add a 2–3 line `## Output format` section to `SKILL.md`
  describing the Step 7 deliverable (prioritised audit findings, fixes applied,
  recheck date). No change to behaviour, licence or classification.

### `smb-router` (1/3: trigger 0, distinct 1, testable 0)
- `anthropics` / `anthropics/knowledge-work-plugins`, `business/small-business`, Apache-2.0, Class A.
- `source.json` description is `Skill for smb-router.` (21 chars); `SKILL.md`
  frontmatter has an explicit trigger ("Trigger whenever the owner asks 'what
  can you do,' 'help me with my business,' … or any open-ended business request
  that doesn't clearly match a single skill").
- `SKILL.md` has 10 headings and 14 steps plus a worked "Quick start" example
  dialogue, but never uses the words `example|output|template|format`, so
  testability scores 0.
- **Minimal edit:** set `source.json.description` to a <=600-char "Use when…"
  condensation of the frontmatter trigger, and retitle/annotate the worked
  dialogue as `## Example output` (or add a one-line "Output format: single
  best-match recommendation + confirmation prompt"). No change to routing logic.

### `stripe-docs` (1/3: trigger 1, distinct 1, testable 0)
- `stripe` / `github.com/stripe/ai`, `engineering/backend`, MIT, Class A,
  verified creator. Description was repaired on 2026-12-27 from `>-` to the real
  "Use when the user or agent needs to read, search, or look up Stripe
  documentation…" text, so trigger clarity and non-overlap are already 1 each.
- `SKILL.md` is a 47-line command reference with 3 `##` headings and 6 command
  examples, but no `example|output|template|format` word; it also never states
  what a successful command returns.
- **Minimal edit:** add a 2-line `## Example output` block showing that
  `stripe docs /payments` returns Markdown for the docs page (and that
  `stripe docs search` returns matching pages/links). No change to commands,
  licence or classification.

## Suggested card sequence
1. Card A — research-ops: fix the 4 corrupted descriptions (keep all 4 skills).
2. Card B — `getsentry-doc-coauthoring`: retire as duplicate vs keep as attributed fork.
3. Card C — the three score-1 skills: apply the minimal description/format edits above.
4. Separate review — the `~/.config/research-ops/` R13 default-path declaration issue in the 4 Class B skills.
