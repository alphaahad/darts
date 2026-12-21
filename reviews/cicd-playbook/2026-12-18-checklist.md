# Review checklist: `cicd-playbook`

- **Skill:** CI/CD Playbook (`cicd-playbook`)
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `fde8f72d31074d351e18219c01d1b7ff59ed7878` (path: `skills/cicd-playbook`; proposed role in clusters.json: `science-eng/environment`)
- **Licence:** MIT (`LICENSE`, copied verbatim; repository-root licence — the skill folder itself had none)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read:** 2 file(s) read in full: LICENSE, SKILL.md
- **Automated scan:** 0 hard failures. Findings disposition: R11 SKILL.md:96 — package install (check pinning): - [e.g. Missing dependency — run `npm install` locally before pushing]; R13 SKILL.md:271 — .env file: **Never do:** Commit secrets to source control, even in `.env` files. The pipeline includes secret scanning (Stage 4) which will flag this.. Domains in the original were only the author's promotional site link, removed where present (R24); no network use is declared or required.
- **Category final:** primary `engineering/devops`; also ['engineering/backend']; audience ['professional']; level intermediate; task ['write', 'plan']; tools ["claude"]. Proposed science-eng/environment role corrected to engineering/devops. Template commands are placeholders for the target service, not executed by this skill.
- **Capabilities summary:** executes_code=false; filesystem read=working-folder, write=none; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[].
- **Modifications:** Removed the author's promotional browser link at the end of SKILL.md (R24: promotion the user did not ask for).
- **Credit:** Author Mohit Aggarwal (https://github.com/mohitagw15856), per `gh api users/mohitagw15856`. Copyright line from the licence file recorded in `source.json`.

Candidate content was treated as untrusted data: nothing was run, imported, installed, or followed during review. Class A skills contain no bundled code to run.

## Re-grade, 2026-12-21

Re-graded under the 2026-12-21 rule (network through the agent's own tools): kept **Class A**. The matches are documentation or code examples for the user's own application, or local commands; the agent does not change remote state or use user credentials as part of the skill.
