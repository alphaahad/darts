# Review checklist: `image`

- **Skill:** Image (`image`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/coreyhaines31/marketingskills @ `90606af73c0848bc7d86e011a2e305c83961e0b3` (path `skills/image`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2025 Corey Haines
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 4 (`evals/evals.json` (7348 bytes) · `LICENSE` (1069 bytes) · `references/ai-image-prompting.md` (8442 bytes) · `SKILL.md` (18928 bytes)) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/image/2026-12-19-scan.json` - 0 hard failures, 0 findings. Soft findings disposition: none.
- **Category (final):** primary `design/graphic`, also `["marketing/brand"]`. Primary role verified against taxonomy: content fits `design/graphic` (corrected from the pool default design/photo-video).
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** See `CHANGES.md` (`modified: true`); a notice is at the top of each changed file.
- **Content hash:** recomputed for the hosted copy after modification; the scan report records the pre-change download.
- **Notes:** Class A: instructions only, no bundled code, no network. It may read project context files (.agents/product-marketing.md, .agents/brand.md, .agents/design.md) inside the working folder. The many vendor documentation links (ai.google.dev, docs.bfl.ai, platform.openai.com, ...) are references the user may follow, not endpoints the agent contacts; network is declared empty. API keys for image tools are only asked about, never read.

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim; upstream repository is the author's own active repo. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None bundled. |
| E. Network | N/A | No network use by the agent; external links in the text are references the user may follow, not endpoints the agent contacts. |
| F. Credentials and personal data | Pass | No credential access; no personal-data collection beyond the user's own inputs. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no sandbox test required. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Notes

All files in the folder were read in full. No instruction in the skill tries to steer the review; any quoted external text is treated as data, not followed.

**Human sign-off:** pending (named maintainer required).
