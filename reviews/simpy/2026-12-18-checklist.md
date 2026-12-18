# Review checklist: `simpy`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/K-Dense-AI/scientific-agent-skills @ `157fc7be3a4b6784821be0b58fa19d69b26990e0` (path `skills/simpy`)
- **Content SHA-256:** `b67786ac96fec43dc0612820502fb5a36c5fe08f436c5eb7b79e9f611cd2856f`
- **Licence:** MIT (`LICENSE.md`)
- **Risk class:** B
- **Verdict:** Prepared - awaiting sign-off
- **Files read:** 17 of 17 in full
- **Scan findings:** 0 hard failures; 4 R11 hits, all the pinned `simpy==4.1.2` install (SKILL.md, references/cli-guide.md, references/sources.md prose, scripts/_common.py constant) - the dependency is pinned, so not a violation. URL domains found: doi.org, github.com, gitlab.com, ideas.repec.org, informs-sim.org, pypi.org, simpy.readthedocs.io, www.equator-network.org, www.informs-sim.org (documentation/licence references only, not runtime network use)
- **Category (final):** `data/scientist` (also: `data/statistics`)
- **Capabilities:** Runs Python (SimPy 4.1.2 + standard library only); reads and writes the working folder (explicit output files, refuses overwrite without --force); no network, no credentials, pinned install.
- **Modifications:** `SKILL.md` - removed the `## Citing Scientific Agent Skills` section (R24); see `CHANGES.md`. Scan re-run on the modified folder.
- **Notes:** MODIFIED: removed the unasked citation-insertion section (R24); scan re-run. Class B: 7 bundled Python CLIs are local, bounded, stdlib + pinned SimPy only, and make no network calls. All remaining URLs are documentation references, not runtime calls. R11 scan hits are the pinned `simpy==4.1.2` installs (not violations); the documented test command uses ephemeral pytest like other repo skills (dev-only).

- **Sandbox:** pending (sign-off prep). **Second review:** pending.
