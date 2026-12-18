# Review checklist: `tiledbvcf`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/K-Dense-AI/scientific-agent-skills @ `157fc7be3a4b6784821be0b58fa19d69b26990e0` (path `skills/tiledbvcf`)
- **Content SHA-256:** `e48d025cb5bd8da9d703b2d83e26a0cbfb53df54d766c4f3c6c20ad9311c8524` (from the automated scan)
- **Licence:** MIT (`LICENSE.md`, copied verbatim)
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Sandbox:** pending (sign-off prep). Second review: pending.

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE.md` | 1068 bytes | yes |
| `SKILL.md` | 13900 bytes | yes |
| `references/verification.md` | 6119 bytes | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings: none
- Domains found: `api.anaconda.org` (references/verification.md:7); `api.tiledb.com` (references/verification.md:62); `github.com` (SKILL.md:276, references/verification.md:34, references/verification.md:39, references/verification.md:92, references/verification.md:93); `pypi.org` (SKILL.md:281, references/verification.md:9, references/verification.md:56); `samtools.github.io` (references/verification.md:95); `tiledb-inc.github.io` (SKILL.md:277, SKILL.md:278, SKILL.md:279, SKILL.md:280, references/verification.md:91)

## Safety and credit checklist (§8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE.md` copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | Pass | No bundled code; commands in the instructions are user-run examples, read in full. |
| D. Dependencies | Pass | Installs named with exact versions in the instructions; `python=3.12` is a minor-series pin, noted for the sandbox step. |
| E. Network | Pass | `api.tiledb.com` is the TileDB Cloud API (token from `TILEDB_REST_TOKEN`); `conda.anaconda.org`, `pypi.org` and `api.anaconda.org` are the package channels and indexes used for the pinned install; `github.com`, `tiledb-inc.github.io` and `samtools.github.io` are documentation references only. HTTPS, no telemetry. |
| F. Credentials and personal data | Pass | Only the user-supplied `TILEDB_REST_TOKEN` env var is read; the skill says not to embed or print it. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | Pending sandbox | Class C - sandbox test and second review happen at sign-off. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: ["python", "bash"]` - filesystem read `working-folder`, write `working-folder` - network `["api.anaconda.org", "api.tiledb.com", "conda.anaconda.org", "github.com", "pypi.org", "samtools.github.io", "tiledb-inc.github.io"]` - credentials `["TILEDB_REST_TOKEN"]` - installs `["tiledbvcf-py==0.40.3", "tiledb-cloud==0.14.4", "azure-core-cpp==1.16.2", "azure-storage-blobs-cpp==12.16.0", "azure-storage-files-datalake-cpp==12.14.0", "capnproto==1.4.0", "c-blosc2==2.23.1"]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`health/life-sciences` (also: `data/data-eng`, `science-eng/lab`) - chosen from the skill's actual content.

## Findings disposition and modifications

Modified - see `skills/tiledbvcf/CHANGES.md`: Added a short professional-boundary section: technical data tool, not clinical interpretation; consult qualified genomics, clinical and bioinformatics professionals.
A top notice was added to `SKILL.md`; the licence is unchanged.

## Notes

Class C: technical genomics data tool. Network use is the TileDB Cloud API (api.tiledb.com, TILEDB_REST_TOKEN), conda/pip package indexes and documentation links; installation is via pinned conda packages. Primary category is in a regulated market (health), so a professional-boundary section was added. No bundled code; all commands are user-run examples.
