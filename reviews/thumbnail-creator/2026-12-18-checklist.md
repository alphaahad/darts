# Review checklist: `thumbnail-creator`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/thumbnail-creator`)
- **Content SHA-256:** `1c36752163e03e353727c638d985ab809c9387298cbb89647851bb1d4c5ce293` (recomputed after the fixes; the scan JSON records the original)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Sandbox:** pending (sign-off prep). Second review: pending.

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 25505 bytes | yes |
| `CHANGES.md` | written by us | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings: 10 (all shell-pattern hits, none hard):
  - R14 `shell-pattern` SKILL.md:30 - persistence location: To persist it across sessions, add to your shell profile (`~/.zshrc` or `~/.bashrc`):
  - R14 `shell-pattern` SKILL.md:33 - persistence location: echo 'export GEMINI_API_KEY=<your-key>' >> ~/.zshrc
  - R14 `shell-pattern` SKILL.md:34 - persistence location: source ~/.zshrc
  - R11 `shell-pattern` SKILL.md:50 - package install (check pinning): pip install google-generativeai Pillow requests
  - R11 `shell-pattern` SKILL.md:56 - package install (check pinning): uv pip install google-generativeai Pillow requests
  - R11 `shell-pattern` SKILL.md:342 - package install (check pinning): pip install google-generativeai Pillow
  - R11 `shell-pattern` SKILL.md:356 - package install (check pinning): print("ERROR: google-generativeai not installed. Run: pip install google-generativeai")
  - R11 `shell-pattern` SKILL.md:363 - package install (check pinning): print("ERROR: Pillow not installed. Run: pip install Pillow")
  - R11 `shell-pattern` SKILL.md:558 - package install (check pinning): | `ModuleNotFoundError: google.generativeai` | Dependency missing | Run `pip install google-generativeai` |
  - R11 `shell-pattern` SKILL.md:637 - npx runs a package from the registry: Install only this skill: `npx pm-claude-skills add --skills thumbnail-creator`
  - All ten hits were resolved in this copy - see `CHANGES.md`; the scan JSON records the original file.
- Domains found:
  - `aistudio.google.com` (SKILL.md:22, SKILL.md:371) - the page where the user obtains the Gemini API key; a link only, not contacted by the skill
  - `mohitagw15856.github.io` (SKILL.md:639) - the author's browser-run promo link; a link only, never contacted by the skill
- `generativelanguage.googleapis.com` is contacted by the Gemini SDK; it is declared in `source.json`.

## Safety and credit checklist (§8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; licence allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass after fixes | The skill is honest about what it does. Fixed: shell-profile persistence, unpinned installs, the npx line and the open article URL. |
| C. Code | Pass | The embedded `generate_image.py` template was read in full: it writes images to the working folder, reads `GEMINI_API_KEY` from the environment, has no eval/exec and no destructive action. |
| D. Dependencies | Pass after fixes | `google-generativeai==0.8.5`, `Pillow==11.3.0`, `requests==2.32.4` pinned. |
| E. Network | Pass | `generativelanguage.googleapis.com` only (HTTPS), declared; `aistudio.google.com` is a key link, not contacted. |
| F. Credentials and personal data | Pass | One user-supplied credential, `GEMINI_API_KEY`, read from the environment and never written to disk or logs. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | Pending sandbox | Class C - sandbox test and second review happen at sign-off. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: ["python"]` - filesystem read `working-folder`, write `working-folder` - network `["generativelanguage.googleapis.com"]` - credentials `["GEMINI_API_KEY"]` - installs `["google-generativeai==0.8.5", "Pillow==11.3.0", "requests==2.32.4"]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`media/creators` (also: `design/graphic`) - chosen from the skill's actual content.

## Findings disposition and modifications

Modified - see `skills/thumbnail-creator/CHANGES.md`: removed shell-profile persistence advice, pinned dependencies, dropped the npx install line and bounded the article-URL fetch. A top notice was added to `SKILL.md`; the licence is unchanged.

## Notes

Class C: the Gemini image API (via the google-generativeai SDK), one credential (`GEMINI_API_KEY`), and generated images written into the working folder. The embedded `generate_image.py` is a template the agent writes and runs; it was read, not run, in this review.
