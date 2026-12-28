# Review checklist: `postgres-best-practices`

- **Reviewer:** AI first pass (Antigravity / Gemini high-reasoning; awaiting human maintainer sign-off)
- **Date:** 2026-12-28
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/neondatabase/agent-skills (`vendor/github.com/neondatabase/postgres-skills/skills/postgres-best-practices`) @ `7fe7e4b6a1f8782c4c7f479f26c61bba45707fbb`
- **Content SHA-256:** `9f15cb5fe228ca4ff364fee923979a4376e36a0cb5a88ab58a26cc1ddab99eab`
- **Risk class:** A
- **AI-assisted first pass:** yes (Antigravity)
- **Reviewer independence:** Independent first-pass safety read; not authored by reviewer. [x]

## Files read

| File | Lines | Read in full |
|---|---|---|
| `CHANGES.md` | 7 | [x] |
| `LICENSE` | 202 | [x] |
| `references/backup-restore.md` | 372 | [x] |
| `references/bulk-loading.md` | 315 | [x] |
| `references/connection-pooling.md` | 310 | [x] |
| `references/hot-standby.md` | 221 | [x] |
| `references/indexing.md` | 318 | [x] |
| `references/logical-replication.md` | 603 | [x] |
| `references/major-version-upgrades.md` | 334 | [x] |
| `references/performance-diagnostics.md` | 553 | [x] |
| `references/query-optimization.md` | 294 | [x] |
| `references/query-patterns.md` | 566 | [x] |
| `references/schema-design.md` | 362 | [x] |
| `references/security-roles.md` | 489 | [x] |
| `references/transaction-isolation.md` | 344 | [x] |
| `SKILL.md` | 49 | [x] |

## Automated scan

- **Hard failures:** 0
- **Findings:** 10
- **Suggested min class:** A
- **Notes:** All 9 scanner R16 hits across bulk-loading.md, logical-replication.md, major-version-upgrades.md, and performance-diagnostics.md are illustrative SQL/CLI documentation examples (including comments, lock tables, and temp-table drops), not instructions to run destructive commands unattended; adding an explicit R16 confirmation safeguard to SKILL.md. Total 5,123 lines are 100% markdown reference docs with 0 code files (max file 603 lines, all 14 files read in full), so R10 code-line limit does not apply.

## Safety (SAFETY.md v1.2)

- **A. Provenance & licence:** Pass — original-author repo pinned to exact 40-hex commit `7fe7e4b6a1f8782c4c7f479f26c61bba45707fbb`, SPDX `Apache-2.0`.
- **B. Instructions (R1–R7, R16, R21, R23, R24):** Pass — every file read in full as untrusted data; no prompt injection, hidden markup, or safety bypass. N/A (non-regulated market).
- **C. Code & Dependencies (R8–R11, R17):** Pass — Risk Class A (instructions only; 0 code files; no unpinned runtime installs).
- **D. Network & Credentials (R12–R15):** Pass — no telemetry, no credential store access, no persistent agent-config modifications.
- **Modifications (CREDITS.md §6):** `SKILL.md`: R16: added explicit user-confirmation safeguard for destructive SQL/admin examples

## Outcome

- **First-pass recommendation:** Ready for human sign-off (`awaiting-sign-off`, Risk Class A).
