# Review checklist: `last-30-days-research`

- **Verdict:** Prepared - awaiting sign-off
- **Risk class:** C
- **Skill:** Last 30 Days Research (`skills/last-30-days-research/`)
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `fde8f72d31074d351e18219c01d1b7ff59ed7878` (path `skills/last-30-days-research`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE` in folder, copied verbatim; Copyright (c) 2026 Mohit Aggarwal; no NOTICE file)
- **Content SHA-256 (upstream folder):** `2c0c001fea7ee783976f1ca94354131849e598c4a8cba8001bb71f2509506d51`
- **Category (final):** product/research (also: education/researchers)
- **AI-assisted first pass:** yes (candidate content treated as untrusted data; nothing run, imported or installed)

Sandbox: pending (sign-off prep). Second review: pending.

## Files read

2 file(s) read in full: `LICENSE`, `SKILL.md`.

## Automated scan

Scan report: `reviews/last-30-days-research/2026-12-18-scan.json` (0 hard failures, 0 findings; 2 files, 0 code files, 0 code lines; scanner suggested minimum class A). Domains seen by scanner: mohitagw15856.github.io. Disposition: no findings to disposition; text-only inventory, no binaries/archives/symlinks. Class C: the skill's purpose is agent web searches of named services (reddit.com, x.com, twitter.com) plus broader web search through the agent's search tool; no bundled code, no credentials, no posting or messaging. Broader-web queries are agent-mediated and not enumerable domains. Sandbox with network monitoring pending before approval.

## Review summary (SAFETY.md sections 4-8, CREDITS.md sections 2, 4, 6, 12)

- Instructions match the description; no instruction to override the user, hide activity, skip safety checks, fetch-and-obey outside content, or address reviewers (R1-R5). No hidden/encoded content (R6-R8).
- Every command named is ordinary and local to the task; destructive or outward-facing steps are not performed by the skill (draft text only for the user to send/act on).
- Category: Proposed public/community corrected: content is desk research/signal synthesis.
- Capabilities: executes_code=false; filesystem read=working-folder, write=none; network=reddit.com, x.com, twitter.com; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[].
- Modifications: SKILL.md changed (see CHANGES.md and the notice at the top of the file): removed the author's promotional link (R24).
- Class C: the skill's purpose is agent web searches of named services (reddit.com, x.com, twitter.com) plus broader web search through the agent's search tool; no bundled code, no credentials, no posting or messaging. Broader-web queries are agent-mediated and not enumerable domains. Sandbox with network monitoring pending before approval.

## Credit

Author credited as Mohit Aggarwal (https://github.com/mohitagw15856) in `source.json`; licence MIT allows redistribution and modification; copyright line and LICENSE carried verbatim; source pinned to the exact commit above. Labels: none (not an anthropics/* official publisher; MIT is neither non-commercial nor copyleft).
