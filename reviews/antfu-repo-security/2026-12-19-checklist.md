# Review checklist: `antfu-repo-security`

- **Skill:** Repository & Organization Security (`antfu-repo-security`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/antfu/skills @ `33347c73b1227a4e15ee653fc4d617ac2e820b86` (path `skills/antfu-repo-security`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE.md` in the skill folder, copied verbatim); copyright: Copyright (c) 2025-PRESENT Anthony Fu <https://github.com/antfu>
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE.md (1102 B), SKILL.md (18660 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/antfu-repo-security/2026-12-19-scan.json` - 0 hard failures. 1 R11 hit (line 47, package-manager hardening advice - frozen installs in CI); it is a recommendation, not something the skill runs. Domains in text: blog.gitguardian.com, docs.github.com, docs.npmjs.com, github.com, labs.boostsecurity.io, www.githubhardening.com, www.skills.sh, www.wiz.io.
- **Category (final):** primary `engineering/security`, also `engineering/devops`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": ["api.github.com", "github.com"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none (`modified: false`, copied verbatim)
- **Safety notes:** Read-only-until-confirmed GitHub security audit and hardening guidance. Says never to decode or echo secrets, treats GitHub data as untrusted and requires confirmation before mutations. The HTML comment at the end holds only source links (no instructions).
- **Network and URLs:** api.github.com/github.com: the audit reads live repo/org state with `gh api`. The docs.npmjs.com, blog.gitguardian.com, wiz.io, boostsecurity, githubhardening.com and skills.sh URLs sit in a trailing HTML comment as source references and are not requested.
- **Sandbox:** pending (sign-off prep). Second review: pending.
- **Human sign-off:** pending (named maintainer required).
