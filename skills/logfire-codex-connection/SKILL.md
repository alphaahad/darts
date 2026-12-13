---
name: logfire-codex-connection
description: Connect Codex itself to Logfire, check connection status, or stop session recording. Use for this plugin's MCP access and optional native Codex telemetry, not application instrumentation or AI Gateway routing.
---

> Modified by Skilling, 2026-12-14: noted that `../../scripts/agent_runtime.py` is an external plugin-root helper not bundled in this standalone skill folder (SAFETY.md R9). Original: https://github.com/pydantic/skills/blob/06d0f39341721a983bd6ac931e3629d2006ed70d/plugins/logfire/skills/logfire-codex-connection/SKILL.md

# Connect Codex to Logfire

Help the user connect, check status, or disconnect without making them run a
setup checklist. Honor the requested operation; a status request never grants
permission to install, authenticate, or repair anything.

For connection, ask only if missing: "Would you like to query Logfire, record
your Codex sessions, or both?" MCP access and recording are independent. Do not
require CLI login for working MCP, or MCP read access to record sessions.

- **Connect:** follow [connection setup](references/connect.md).
- **Status:** follow [status and removal](references/status.md#status).
- **Disconnect:** follow [status and removal](references/status.md#disconnect).

Note: In the upstream Pydantic Logfire plugin layout, `agent_runtime.py` lives at the plugin root outside this standalone skill folder and is not bundled here. If using the full plugin, resolve it from the plugin root with `--agent codex` (to select Codex's separate runtime and project credential directory), or use the native Codex CLI controls directly. Quote paths as single arguments. Do not assume `CLAUDE_PLUGIN_ROOT` exists in Codex.

Leave telemetry configuration and exporter installation to the native Logfire
CLI. Do not add custom transcript hooks, copy credentials, open secret-bearing
Codex/exporter configuration files, or start a nested coding session for setup.
Keep existing application instrumentation, model providers, and Gateway routing
unchanged. Plugin installation is not consent to session capture.

Finish with MCP access, capture mode/destination, and delivery evidence as
separate facts. Give one next action. "Configured" does not mean data arrived.
