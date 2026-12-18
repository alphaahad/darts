# Review checklist: `pyzotero`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/K-Dense-AI/scientific-agent-skills @ `157fc7be3a4b6784821be0b58fa19d69b26990e0` (path `skills/pyzotero`)
- **Content SHA-256:** `7d57809294359ff122c0cc641a3fb42425e432b24a330f13d7c2f9d18bf0cd30` (from the automated scan)
- **Licence:** MIT (`LICENSE.md`, copied verbatim)
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Sandbox:** pending (sign-off prep). **Second review:** pending.

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE.md` | 1068 bytes | yes |
| `SKILL.md` | 8023 bytes | yes |
| `references/authentication.md` | 5247 bytes | yes |
| `references/cli.md` | 3833 bytes | yes |
| `references/collections.md` | 3938 bytes | yes |
| `references/error-handling.md` | 3995 bytes | yes |
| `references/exports.md` | 4004 bytes | yes |
| `references/files-attachments.md` | 4453 bytes | yes |
| `references/full-text.md` | 2472 bytes | yes |
| `references/mcp.md` | 6294 bytes | yes |
| `references/pagination.md` | 2481 bytes | yes |
| `references/read-api.md` | 4399 bytes | yes |
| `references/saved-searches.md` | 3713 bytes | yes |
| `references/search-params.md` | 3772 bytes | yes |
| `references/tags.md` | 2674 bytes | yes |
| `references/write-api.md` | 5699 bytes | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings:
- Soft hit `R13` (credential-path) at `SKILL.md:40`: .env file: Store credentials in environment variables or a `.env` file:
- Soft hit `R13` (credential-path) at `references/authentication.md:3`: .env file: > **Security:** Never hardcode API keys in source code or commit them to version control. Use environment variables or a `.env` file scoped to `ZOTER
- Soft hit `R13` (credential-path) at `references/authentication.md:17`: .env file: Store in `.env` or export in shell:
- Soft hit `R13` (credential-path) at `references/authentication.md:25`: .env file: For `.env` loading, install `python-dotenv` (`uv add python-dotenv`). It does not come with Pyzotero. Load in Python:
- Domains found: `api.semanticscholar.org` (references/mcp.md:105, references/mcp.md:124, references/mcp.md:124); `api.zotero.org` (references/read-api.md:144, references/saved-searches.md:55); `arxiv.org` (SKILL.md:153, SKILL.md:155); `doi.org` (SKILL.md:151); `export.arxiv.org` (SKILL.md:156); `github.com` (references/cli.md:121, references/error-handling.md:79, references/exports.md:78...); `modelcontextprotocol.io` (references/mcp.md:3); `pypi.org` (SKILL.md:31); `pyzotero.readthedocs.io` (SKILL.md:31, SKILL.md:86, references/authentication.md:131...); `www.zotero.org` (SKILL.md:29, SKILL.md:31, SKILL.md:35...)

## Safety and credit checklist (§8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; licence file copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | Pass | No bundled code; the examples are illustrative SDK calls that stay inside the declared Zotero/Semantic Scholar scope. |
| D. Dependencies | Pass | `pyzotero==1.15.2` pinned; no unpinned installs left after the fix. |
| E. Network | Pass | `api.zotero.org` (Zotero Web API), `api.semanticscholar.org` (MCP Semantic Scholar tools) declared and justified; other scanned domains are documentation/registry links only; local API is 127.0.0.1. |
| F. Credentials and personal data | Pass | User-supplied API keys read from named environment variables; documentation warns never to commit or log them. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | Pending | Sandbox: pending (sign-off prep). Second review: pending. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: ["python"]` - filesystem read `working-folder`, write `working-folder` - network `["api.zotero.org", "api.semanticscholar.org"]` - credentials `["ZOTERO_API_KEY", "PYZOTERO_LOCAL_API_KEY"]` - installs `["pyzotero==1.15.2"]` - persistent changes `false` - destructive actions `["permanent deletion of Zotero items, collections or attachments"]`

## Category (final)

`education/researchers` (also: `science-eng/lab`, `education/librarians`) - chosen from the skill's actual content.

## Findings disposition and modifications

Modified - see `skills/pyzotero/CHANGES.md`: Changed the citation request to an offer and removed the runtime fetch instruction; Removed an unpinned `python-dotenv` install instruction; Added user-confirmation wording for permanent deletions; Added user-confirmation wording for collection deletion. A top notice was added to each changed file; the licence is unchanged.

## Notes

Zotero client reference. Class C because its code examples contact the Zotero and Semantic Scholar APIs and it installs pinned pyzotero. Fixed R24 citation insertion (now an offer), an unpinned python-dotenv instruction and missing deletion-confirmation wording.
