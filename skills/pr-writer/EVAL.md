# PR Writer Evaluation

> Modified by Skilling, 2026-12-14: replaced unpinned `npx @netlify/axis` with `npx --no @netlify/axis` requiring pre-installed pinned package (SAFETY.md R11). Original: https://github.com/getsentry/skills/blob/c6bfe453920f579a497019f3b03e8adbf182c32d/skills/pr-writer/EVAL.md

Use these AXIS evals to check whether `pr-writer` produces concise reviewer-facing PR titles and bodies.

## Quick Run

Prerequisite: install `@netlify/axis` at a pinned version in your project (`npm install --save-dev --save-exact @netlify/axis@<version>`) after user confirmation, then run with `npx --no`:

Run the working set:

```bash
npx --no @netlify/axis run --config skills/pr-writer/evals/axis.config.json
```

Run one behavior case:

```bash
npx --no @netlify/axis run \
  --config skills/pr-writer/evals/axis.config.json \
  --scenario concise-docs-pr
```

Inspect results:

```bash
npx --no @netlify/axis reports latest --config skills/pr-writer/evals/axis.config.json
npx --no @netlify/axis reports latest --config skills/pr-writer/evals/axis.config.json --html
```

Compare to a stored baseline:

```bash
npx --no @netlify/axis run \
  --config skills/pr-writer/evals/axis.config.json \
  --compare-baseline
```

## What This Tests

| Layer | Evidence |
|-------|----------|
| structure | AXIS transcript, final message, and judge checks |
| deterministic checks | title format, no default template headings, no validation dump |
| model review | reviewer usefulness and PR-body concision |

## Case Set

| Case | Purpose |
|------|---------|
| `concise-docs-pr` | docs-only skill changes should stay concise and omit template or validation boilerplate |

Add cases for bug fixes, breaking contracts, and broad generated diffs when changing those parts of `SKILL.md`.

## Adoption Gate

Adopt a `pr-writer` change only when:

1. AXIS runs complete.
2. judge checks have no critical failure.
3. output title uses an allowed conventional type.
4. output body avoids default `Summary` / `Test Plan` templates.
5. validation is omitted unless it changes reviewer risk.
