# Darts — Zero-Budget Launch & GEO Content Kit

Ready-to-paste posts and technical articles for high-authority free backlinks (SEO) and AI search engine citations (GEO). Every link points to canonical `https://darts.surf` pages.

---

## 1. Hacker News (`Show HN`)

- **URL:** `https://darts.surf`
- **Title:** `Show HN: Darts – 3,014 safety-reviewed, RSA-signed AI agent skills + one remote MCP`
- **First comment (post immediately after submitting):**

> Hi HN — I built Darts (`https://darts.surf`), a free, non-commercial registry of 3,014 AI assistant skills (`SKILL.md` + optional scripts) across 19 fields and 135 roles, served as static HTML/zips, a zero-dependency Python CLI, a read-only REST API v1, and one stateless remote MCP v3.1 server (`https://darts.surf/api/mcp`, no API key required).
>
> **Why I built it:** Most "awesome skill" lists are unreviewed markdown dumps — pasting a random `SKILL.md` into an agent is basically `curl | bash` in prose. And almost every collection only covers software engineering, leaving out everyday life, trades, healthcare, legal, finance, teaching, and nonprofits.
>
> **How the safety pipeline works (`SAFETY.md v1.2`):**
> - Every skill is pinned to an exact 40-char upstream Git commit (never branch tips) and every file is read against 24 automatic rejection rules (`R1–R24`: prompt injection, hidden Unicode, unpinned installs, undeclared network/credential access, regulated advice without referral wording).
> - Risk Classes: **A** (plain instructions, 2,569 skills), **B** (local code with pinned deps, no runtime network, 217 skills), **C** (explicitly declared HTTPS domains / credentials, 228 skills).
> - Class B and C skills are run in a Docker/strace sandbox with canary files (`494` public sandbox reports) and require an independent second review plus human sign-off.
> - Every approved skill's content hash is RSA-2048 signed (`https://darts.surf/keys/darts-public-key.json`), verifiable offline with `cli/darts.py verify <id>`.
> - Every rejection is public (`https://darts.surf/proof/`).
>
> **Token-efficiency in MCP v3.1:** Connecting 50 local plugins bloats every prompt. Darts exposes 3 compact tools (`list_fields`, `find_dart`, `get_dart`) adding ~400 schema tokens total, supports single-round-trip `find_dart(include_top=true)`, paginates `resources/list` (50/page instead of dumping 3,000+ URIs), and supports progressive `get_dart(id, detail="outline")` + `section="<heading>"`.
>
> **Privacy & stack:** Pure stdlib Python static generator on Vercel, zero cookies, zero third-party scripts/fonts, strict `'self'` CSP, opt-in click-to-run AI search rerank (disabled under DNT/GPC), and cookieless aggregate counters visible live at `https://darts.surf/stats/`.
>
> Repo: `https://github.com/alphaahad/darts` · Client setup for 11 clients (Claude Code, Cursor, Antigravity, OpenCode, Gemini CLI, Codex, etc.): `https://darts.surf/clients/`. Would love critical feedback on the safety rubric or missing fields!

---

## 2. Reddit Posts (Pick 1–2 per week, honest builder tone)

### `r/ClaudeAI` & `r/mcp`
- **Title:** `I built a free, safety-reviewed MCP server with 3,014 AI skills across 19 fields (no API key, RSA-signed, ~400 schema tokens)`
- **Body:**

> Sharing a free open-source project I've been building: **Darts** (`https://darts.surf`).
>
> Instead of installing dozens of unvetted `SKILL.md` files that bloat your context window on every turn, you can point Claude Code / Cursor / Antigravity / OpenCode to one read-only remote MCP URL:
>
> ```json
> {
>   "mcpServers": {
>     "darts": {
>       "url": "https://darts.surf/api/mcp"
>     }
>   }
> }
> ```
>
> **What's inside:**
> - **3,014 approved skills** across 19 fields (not just coding — Everyday Life, Finance, Healthcare, Legal, Teaching, Trades, Product, Design, Nonprofits).
> - **Safety-reviewed (`SAFETY.md v1.2`):** Pinned commits, Risk Classes A (instructions), B (local code, sandboxed), C (explicit HTTPS network, sandboxed), and RSA-2048 signatures.
> - **Token-efficient MCP v3.1:** `find_dart(..., include_top=true)` loads the #1 match in a single turn, and `get_dart(id, detail="outline")` lets the agent read headings first and fetch only the needed section.
> - **12 curated zip kits** (`https://darts.surf/kits/`) if you prefer plain offline folders over MCP.
>
> Everything (including all 494 sandbox reports and 29 rejection logs) is public on GitHub: `https://github.com/alphaahad/darts`. Setup guides for 11 clients: `https://darts.surf/clients/`. Happy to answer questions or take skill requests!

