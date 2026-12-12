# Changes from the original

**Skill:** `qms-documentation-manager`
**Original:** https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/ra-qm-team/skills/quality-documentation-manager
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `scripts/document_version_control.py` | New documents are created as Draft, not Approved | A new controlled document was recorded as Approved with no review (R19) | Not yet |
| 2026-12-12 | `scripts/document_version_control.py`, `SKILL.md` | Relabelled the name-and-hash signature as a demo that is not a 21 CFR Part 11 e-signature; the signer title is now an argument instead of hard-coded "QMS Manager" | The script claimed Part 11 signatures it does not provide (R19) | Not yet |
| 2026-12-12 | `scripts/document_version_control.py` | `--revise` labelled as not implemented; usage text and docs corrected | It printed "Would revise" and documented a wrong command line (R19) | Not yet |
| 2026-12-12 | `scripts/document_version_control.py` | Refuses to overwrite an existing document or archive file with the same ID; `./doc_store` is created only when something is written | Same-minute creates silently overwrote files and metadata; read-only commands created a folder | Not yet |
| 2026-12-12 | `SKILL.md` | Documented the version-control script, its file writes to `./doc_store/` and its limits; added an information-not-advice line recommending a qualified regulatory or quality professional | Undeclared file writes; regulated-field line (R23) | Not yet |
| 2026-12-12 | `references/21cfr11-compliance-guide.md` | Removed 21 CFR 11.10(e) from the predicate-rule table; labelled password and session values as example policy | 11.10(e) is Part 11's own audit-trail clause; the values are not Part 11 requirements | Not yet |
| 2026-12-12 | `references/document-control-procedures.md` | Retention wording changed from "Life of device + 2 years" to "Device lifetime, not less than 2 years from release" | Matches ISO 13485 clause 4.2.5 | Not yet |
| 2026-12-12 | `scripts/document_validator.py` | `--output json` serialises the Severity enum as its value instead of crashing | Sandbox report: crash with `--output json` | not yet |
| 2026-12-12 | `scripts/document_version_control.py` | (Previously undeclared) Typo fixed: the status string "OBsolete" became "Obsolete" in `withdraw_document` | Complete change record | Not yet |
| 2026-12-12 | `references/document-control-procedures.md` | Quality Records retention row changed from "2 years beyond device discontinuation" to "Device lifetime, not less than 2 years from release" | Inconsistent with the corrected rows above it and with ISO 13485 4.2.5 | Not yet |
| 2026-12-12 | `SKILL.md` | Added: the `signature_hash` is a plain checksum, not a Part 11 electronic signature | Avoids overstating compliance (R23) | Not yet |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```

`LICENSE` was copied verbatim from the repository root at the pinned commit (the original skill folder had none).
