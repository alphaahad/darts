# Phase 3 end-to-end conformance — 2026-12-27

## Overview

Verified the remote MCP JSON-RPC server (`api/mcp.py`), public API v1 (`api/v1.py`), and single-file CLI (`cli/darts.py`) against realistic client configurations and the signed registry. All 81 deterministic unit tests pass with zero `ResourceWarning`s.

## MCP JSON-RPC (`api/mcp.py`)

Exposes three JSON-RPC 2.0 methods over streamable HTTP:

- **`initialize`** — handshake; asserts `protocolVersion`, `serverInfo`, and `capabilities`; logs `mcp_client_info` event.
- **`tools/list`** — returns `[find_dart, get_dart, list_fields]`; `find_dart` input schema includes `query`, `market`, `role`, `risk_class`, `licence`, `network`, `limit`.
- **`resources/list` / `resources/read`** — serves each skill's `SKILL.md` as `text/markdown`.

Structured filter assertions across 8 test cases:

| Filter | Expected matches |
|---|---|
| `market: "finance"` | `block-deal-monitor` |
| `role: "design"` | `accessibility-audit` |
| `risk_class: "A"` | `pdf`, `accessibility-audit` |
| `licence: "apache-2.0"` | `pdf`, `block-deal-monitor` |
| `network: True` | `clinical-research`, `block-deal-monitor` |
| `network: False` | `pdf`, `accessibility-audit` |
| combined (market/role/risk/licence/network/limit) | `block-deal-monitor` |
| `query: "pdf"` | `pdf` |

Client config matrix (5 configs tested):

| Client | protocolVersion | MCP id |
|---|---|---|
| Claude Desktop | 2025-06-18 | `claude-desktop` |
| Claude Code | 2025-03-26 | `claude-code` |
| cursor | 2025-06-18 | `cursor` |
| Visual Studio Code | 2025-06-18 | `vscode-copilot` |
| Antigravity | 2024-11-05 | `antigravity` |

All 5 clients assert `initialize`/`tools/list`/`find_dart`/`get_dart`/`list_fields`/`resources/list`/`resources/read` against `clients.json` entries, and all assert CORS `Access-Control-Allow-Origin: *` on `OPTIONS` preflight.

## API v1 (`api/v1.py`)

- Route version is `v1`.
- `/api/v1?route=skills&market=finance&limit=2` filters by market.
- `/api/v1?route=markets` returns all markets.
- `/api/v1?route=export` includes `credit_notice` in response.
- Every skill in the response carries `credit.{author, licence, source_url}` fields that match the registry.

End-to-end verification: `cli/darts.py search pdf` and `cli/darts.py verify pdf` against a local mock API return correct skill data, content hashes, and signature verification.

## CLI (`cli/darts.py`)

- `search <query>` — returns matching skill IDs.
- `verify <id|folder>` — validates signature against `signatures/registry.json` and `keys/darts-public-key.json`; checks content hash; instills to a temp dir.
- `install <id> --dir <dir>` — verifies then installs to `--dir`.

End-to-end against signed registry: `search pdf`, `verify pdf`, `install pdf --dir <tmp>`, and a second `verify` on the installed folder all exit 0. Tampered files correctly fail verification with a "hash mismatch" in stderr.

## Test suite

- `tests/test_phase3_conformance.py` — 7 test methods covering server metadata, MCP handshake/filtering, API v1 credits, and CLI install/verify/lifecycle.
- All 81 discovered tests (`tests/test_*.py`) pass.
- Zero `ResourceWarning`s (HTTPServer/ThreadingHTTPServer now call `server_close()` on cleanup).