### `r/cursor`
- **Title:** `One free MCP URL for 3,014 safety-reviewed skills (Cursor setup in 5 lines, zero API key)`
- **Body:** Use the same snippet above, linking directly to `https://darts.surf/clients/cursor/`.

---

## 3. Dev.to / Hashnode Technical Article #1 (GEO + Backlinks)

- **Title:** `How We Cut Remote MCP Token Usage by 49% Without Losing a Single Skill`
- **Tags:** `#mcp`, `#ai`, `#llm`, `#opensource`
- **Body:**

> When you connect an AI agent to a large skill library via MCP, the hidden killer isn't latency — it's **context bloat**.
>
> While building [Darts](https://darts.surf/) (a free, safety-reviewed registry of 3,014 AI agent skills at `https://darts.surf/api/mcp`), we measured our own MCP server on real tasks and found three quiet token leaks that almost every MCP server suffers from:
>
> ### 1. Unpaginated `resources/list` dumps
> Returning 3,000+ `darts://skills/{id}/SKILL.md` URIs in a single `resources/list` response adds tens of thousands of tokens before the user even asks a question.
> **Fix:** Expose a single `resources/templates/list` URI template (`darts://skills/{id}/{path}`, ~60 tokens) and cursor-paginate `resources/list` at 50 items per page. That alone cut resource discovery overhead by **98%**.
>
> ### 2. The extra LLM round-trip between search and load
> Standard MCP workflows force 3 turns: `find_dart` → model reads JSON → `get_dart(id)` → model executes task. Every extra turn re-sends the entire conversation history.
> **Fix:** Add `include_top: true` to `find_dart`. In one tool call, the server returns the top 3 compact matches (160-char snippets) **plus** the #1 match's pinned `SKILL.md` and safety notice. That cuts 3 turns down to 2.
>
> ### 3. Loading 10 KB skills when you only need one section
> Large reference skills waste thousands of tokens when the user only needs one checklist or command.
> **Fix:** Add `detail="outline"` and `section="<heading>"` to `get_dart`, strip redundant YAML frontmatter, and cap the file manifest to 12 entries. On our `pdf` toolkit skill, `detail="outline"` is **83.7% smaller** than the full file.
>
> ### Try it free (no API key, zero cookies)
> - Remote MCP URL: `https://darts.surf/api/mcp`
> - Client setup guides (11 clients): https://darts.surf/clients/
> - Full source & efficiency tests (`tests/test_mcp_efficiency.py`): https://github.com/alphaahad/darts

---

## 4. Dev.to / Hashnode Technical Article #2 (GEO + Trust Authority)

- **Title:** `Why AI Agent Skills Need Risk Classes (A/B/C) and RSA-2048 Signatures`
- **Tags:** `#security`, `#ai`, `#mcp`, `#opensource`
- **Body:**

> Most people treat an AI agent skill (`SKILL.md`) like harmless documentation. It isn't — **a skill is code your AI assistant obeys**, often with shell access, filesystem write access, and your environment variables.
>
> When we built [Darts](https://darts.surf/) (3,014 open-source skills across 19 fields), we designed a public, zero-trust safety standard ([SAFETY.md v1.2](https://darts.surf/safety/)) so users and teams know *exactly* what a skill can touch before installing it:
>
> ### 1. Three plain-English Risk Classes
> - **Class A (Instructions only):** Plain markdown. No scripts, no package installs, no network calls.
> - **Class B (Local code):** Runs local scripts with pinned dependencies and **no runtime network access**. Tested in a Docker/strace sandbox with canary files (`~/.ssh`, `~/.aws`, `.env`).
> - **Class C (Online):** Contacts only explicitly declared HTTPS domains or uses user-supplied env credentials. Sandboxed + independent second review.
>
> ### 2. 24 Automatic Rejection Rules (`R1–R24`)
> Every file in every skill is read as untrusted data and checked for prompt injection (`R1–R3`), fetch-and-obey (`R4`), reviewer-steering text (`R5`), hidden Unicode (`R6`), unpinned installs (`R11`), undeclared network/credential access (`R12–R13`), regulated medical/legal/financial advice without qualified-professional referral wording (`R23`), and unasked promotional footers (`R24`). Every rejected skill is published publicly on our [Proof Sheet](https://darts.surf/proof/).
>
> ### 3. Pinned Commits + Offline RSA-2048 Verification
> We never track floating Git branches. Every skill is pinned to a 40-character commit SHA, hashed (`content_sha256`), and signed with a 2048-bit RSA key (`https://darts.surf/keys/darts-public-key.json`). Anyone can verify a downloaded skill offline with zero dependencies using our single-file Python CLI (`cli/darts.py verify <id>`).
>
> Explore all 3,014 verified skills at https://darts.surf/ or inspect the full review records at https://github.com/alphaahad/darts.
