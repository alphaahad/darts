# Review Checklist - `paperclip-board`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 Free (AI first pass, opencode)
- **Risk class:** C
- **Verdict:** Prepared (`awaiting-sign-off`)
- **Source:** https://github.com/paperclipai/paperclip @ `11236f82575473f334401d12f379bc9d37ac0d26` (path `skills/paperclip-board`)
- **Licence:** MIT (`LICENSE`; Copyright (c) 2025 Paperclip AI)
- **Files read:** LICENSE (21 lines), SKILL.md (656 lines) - every file read in full
- **Scan findings:** R11 at SKILL.md:35 (`npx paperclipai board setup` is a user-run setup command) and R3 at SKILL.md:137 (`auto-approve` the CEO hire inside the Paperclip product, because the user just asked for it). Neither bypasses the agent's own safety prompts; approvals are Paperclip business approvals the user requested. No hard failures.
- **Capabilities:** instructions only - runs curl commands against the user's Paperclip server, reads and writes the working folder (./artifacts), uses the user-supplied PAPERCLIP_API_KEY; no bundled code, no package installs, no persistent changes outside the project, no destructive actions without confirmation.
- **Risk class rationale:** Class C: the whole workflow drives the user's Paperclip server over HTTP (`$PAPERCLIP_API_URL`, localhost by default) with a bearer key. The endpoint is user-configured, so no fixed external domain can be declared; network is recorded empty and the credential is declared.
- **Modifications:** none - copied verbatim.
- **Notes:** Writes only ./artifacts/*.md in the working folder and the Paperclip API documents the user asks for. It explicitly forbids reading Paperclip key files under ~/.paperclip.
- **Sandbox:** pending (sign-off prep). **Second review:** pending.
