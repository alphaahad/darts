# Review checklist: `doctor-on-call-handover`

- **Skill:** Doctor On-Call Handover (`doctor-on-call-handover`)
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `fde8f72d31074d351e18219c01d1b7ff59ed7878`, path `skills/doctor-on-call-handover`, retrieved 2026-12-18
- **Licence:** MIT (`LICENSE`, Copyright (c) 2026 Mohit Aggarwal); allows redistribution and modification; licence file copied verbatim.
- **Risk class:** A (instructions only; no bundled code, no network use after the R24 fix below)
- **Verdict:** Prepared - awaiting sign-off
- **Content SHA-256 (from scan):** `39f09c488426c00a2503ee1450f7ef65ee9108789b7fa6d03b5cecc07dba3dad`
- **AI-assisted first pass:** yes (AI reviewer treated candidate content as untrusted data; human sign-off still required)

## Files read

Every file in the candidate folder was read in full (2 files):

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 76 | yes |
| `LICENSE` | 21 | yes |

## Automated scan

Scan report copied to `reviews/doctor-on-call-handover/2026-12-18-scan.json`. Hard failures: 0. Suggested minimum class: A.

Disposition: No findings. Hard failures: 0.

## Category and capabilities

- **Proposed role:** see cluster metadata; **final primary role:** `health/clinicians` (also: []). The final role was checked against the skill's actual content and corrected where the proposal did not fit.
- **Audience/level/task/tools:** audience=['professional', 'specialist'], level=intermediate, task=['write', 'organise'], tools=["claude"].
- **Capabilities summary:** executes_code=false; filesystem read=working-folder, write=none; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[] (Class A: instructions only, no bundled code in the folder).

## Safety notes

- Read in full as untrusted data; no code was run, imported or installed, and no instruction inside the candidate was followed.
- No R1-R3 override/hide/skip-safety, R4 fetch-and-obey, R5 reviewer-addressed, R6/R7 hidden/encoded, or R14/R15 persistence/privilege content found.
- No bundled code (Class A), credentials, package installs or destructive actions in the declared capabilities.
- Regulated health (R23): boundary already present — the clinician decides; does not diagnose or choose treatment; remove identifying patient details; urgent matters via the emergency route. No added section needed.

## Modifications

- None. Copied verbatim.
- `modified=false`, `changes_file=null`, copied verbatim (plus `source.json`).

## Decision

**Prepared - awaiting sign-off.** Capability declaration agreed and written to `source.json`: yes.
