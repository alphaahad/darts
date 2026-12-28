# Darts Documentation Index

- [AUTOMATION.md](AUTOMATION.md) — GitHub Actions workflows and monitoring scripts (CI, sandbox, monthly monitor, upstream drift watch, two-step PR triage bot).
- [MCP-DIRECTORY-SUBMISSIONS.md](MCP-DIRECTORY-SUBMISSIONS.md) — Copy-paste metadata for Official MCP Registry (`mcp-publisher publish`), Smithery, Glama, PulseMCP, Awesome MCP Servers, and the `v1.0.0` soak/tag checklist.

Root governance & operational documents:

- [../README.md](../README.md) — Repository overview and auto-generated live status facts (`python scripts/check_readme.py --write`).
- [../SAFETY.md](../SAFETY.md) — Risk classes A/B/C, rules `R1–R24`, review checklist, and sandbox rules.
- [../CREDITS.md](../CREDITS.md) — Licence hosting rules, verbatim attribution, `CHANGES.md` markings, and verified-creator labels.
- [../TAXONOMY.md](../TAXONOMY.md) — 19 fields and 135 roles (generated from `taxonomy/taxonomy.json` via `python scripts/build_taxonomy.py`).
- [../DECISIONS.md](../DECISIONS.md) — Append-only chronological decision log (`build_flow.py` generates [../FLOW.md](../FLOW.md) from it).
- [../CONTRIBUTING.md](../CONTRIBUTING.md) — How to suggest, add, or review skills, DCO sign-off (`git commit -s`), and PR checks.
- [../site/README.md](../site/README.md) — Static site architecture, kits, multilingual `/for/<segment>/<lang>/` starter pages, strict CSP, and Vercel deployment.
