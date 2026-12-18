# Review checklist: `ship-or-slip`

- **Verdict:** Prepared - awaiting sign-off
- **Risk class:** A
- **Skill:** Ship or Slip (`skills/ship-or-slip/`)
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `fde8f72d31074d351e18219c01d1b7ff59ed7878` (path `skills/ship-or-slip`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE` in folder, copied verbatim; Copyright (c) 2026 Mohit Aggarwal; no NOTICE file)
- **Content SHA-256 (upstream folder):** `d41a5b17675273c2ff5ae6751861aea9706ebd9a0eb523fc1fcb4a134b6bf382`
- **Category (final):** product/program (also: engineering/devops)
- **AI-assisted first pass:** yes (candidate content treated as untrusted data; nothing run, imported or installed)

## Files read

2 file(s) read in full: `LICENSE`, `SKILL.md`.

## Automated scan

Scan report: `reviews/ship-or-slip/2026-12-18-scan.json` (0 hard failures, 0 findings; 2 files, 0 code files, 0 code lines; scanner suggested minimum class A). Domains seen by scanner: mohitagw15856.github.io. Disposition: no findings to disposition; text-only inventory, no binaries/archives/symlinks. Removed instruction to run an external repo script (integrations/jev/decide.mjs) not bundled with the skill; replaced with labelled self-estimation. Renamed 'act automatically' verdict wording to a firm verdict for the release owner, who decides and may overrule on the record. No code bundled or run.

## Review summary (SAFETY.md sections 4-8, CREDITS.md sections 2, 4, 6, 12)

- Instructions match the description; no instruction to override the user, hide activity, skip safety checks, fetch-and-obey outside content, or address reviewers (R1-R5). No hidden/encoded content (R6-R8).
- Every command named is ordinary and local to the task; destructive or outward-facing steps are not performed by the skill (draft text only for the user to send/act on).
- Category: Proposed media/journalism corrected: content is a release go/no-go decision.
- Capabilities: executes_code=false; filesystem read=working-folder, write=none; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[].
- Modifications: SKILL.md changed (see CHANGES.md and the notice at the top of the file): removed the author's promotional link (R24); removed the instruction to run an external repo script (integrations/jev/decide.mjs) that is not bundled with this skill, replaced with labelled self-estimation; changed 'act automatically' verdict wording to a firm verdict for the release owner, who decides.
- Removed instruction to run an external repo script (integrations/jev/decide.mjs) not bundled with the skill; replaced with labelled self-estimation. Renamed 'act automatically' verdict wording to a firm verdict for the release owner, who decides and may overrule on the record. No code bundled or run.

## Credit

Author credited as Mohit Aggarwal (https://github.com/mohitagw15856) in `source.json`; licence MIT allows redistribution and modification; copyright line and LICENSE carried verbatim; source pinned to the exact commit above. Labels: none (not an anthropics/* official publisher; MIT is neither non-commercial nor copyleft).
