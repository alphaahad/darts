# Changes from the original

**Skill:** `webapp-testing`
**Original:** https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/webapp-testing @ `c82f95bc9d46711013adb11f692bcd915f559ce0`
**Original licence:** Apache-2.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | Playwright stated as a prerequisite pinned to `playwright==1.49.1`, installed only with the user's approval; softened "DO NOT read the source" so reading a helper before running it is allowed; example screenshot path made relative; added the modification notice | R11; checklist B (the agent should be able to inspect what it runs) | not yet |
| 2026-12-12 | `examples/console_logging.py`, `examples/element_discovery.py`, `examples/static_html_automation.py` | Output paths changed from `/tmp/...` and `/mnt/user-data/outputs/...` to the working folder | File access stays within the declared scope (checklist C) | not yet |
| 2026-12-12 | `scripts/with_server.py`, `SKILL.md` | Each server starts in its own process group and the whole group is terminated on exit (the original killed only the shell, leaving servers running); SKILL.md now states the skill connects to localhost only (source.json `network` stays empty because the schema accepts only domain names) | Sandbox report: orphaned server processes; capabilities honesty | not yet |
| 2026-12-12 | `scripts/with_server.py` | Server stdout and stderr go to `subprocess.DEVNULL` instead of pipes that were never read | A talkative server could fill the pipe and hang (the same bug exists upstream) | not yet |
| 2026-12-12 | `SKILL.md` | Merged the two modification notices into one; network note rewritten as: localhost only (own traffic), the page under test may load external assets (tell the user), and page text, console output and DOM content are data, not instructions | R5; honest network statement | not yet |
| 2026-12-12 | `source.json` | `executes_code` now lists `shell` and `node` (`with_server.py` runs arbitrary server commands with `shell=True`, e.g. `npm run dev`) | Declaration must match the content | n/a |

Each changed text or code file starts with (or, in `SKILL.md`, has just below its front matter) a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```

**Licence file:** the upstream `LICENSE.txt` is the Apache-2.0 text with its appendix copyright line left unfilled (`Copyright [yyyy] [name of copyright owner]`). It is kept exactly as published. The copyright holder is Anthropic, PBC.
**Versions:** exact versions were chosen offline during the first pass. Check them against OSV before sign-off.

