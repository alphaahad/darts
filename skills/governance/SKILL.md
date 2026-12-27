---
name: governance
description: Govern how the design system evolves (SemVer for tokens/components, the contribution workflow, deprecation policy, and change communication). Use when the user wants to add/promote/deprecate a component or token, decide a version bump, set up a contribution process, or keep the system from fragmenting.
# `invocation:` was not a field Claude Code reads - unknown frontmatter keys are
# ignored without an error, so these six were auto-invocable the whole time they
# were marked user-only. This is the field that actually does it.
disable-model-invocation: true
---

> Modified by Darts, 2026-12-27: fix for SAFETY.md (see CHANGES.md). Original: https://github.com/plugin87/ux-ui-agent-skills/tree/d0ee2fa38edea5eba0b3d3a4a43f6b7e9ab923a6/.claude/skills/governance

# Skill: Governance

## Requirements

runs, so it gives no verdict.

> Skills kit is not installed here, so no gate ran and nothing below is
> measured." Then work from this file and general practice, under three rules.
> Do not guess or cite the contents of a kit file you could not open. State no
> measured number (no contrast ratio, no N/N, no "passes WCAG"): write "not
> that names every gate script this file tells you to run, then the install

Keep the system consistent as it grows. Apply versioning, contribution, and deprecation rules.

## Steps
1. Read the project's design-system governance rules (SemVer table, contribution workflow, deprecation policy, change comms), if present; otherwise use the rules below.
2. Classify the change: **major** (breaking: renamed/removed token or prop, changed anatomy/default), **minor** (additive: new token/component/variant/optional prop), **patch** (fix: contrast/bug/doc/value tweak in tolerance).
3. For a **new** component/token: confirm it serves a real, repeated need (≥ 2 places) before promoting product → candidate → core. Design it to the full quality bar (the project's Component Quality Bar).
4. For a **deprecation**: mark with reason + replacement + removal version; keep working ≥ 1 minor cycle; provide a migration map ; remove only in a major.
5. Add a changelog entry; ask the owner to wire any new file into their project's documentation index.

## Verification (definition of done)
- Change has a SemVer level **and** a changelog entry.
- Removals have a deprecation window, a replacement, and a migration table.
- New spec meets the 8-state + a11y + token-mapping bar and is reachable via the router.
- Run the project's token validator if one exists; contrast re-checked if colors changed.
