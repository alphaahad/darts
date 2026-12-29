# Darts MCP v3.1 — Registry & Directory Submission Pack (`v1.0.0` Prep)

Everything below is verified live against `https://darts.surf/api/mcp` (`v3.1.0`), `server.json`, and `https://darts.surf/api/health`. Use these exact copy-paste snippets to list Darts across MCP directories.

---

## Canonical Metadata (Use Everywhere)

- **Name:** `Darts` (`io.github.alphaahad/darts`)
- **Tagline (≤ 80 chars):** Free, safety-reviewed library of 3,014 AI agent skills across 19 fields.
- **Short description:** Remote Streamable HTTP MCP v3.1 server exposing 3,014 safety-reviewed, RSA-2048 signed, commit-pinned AI skills across 19 fields and 135 roles. Zero API keys, zero login, zero cookies — every maker credited.
- **Remote MCP Endpoint:** `https://darts.surf/api/mcp` (`streamable-http`, stateless JSON-RPC 2.0, POST)
- **Website:** `https://darts.surf`
- **Client Setup Guides (11 clients):** `https://darts.surf/clients/`
- **Repository:** `https://github.com/alphaahad/darts`
- **Server Manifest:** `https://darts.surf/server.json` (also on GitHub: `https://raw.githubusercontent.com/alphaahad/darts/main/server.json`)
- **Health Check:** `https://darts.surf/api/health`
- **Licence:** MIT (code/site) · CC BY 4.0 (policies) · each skill keeps its author's licence
- **Tools:** `find_dart` (with `include_top: true` single-call load + structured filters), `get_dart` (`detail="outline"` / `section`), `list_fields`
- **Resources:** `resources/templates/list` (`darts://skills/{id}/{path}`), paginated `resources/list`, `resources/read`
- **Auth Required:** None (read-only, 60 req/min rate limit per IP)

---

## 1. Official MCP Registry (`registry.modelcontextprotocol.io`)

`server.json` at the repo root already conforms to `https://static.modelcontextprotocol.io/schemas/2025-09-29/server.schema.json` and matches `api/mcp.py` (`version: "3.1.0"`).

```bash
# Install the official publisher CLI (or download release binary from modelcontextprotocol/registry)
mcp-publisher login github
mcp-publisher publish
```

Verify after publishing:
```bash
curl -s "https://registry.modelcontextprotocol.io/v0/servers?search=alphaahad/darts"
```

---

## 2. Smithery (`smithery.ai`)

1. Open `https://smithery.ai/new` → choose **Remote HTTP Server**.
2. **Server URL:** `https://darts.surf/api/mcp`
3. **Repository:** `https://github.com/alphaahad/darts`
4. **Auth:** None (public read-only)
5. **Categories / Tags:** `skills`, `agent-skills`, `productivity`, `developer-tools`, `security`, `open-source`, `education`, `finance`, `legal`, `healthcare`

---

## 3. Glama (`glama.ai/mcp/servers`)

1. Open `https://glama.ai/mcp/servers/submit` (or submit `https://github.com/alphaahad/darts`).
2. Glama auto-reads `server.json` and `README.md`.
3. Confirm transport is listed as **Streamable HTTP (`https://darts.surf/api/mcp`)** with **No Authentication**.

---

## 4. PulseMCP (`pulsemcp.com/submit`)

- **Server Name:** Darts
- **URL:** `https://darts.surf`
- **Source Repo:** `https://github.com/alphaahad/darts`
- **Remote Endpoint:** `https://darts.surf/api/mcp`
- **Blurb:** Free, open-source, safety-reviewed directory of 3,014 AI assistant skills across 19 fields and 135 roles. Every skill is read line-by-line, pinned to an exact Git commit, RSA-2048 signed, and credited to its maker. Supports single-round-trip `find_dart(include_top=true)` and progressive `get_dart(detail="outline")` for low token usage.

---

## 5. Awesome MCP Servers PRs (`punkpeye/awesome-mcp-servers`, `wong2/awesome-mcp-servers`)

One-line Markdown entry (under **Aggregators / Knowledge & Memory / Developer Tools**):

```markdown
- [Darts](https://github.com/alphaahad/darts) (`https://darts.surf/api/mcp`) - Free, safety-reviewed, RSA-2048 signed library of 3,014 AI agent skills across 19 fields and 135 roles (remote Streamable HTTP, no API key required).
```

---

## 6. `v1.0.0` Release Tag Checklist (After 30-Day Soak)

Run these commands once live `/stats/`, `/api/mcp` v3.1, and `.github/workflows/monthly-monitor.yml` have completed a clean 30-day soak:

```bash
python scripts/recompute_hashes.py --check
python scripts/validate_skills.py
python scripts/check_review_records.py
python scripts/check_batch_records.py
python scripts/source_concentration.py --check
python scripts/check_readme.py --check
python scripts/build_taxonomy.py --check
python scripts/build_marketplace.py --check
python scripts/check_live_health.py --url https://darts.surf --json
python -m unittest discover -s tests -p "test_*.py"
node tests/search_parity.mjs

# Tag & publish GitHub Release
git tag -s v1.0.0 -m "Darts v1.0.0 — 3,000+ safety-reviewed skills, MCP v3.1, RSA-2048 signed"
git push origin v1.0.0
```
