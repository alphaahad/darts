# Changes

- **2026-12-19** — `SKILL.md`: pinned the CLI install from `npm install -g @readwise/cli` to `npm install -g @readwise/cli@0.5.11` (the current release on the npm registry at review time), and marked deleting a highlight as destructive with a confirmation requirement. Why: SAFETY.md R11 rejects instructions to install anything that is not pinned to an exact version, and R16 requires destructive actions to be confirmed.

- 2026-12-27 (`SKILL.md`, `source.json`): Stopped asking for Readwise token in chat / inline CLI argv; updated `executes_code` — SAFETY.md R13, §5
