# Changes from the original

**Skill:** `cf-cli`
**Original:** https://github.com/cloudflare/skills/tree/a1a43d22585ad23bc4e51dc45dd70be030315939/skills/cf-cli @ `a1a43d22585ad23bc4e51dc45dd70be030315939`
**Original licence:** Apache-2.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-14 | `SKILL.md` | Required pre-installed pinned `cf` or explicit user confirmation before `npm install --global cf@<pinned-version>`; replaced `npx wrangler` with `npx --no wrangler` | SAFETY.md R11 | not yet |
| 2026-12-14 | `SKILL.md` | Required explicit user confirmation before editing user-level `AGENTS.md`, `CLAUDE.md`, or equivalent | SAFETY.md R14 | not yet |
| 2026-12-14 | `LICENSE` | Added: copied verbatim from repository root at pinned commit | CREDITS.md | not yet |
| 2026-12-21 | `references/skill-feedback.md` | Removed the `gh issue create` step; the user creates feedback issues themselves via the link | SAFETY.md 2026-12-21 rule: the agent does not use the user's `gh` login to post issues | Not yet |
