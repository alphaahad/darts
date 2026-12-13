# Changes from the original

**Skill:** `expo-upgrade`
**Original:** https://github.com/expo/skills/tree/6ec5639dbb9c75b2e5ee89ff7f0b2c1c0bae9f1f/plugins/expo/skills/expo-upgrade @ `6ec5639dbb9c75b2e5ee89ff7f0b2c1c0bae9f1f`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-14 | `SKILL.md`, `references/new-architecture.md`, `references/react-compiler.md`, `references/react-navigation-to-expo-router.md` | Replaced `npx --yes @expo/agent-cli@latest` and `npx expo-codemod` with `npx --no` (requires pre-installed pinned CLIs or explicit user confirmation) | SAFETY.md R11 | not yet |
| 2026-12-14 | `SKILL.md` | Required explicit user confirmation before running `rm -rf node_modules .expo` | SAFETY.md R16 | not yet |
| 2026-12-14 | `LICENSE` | Added: copied verbatim from repository root at pinned commit | CREDITS.md | not yet |
