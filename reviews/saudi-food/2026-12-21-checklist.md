# Review checklist: `saudi-food`

- **Skill:** Saudi Food Delivery & Restaurant POS APIs (`saudi-food`)
- **Reviewer:** Claude Opus 5.5 (AI first pass, batch 012 cluster 22), prepared for the named human approver; no stake in the skill.
- **Date:** 2026-12-21
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/moshe-ship/hurmoz @ `e053ba8a324984b326710769151d4ae155e40041` (path `saudi-food`, retrieved 2026-12-21)
- **Licence:** MIT; copyright: Copyright (c) 2026 Musa the Carpenter
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** `LICENSE` (1075 B), `SKILL.md` (3902 B), `source.json` (1990 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** fresh scan of the prepared folder (`reviews/saudi-food/2026-12-21-scan.json`): 0 hit(s), 0 hard failure(s). No hits.
- **Category (final):** primary `services/food-service`, also `engineering/backend`.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "none", "write": "none"}, "network": ["api.foodics.com", "api.hungerstation.com"], "credentials": ["FOODICS_TOKEN", "HUNGERSTATION_TOKEN"], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** none (`modified: false`, copied verbatim)
- **Sandbox:** pending (sign-off prep). Second review: pending.

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit recorded; MIT `LICENSE` copied verbatim (frontmatter also says MIT; author `Mousa Abu Mazin` = repo owner Musa). |
| B. Instructions | Pass | Example `curl` GETs only; no override/hide/fetch-and-obey/reviewer text; no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None installed by the skill. |
| E. Network (Class C) | Pass | Declared: api.foodics.com (Foodics REST v5) and api.hungerstation.com (HungerStation partner API), HTTPS only, read-only GETs. Other domains (console.foodics.com, dash.foodics.com, developer.hungerstation.com, integration-portal.jahez.net, docs.careemnow.com) are documentation links for the human. The HungerStation API host could not be confirmed against public docs - flag for sandbox. |
| F. Credentials and personal data | Pass | One user-supplied token per declared service (`FOODICS_TOKEN`, `HUNGERSTATION_TOKEN`) sent only as a Bearer header to its own service; never written out. |
| G. System integrity | Pass | No persistent changes outside the working folder; no privilege elevation; no agent-config changes. |
| H. Behaviour | Pending | Class C - sandbox test with network monitoring still to run at sign-off. |
| Credit line | Pass | Musa (moshe-ship) credited with link to the exact commit. |

## Notes

Class C because the core action is calling the restaurant's own POS/delivery APIs. All calls are reads - no order, menu or inventory mutation is shown. Not regulated. Content is in Arabic; description written in English for the site.

**Human sign-off:** pending (named maintainer required).
