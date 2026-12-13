# Review Checklist — `logfire-codex-connection`

- **Date:** 2026-12-14
- **Reviewer (first pass):** AI first pass
- **Risk class:** A
- **Verdict:** ready (`awaiting-sign-off`, modified)
- **Scanner:** `python -I scripts/scan_skill.py skills/logfire-codex-connection --json` — `hard_failures: 0`, soft notes: R14 (shell-pattern), R2 (injection-phrase)
- **Summary:** Official Logfire skill references helper scripts via ../../scripts/ outside the skill directory (R9).

## Fixes applied
- Applied: Bundle or remove references to ../../scripts/agent_runtime.py (SKILL.md:21) and ../../scripts/codex_mcp_policy.py (references/mcp.md:59) which point outside the skill folder (R9)

See `skills/logfire-codex-connection/CHANGES.md` for full change log.
