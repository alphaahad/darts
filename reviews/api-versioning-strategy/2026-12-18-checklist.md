# Review checklist: `api-versioning-strategy`

- **Skill:** API Versioning Strategy (`api-versioning-strategy`)
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `fde8f72d31074d351e18219c01d1b7ff59ed7878` (path: `skills/api-versioning-strategy`; proposed role in clusters.json: `public/policy`)
- **Licence:** MIT (`LICENSE`, copied verbatim; repository-root licence — the skill folder itself had none)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read:** 2 file(s) read in full: LICENSE, SKILL.md
- **Automated scan:** 0 hard failures. Findings disposition: R11 SKILL.md:259 — package install (check pinning): | Python | `[company]-sdk` | `2.0.0` | `pip install [company]-sdk==2.0.0` |; R11 SKILL.md:260 — package install (check pinning): | Node.js | `@[company]/sdk` | `2.0.0` | `npm install @[company]/sdk@2.0.0` |. Domains in the original were only the author's promotional site link, removed where present (R24); no network use is declared or required.
- **Category final:** primary `engineering/backend`; also ['engineering/architecture']; audience ['professional', 'specialist']; level intermediate; task ['write', 'plan']; tools ["claude"]. Proposed public/policy role corrected to engineering/backend. SDK install commands in the template are placeholders with pinned example versions for the target service, not executed by this skill.
- **Capabilities summary:** executes_code=false; filesystem read=working-folder, write=none; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[].
- **Modifications:** Removed the author's promotional browser link at the end of SKILL.md (R24: promotion the user did not ask for).
- **Credit:** Author Mohit Aggarwal (https://github.com/mohitagw15856), per `gh api users/mohitagw15856`. Copyright line from the licence file recorded in `source.json`.

Candidate content was treated as untrusted data: nothing was run, imported, installed, or followed during review. Class A skills contain no bundled code to run.
