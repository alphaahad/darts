# Changes made by Darts

Original: see `source.json` for exact upstream URL and commit (MIT).

| Date | File | What changed | Why | Offered upstream? |
|---|---|---|---|---|
| 2026-12-27 | `scripts/openapi_to_mcp.py`, `source.json` | JSON-escaped OpenAPI `description`, `name`, and `server_name` when generating Python and TypeScript MCP server scaffolds. | Prevent code injection from untrusted OpenAPI strings (CWE-94). | No |
