---
name: debug-zoom-integration
description: Debug broken Zoom implementations quickly. Use when auth, webhooks, SDK joins, MCP transport, or real-time media workflows are failing and you need to isolate the layer before proposing a fix.
user-invocable: false
---

*Modified by Darts, 2026-12-18: replaced dangling links outside this skill folder with plain text. Original: https://github.com/anthropics/knowledge-work-plugins/tree/8c4d3998a134409430a7596fff7167de6260ed16/partner-built/zoom-plugin/skills/debug-zoom-integration*

# Debug Zoom Integration

Use this skill when the user already built something and it is failing.

## Triage Order

1. Auth and app configuration
2. Request construction or event verification
3. SDK initialization or platform mismatch
4. Media/session behavior
5. MCP transport and capability assumptions

## Evidence To Request

- Exact error text
- Platform and SDK/runtime
- Relevant request or payload sample
- What worked versus what failed
- Whether the issue is reproducible or intermittent

## Reference Routing

- oauth
- rest-api
- webhooks
- meeting-sdk
- video-sdk
- rtms
- zoom-mcp

## Output

- Most likely failing layer
- Ranked hypotheses
- Short fix plan
- Verification steps
