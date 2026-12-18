# Review checklist: `figma-design-brief`

- **Verdict:** Prepared - awaiting sign-off
- **Skill:** Figma Design Brief (`figma-design-brief`)
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/figma-design-brief`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE` copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal; NOTICE: none present
- **Risk class:** A
- **Files read in full:** 2 (LICENSE, SKILL.md) - every file read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/figma-design-brief/2026-12-18-scan.json` - no findings (0 hard failures). Suggested minimum class A; the only domain recorded (mohitagw15856.github.io) is the author's browser link at the end of SKILL.md - a human-facing pointer, not runtime network use by the skill.
- **Category (final):** product/pm (proposed: product/pm); audience ['professional']; level intermediate; task ['write', 'plan']
- **Capabilities summary:** executes_code=false; filesystem read="working-folder", write="none"; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[].
- **Reviewer note:** Instructions only, but modified: the contrast helper told the agent to run `npx --yes notugly` (runtime package download, R11) and included a URL-fetching `onepager` command. Changed to `npx --no` (already-installed copy only), removed the URL command and required an exact reviewed install.
- **Modifications:** `SKILL.md` modified (see `CHANGES.md`): `npx --no` runs only an installed copy, the URL-fetching `onepager` command was removed, and an exact reviewed install is required.

Prepared as `awaiting-sign-off` (AI-assisted first pass). Approval requires the named human maintainer's sign-off.
