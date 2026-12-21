# Review checklist: `dashboard`

- **Skill:** Webnovel Dashboard (`dashboard`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/ricky-theseus/daisywriter @ `afbc34234ee3a6794a6de6886fb85e54f3a97b5a` (path `skills/webnovel/dashboard`, retrieved 2026-12-19)
- **Licence:** GPL-3.0 (`LICENSE` in the skill folder, copied verbatim); copyright: not stated in the licence file or skill (null)
- **Risk class:** B
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 3 (`LICENSE`, `SKILL.md`, `CHANGES.md`) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** fresh scan of the prepared folder: 2 soft R11 mentions, 0 hard failures. Both hits are the notice/`CHANGES.md` text describing the removed install line, not install instructions.
- **Category (final):** primary `media/creative-writing`, also `data/bi`. Target role corrected from data/bi: the skill serves novel writers, not analysts.
- **Capabilities summary:** `{"executes_code": ["bash", "python"], "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** Yes - removed the two unpinned `pip install -r requirements.txt` fallbacks and added a top notice (`modified: true`, `CHANGES.md`). GPL-3.0 allows it; changes stay under GPL-3.0 (`copyleft` label).
- **Sandbox:** pending (sign-off prep). Second review: pending.

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; GPL-3.0 allows redistribution and modification; `LICENSE` copied verbatim; `copyleft` label set. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). Read-only panel, explicitly no modification of project files. |
| C. Code | Pass (as instructions) | No code is bundled; the skill instructs running the plugin's own local Python server. The unpinned pip fallback was removed so no package install is instructed (R11). |
| D. Dependencies | Pass | The server's requirements come from the already-installed plugin; nothing is installed by the agent. |
| E. Network | Pass | No outside service; the panel listens on localhost only. |
| F. Credentials and personal data | Pass | No credential access; reads the user's own novel project. |
| G. System integrity | Pass | No persistent changes outside the working folder; no privilege elevation; no agent-config changes. |
| H. Behaviour | Pending | Class B - sandbox test still to run at sign-off. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Notes

The skill depends on the daisywriter plugin layout (`CLAUDE_PLUGIN_ROOT/dashboard`); a user without that plugin gets the documented error message, which is a usability limit, not a safety issue. `pip install` was the only package-install instruction, and it is gone.

**Human sign-off:** pending (named maintainer required).
