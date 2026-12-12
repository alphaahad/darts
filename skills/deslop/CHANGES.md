# Changes from the original

**Skill:** `deslop`
**Original:** https://github.com/stephenturner/skill-deslop/tree/a906154bef375d9d49ed2ad7da13b2db16f0d3d2
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `references/tropes.md` | Removed | tropes.fyi licence could not be verified (R22) | no |
| 2026-12-12 | `SKILL.md`, `README.md` | Removed links to `tropes.md`, the "Eliminate AI tropes" rule (rules renumbered 3-9) and the tropes.fyi acknowledgment | Strip tropes.fyi-dependent material | no |
| 2026-12-12 | `SKILL.md` | Added to rule "Be specific": never add facts, numbers, names, dates or citations not given by the user; use marked placeholders | Stop the agent inventing evidence | no |
| 2026-12-12 | `references/examples.md` | Replaced invented figures, names and citations in examples 4, 8, 9 and 15 with placeholders; added a note that example specifics are never to be invented | Examples taught fabrication | no |
| 2026-12-12 | `LICENSE-stop-slop` | Added stop-slop's MIT notice (copied from hardikpandya/stop-slop @ `8da1f030185bdfe8471220585162991eaeb970e9`); `notice_file` set | MIT notice must travel with substantial portions | n/a |
| 2026-12-12 | `source.json` | Completed the cut-off `description` | Metadata fix | n/a |

**Third-party sources.** The author's README says this skill adapts material from (1) the tropes.fyi catalogue by Ossama Hassanein (`references/tropes.md`), whose licence Skilling could not verify, and (2) stop-slop by Hardik Pandya (https://github.com/hardikpandya/stop-slop, MIT per GitHub). Both are credited in `source.json`; **Skilling removed `references/tropes.md` (and the two links to it in SKILL.md) because the tropes.fyi licence could not be verified (R22).** The rest of the skill is unchanged apart from the rows above.
