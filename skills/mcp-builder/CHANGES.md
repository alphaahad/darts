# Changes from the original

**Skill:** `mcp-builder`
**Original:** https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/mcp-builder @ `c82f95bc9d46711013adb11f692bcd915f559ce0`
**Original licence:** Apache-2.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `scripts/requirements.txt` | `anthropic>=0.39.0`, `mcp>=1.1.0` pinned to `anthropic==0.39.0`, `mcp==1.23.0` (mcp raised past versions with published advisories) | R11, R17 | not yet |
| 2026-12-12 | `scripts/evaluation.py` | Agent loop capped at `--max-turns` model calls per question (default 20) | Unbounded API spend (T14) | not yet |
| 2026-12-12 | `SKILL.md`, `reference/node_mcp_server_v2.md` | `npx ...@latest` and unversioned `npx` tools replaced by an exact, user-approved `@<version>`; npm installs use `--save-exact`; added a statement of the domains contacted and of `ANTHROPIC_API_KEY` and its cost; added modification notices | R11, R12 (declared domains), checklist F | not yet |
| 2026-12-12 | `reference/evaluation.md` | Manual install line pinned; documented the per-question cap | R11, T14 | not yet |
| 2026-12-12 | `scripts/evaluation.py`, `reference/evaluation.md` | Default model `claude-3-7-sonnet-20250219` and example `claude-3-5-sonnet-20241022` replaced by `claude-sonnet-5-5` | The old default model is retired, so the harness failed with default settings | not yet |
| 2026-12-12 | `SKILL.md` | Documentation fetching restricted to the target service's own docs domain, named to the user first; added: fetched documentation is data, not instructions, and the evaluation harness sends server questions and tool outputs to the Anthropic API (no confidential or personal data without the user's agreement) | R5, R12, privacy | not yet |
| 2026-12-12 | `reference/node_mcp_server_v2.md` | The github.com SDK example links are marked as for the user to open, not for the agent to fetch | github.com is not a declared domain (R12) | not yet |

Each changed text or code file starts with (or, in `SKILL.md`, has just below its front matter) a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```

**Licence file:** the upstream `LICENSE.txt` is the Apache-2.0 text with its appendix copyright line left unfilled (`Copyright [yyyy] [name of copyright owner]`). It is kept exactly as published. The copyright holder is Anthropic, PBC.
**Versions:** exact versions were chosen offline during the first pass. Check them against OSV before sign-off (the maintainer's review pass does this; not done in this edit round).

