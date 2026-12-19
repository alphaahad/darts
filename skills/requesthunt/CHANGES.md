# Changes from the original

**Skill:** `requesthunt`
**Original:** https://github.com/resciencelab/opc-skills/tree/c40d8b448e8c4737755413c2f80e6f19673f0ab3/skills/requesthunt @ `c40d8b448e8c4737755413c2f80e6f19673f0ab3`
**Original licence:** Apache-2.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-19 | `SKILL.md` | Replaced `curl -fsSL https://requesthunt.com/cli | sh` with a note that the user installs a checksum-verified release, and removed the `requesthunt config set-key` option. | Never pipe a remote installer into a shell (R11), and keep the API key in a named environment variable instead of writing it to disk (R13). | not yet |
