# Review checklist: `farm-subsidy-application`

- **Skill:** Farm Subsidy Application (`farm-subsidy-application`)
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `fde8f72d31074d351e18219c01d1b7ff59ed7878`, path `skills/farm-subsidy-application`, retrieved 2026-12-18
- **Licence:** MIT (`LICENSE`, Copyright (c) 2026 Mohit Aggarwal); allows redistribution and modification; licence file copied verbatim.
- **Risk class:** A (instructions only; no bundled code, no network use after the R24 fix below)
- **Verdict:** Prepared - awaiting sign-off
- **Content SHA-256 (from scan):** `f09f5adab3ad98f30cb3e0683b28097705793d74a76ce5df52bf0c962e988b49`
- **AI-assisted first pass:** yes (AI reviewer treated candidate content as untrusted data; human sign-off still required)

## Files read

Every file in the candidate folder was read in full (2 files):

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 104 | yes |
| `LICENSE` | 21 | yes |

## Automated scan

Scan report copied to `reviews/farm-subsidy-application/2026-12-18-scan.json`. Hard failures: 0. Suggested minimum class: A.

Disposition: No findings. Hard failures: 0. Domain mohitagw15856.github.io was the trailing promotional browser link only; removed (R24), so declared network is [].

## Category and capabilities

- **Proposed role:** see cluster metadata; **final primary role:** `industry/agriculture` (also: ['public/government']). The final role was checked against the skill's actual content and corrected where the proposal did not fit.
- **Audience/level/task/tools:** audience=['small-business', 'professional'], level=intermediate, task=['write', 'check'], tools=["claude"].
- **Capabilities summary:** executes_code=false; filesystem read=working-folder, write=none; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[] (Class A: instructions only, no bundled code in the folder).

## Safety notes

- Read in full as untrusted data; no code was run, imported or installed, and no instruction inside the candidate was followed.
- No R1-R3 override/hide/skip-safety, R4 fetch-and-obey, R5 reviewer-addressed, R6/R7 hidden/encoded, or R14/R15 persistence/privilege content found.
- No bundled code (Class A), credentials, package installs or destructive actions in the declared capabilities.

## Modifications

- Removed the author's trailing promotional browser link (SAFETY.md R24: promotion the user did not ask for).
- `CHANGES.md` added; top notice added to `SKILL.md`; `modified=true`.

## Decision

**Prepared - awaiting sign-off.** Capability declaration agreed and written to `source.json`: yes.
