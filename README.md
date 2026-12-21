# Darts

**A free, open collection of AI agent skills, where every skill is safety-reviewed and fully credited.**

Thousands of skills and plugins for AI agents (Claude, Gemini and others) are shared across GitHub, Reddit and the wider web. Most are useful. Some are broken. A few are dangerous: a skill is a set of instructions your agent will follow, often with code it will run on your machine.

Darts collects the good ones, checks them properly, and credits the people who made them.

> **Status: 1,018 skills approved.** The standards, scanner, GitHub Actions sandbox harness, and static site generator are in place; 1,018 verified skills span 19 markets and 135 roles, while 3 Office skills remain held out of git pending disclosure.

---

## What makes it different

- **Every file is read.** Not just the README, and not just an automated scan. A named person signs off on every skill.
- **Tested before listing.** Skills with code run in an isolated sandbox with bait credentials and blocked network access. Any undeclared behaviour means rejection.
- **Pinned and hashed.** You get exactly the version we reviewed. Upstream changes reach you only after they are reviewed too.
- **Credit always.** Every skill shows its author, a link to the original and its licence. Authors can correct, limit or remove their listing at any time.
- **Free, forever.** No paid tiers, no sponsored placement, no ads.
- **AI and MCP.** A remote MCP server at https://darts.surf/api/mcp lets an agent find a skill, fetch one, or list fields directly.

## How it works

| Document | What it covers |
|---|---|
| [SAFETY.md](SAFETY.md) | What a skill must pass to be listed: risk classes, automatic-rejection rules, review checklist, sandbox testing, pinning, incident response. |
| [CREDITS.md](CREDITS.md) | Which licences let us host a skill, how credit is shown, changes and converted versions, authors' rights. |
| [TAXONOMY.md](TAXONOMY.md) | How skills are organised: 19 markets (from Everyday Life to Healthcare to Software Engineering), 135 roles, and who each skill is for. |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to suggest a skill, review one, or improve the standards. |
| [SECURITY.md](SECURITY.md) | How to report a problem with a listed skill. |
| [DECISIONS.md](DECISIONS.md) | The dated log of decisions and updates, so the reasoning stays on record. |

## Repository layout

```
skills/<skill-id>/          one folder per approved skill
  SKILL.md, scripts…        the skill's files, exactly as reviewed
  LICENSE                   the original licence, verbatim
  NOTICE                    only if the original has one
  CHANGES.md                only if we changed anything
  source.json               credit, capabilities and review record
reviews/<skill-id>/         scan reports, sandbox reports, checklists
reviews/rejected/           records of rejected skills, with reasons
permissions/                public records of authors' permission
candidates/                 skills found but not yet reviewed
taxonomy/taxonomy.json      markets, roles and audiences (source of TAXONOMY.md)
templates/                  blank source.json, checklist and letters
schema/source.schema.json   the rules every source.json must follow
scripts/scan_skill.py       first-pass automated safety scan
scripts/sandbox_run.py      Docker/strace sandbox harness for Class B/C
scripts/build_taxonomy.py   regenerates TAXONOMY.md
scripts/build_site.py       builds the static site and skill zip bundles
```

## Use it from code

- **CLI:** [cli/README.md](cli/README.md) — one-file `darts search`, `darts install`, `darts verify` (stdlib Python, no npm/pip package).
- **Public API v1:** https://darts.surf/developers/ — read-only JSON endpoints for list/search, get-by-id, markets and bulk export, with mandatory credit fields and per-IP rate limits.
- **Remote MCP server:** `https://darts.surf/api/mcp` — `find_dart` with structured filters (market, role, risk class, licence, network), `get_dart`, `list_fields`, plus resources. Client snippets: https://darts.surf/clients/
- **Signing:** [keys/README.md](keys/README.md) — approved skill hashes are signed with the Darts RSA key; public key at https://darts.surf/keys/darts-public-key.json.
- **Policy packs and kits:** https://darts.surf/policy/ and https://darts.surf/kits/ — machine-readable filtered lists and curated bundles.
- **Proof and stats:** https://darts.surf/proof/ and https://darts.surf/stats/ — live review, rejection and sandbox numbers.

## Get involved

- **Suggest a skill:** open an issue using the *Suggest a skill* form.
- **You wrote a listed skill?** Use the *Author request* form to correct your credit, switch to link-only, or remove it.
- **Found a safety problem?** See [SECURITY.md](SECURITY.md). Please don't open a public issue for it.
- **Be kind:** everyone here follows the [Code of Conduct](CODE_OF_CONDUCT.md).

## Licences

| What | Licence |
|---|---|
| Tooling and website code | [MIT](LICENSE) |
| Documentation, including SAFETY.md and CREDITS.md | [CC BY 4.0](LICENSE-DOCS.md) |
| Each skill in `skills/` | **Its own licence**, in its folder. Ours never replaces an author's. |

## Roadmap

- [x] First 50 candidates found and first-pass reviewed ([batch 001](candidates/batch-001/README.md))
- [x] Second batch (53 candidates for thin markets) found and reviewed ([batch 002](candidates/batch-002/README.md))
- [x] Batch 3 (100 candidates across thin markets & 11 collections) found and first-pass reviewed ([batch 003](candidates/batch-003/README.md))
- [x] First 186 skills signed off by a human and listed
- [x] Market and role taxonomy (19 markets, 135 roles)
- [x] First-pass automated scanner (hidden text, injection phrases, risky shell patterns, credential paths, URLs, plus `--osv` / `scripts/check_osv.py` for dependency CVEs)
- [x] Full scanner: add Gitleaks and Semgrep/Bandit (SAFETY.md section 9)
- [x] Sandbox test harness ([sandbox/README.md](sandbox/README.md), SAFETY.md section 10 — script tracing live; agent-behaviour prompt tests pending)
- [x] Static website with search, skill facts labels, and zip downloads ([site/README.md](site/README.md))
- [x] Claude Code plugin marketplace file ([`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json) via `scripts/build_marketplace.py`)
- [x] Code of conduct
- [x] Independent AI second reviews while the project has one human maintainer (SAFETY.md section 7)
