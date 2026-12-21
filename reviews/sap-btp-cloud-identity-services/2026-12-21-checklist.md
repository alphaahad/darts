# Review checklist: `sap-btp-cloud-identity-services`

- **Skill:** SAP BTP Cloud Identity Services (`sap-btp-cloud-identity-services`)
- **Reviewer:** Claude Opus 5.5 (AI first pass, batch 012 cluster 22), prepared for the named human approver; no stake in the skill.
- **Date:** 2026-12-21
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/secondsky/sap-skills @ `652a861d3ed422b71f01c8805f9ec03b14017cd8` (path `plugins/sap-btp-cloud-identity-services/skills/sap-btp-cloud-identity-services`, retrieved 2026-12-21)
- **Licence:** GPL-3.0
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** `agents/openai.yaml` (294 B), `LICENSE` (35149 B), `README.md` (1748 B), `references/app-integration-patterns.md` (6817 B), `references/authorization-management.md` (6345 B), `references/identity-authentication.md` (6673 B), `references/identity-provisioning.md` (6272 B), `references/troubleshooting.md` (7811 B), `references/xsuaa-to-ias-migration.md` (6525 B), `SKILL.md` (11561 B), `source.json` (2014 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** fresh scan of the prepared folder (`reviews/sap-btp-cloud-identity-services/2026-12-21-scan.json`): 0 hit(s), 0 hard failure(s). No hits.
- **Category (final):** primary `engineering/security`, also `engineering/devops`.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** none (`modified: false`, copied verbatim)

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit recorded; GPL-3.0 `LICENSE` copied verbatim and matches the frontmatter `license: GPL-3.0`. Strong copyleft - must be labelled "Copyleft: changes must stay under GPL-3.0"; never mix its files into another skill. The GPL text carries no author notice, so `copyright` is null; the frontmatter names maintainer Eduard Jiglau (repo owner secondsky). |
| B. Instructions | Pass | Documentation only. `cf` CLI examples (create/bind/unbind service, restage) are standard steps the user runs on their own BTP account; no override/hide/fetch/reviewer text. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None installed by the skill. |
| E. Network (Class C) | N/A | Class A - the skill contacts nothing itself. |
| F. Credentials and personal data | Pass | Certificate/key snippets are placeholders; no credentials are read. |
| G. System integrity | Pass | No persistent changes outside the working folder; no privilege elevation; no agent-config changes. |
| H. Behaviour | N/A | Class A - no sandbox test required. |
| Credit line | Pass | Eddie (secondsky) credited with link to the exact commit; maintainer Eduard Jiglau named in the skill. |

## Notes

Links point to help.sap.com, cap.cloud.sap, github.com (SAP-docs, SAP-samples) and two blogs - references only. README lists a command and agent from the parent plugin that are not part of this folder. `agents/openai.yaml` is display metadata. Cluster target role (`services/personal-services`) corrected to `engineering/security`.

**Human sign-off:** pending (named maintainer required).
