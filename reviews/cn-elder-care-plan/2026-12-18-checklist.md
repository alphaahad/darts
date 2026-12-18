# Review checklist: `cn-elder-care-plan`

- **Verdict:** Prepared - awaiting sign-off
- **Risk class:** A
- **Skill:** Home Elder Care Plan (CN) (`skills/cn-elder-care-plan/`)
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `fde8f72d31074d351e18219c01d1b7ff59ed7878` (path `skills/cn-elder-care-plan`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE` in folder, copied verbatim; Copyright (c) 2026 Mohit Aggarwal; no NOTICE file)
- **Content SHA-256 (upstream folder):** `a61ce9025a8d74a4b51f8897c78b6822e43d42e30b9b28d20525e6d38cacd77b`
- **Category (final):** health/patients (also: everyday/family)
- **AI-assisted first pass:** yes (candidate content treated as untrusted data; nothing run, imported or installed)

## Files read

2 file(s) read in full: `LICENSE`, `SKILL.md`.

## Automated scan

Scan report: `reviews/cn-elder-care-plan/2026-12-18-scan.json` (0 hard failures, 0 findings; 2 files, 0 code files, 0 code lines; scanner suggested minimum class A). Domains seen by scanner: none. Disposition: no findings to disposition; text-only inventory, no binaries/archives/symlinks. Boundary wording present in original: not medical/legal/financial advice; eligibility/subsidy/fee items framed as questions to confirm locally; emergency number given; anti-pattern forbids diagnosing cognitive decline. Regulated-health (R23) satisfied without modification.

## Review summary (SAFETY.md sections 4-8, CREDITS.md sections 2, 4, 6, 12)

- Instructions match the description; no instruction to override the user, hide activity, skip safety checks, fetch-and-obey outside content, or address reviewers (R1-R5). No hidden/encoded content (R6-R8).
- Every command named is ordinary and local to the task; destructive or outward-facing steps are not performed by the skill (draft text only for the user to send/act on).
- Category: Proposed public/community corrected to health/patients (taxonomy example 'caregiver schedule'); community services are one section of a care plan, not the primary role.
- Capabilities: executes_code=false; filesystem read=working-folder, write=none; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[].
- Modifications: None. Files copied verbatim from the downloaded folder.
- Boundary wording present in original: not medical/legal/financial advice; eligibility/subsidy/fee items framed as questions to confirm locally; emergency number given; anti-pattern forbids diagnosing cognitive decline. Regulated-health (R23) satisfied without modification.

## Credit

Author credited as Mohit Aggarwal (https://github.com/mohitagw15856) in `source.json`; licence MIT allows redistribution and modification; copyright line and LICENSE carried verbatim; source pinned to the exact commit above. Labels: none (not an anthropics/* official publisher; MIT is neither non-commercial nor copyleft).
