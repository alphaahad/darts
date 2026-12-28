# Review checklist: `zarr-python`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/K-Dense-AI/scientific-agent-skills (`skills/zarr-python`) @ `cf1d86a151032053f89089b79f24642240b754cb`
- **Content SHA-256:** `9a8a1ec4bed8bf7d41a613bbcdbe001870d8394816862a6fce6e409b2da945d1`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `CHANGES.md` | 7 | [x] |
| `LICENSE.md` | 21 | [x] |
| `references/api_reference.md` | 68 | [x] |
| `references/chunking_and_compression.md` | 108 | [x] |
| `references/integration.md` | 133 | [x] |
| `references/performance_and_patterns.md` | 145 | [x] |
| `references/review.md` | 37 | [x] |
| `references/storage_backends.md` | 113 | [x] |
| `references/v3_migration.md` | 91 | [x] |
| `SKILL.md` | 174 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 2
- **Suggested min class:** A
- **Notes:** Scanner R11 hits on SKILL.md lines 27 and 29 are false positives because every package is pinned with exact versions (zarr==3.4.0, numpy==2.5.3, fsspec==2026.9.0, s3fs==2026.9.0, gcsfs==2026.8.1). Remote S3/GCS/HTTP snippets in references/storage_backends.md are illustrative user-application examples (Class A per SAFETY.md §4). Manual review caught unasked citation insertion in SKILL.md lines 173-188 (R24).

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `cf1d86a151032053f89089b79f24642240b754cb`, SPDX `MIT`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** `SKILL.md`: R24/R12: removed R24/R12 unrequested citation-insertion and arXiv-fetch section

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
