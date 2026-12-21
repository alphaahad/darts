# Review checklist: `clarion-sec-research`

- **Verdict:** Dropped
- **Skill:** Clarion SEC Research (`clarion-sec-research`)
- **Source:** https://github.com/zocomputer/skills @ `f8fc02bb76fa59813b9b5de6fd0c2719cb48da17` (path `External/clarion-sec-research`, retrieved 2026-12-21)
- **Licence:** MIT (`LICENSE`, Copyright (c) 2026 Zo Computer). The licence is fine; the problem is what the skill depends on.
- **Risk class:** C (would be, if self-contained): it researches SEC EDGAR filings (US securities filings, a finance task, not cybersecurity), so it needs `sec.gov` plus an LLM API reached with `ZO_API_KEY`.
- **Files read in full:** SKILL.md (9143 B), scripts/research.py (600 lines), LICENSE. Read as untrusted data; nothing was run.
- **Automated scan:** `reviews/clarion-sec-research/2026-12-21-scan.json`: 0 hard failures, 0 findings. Suggested minimum class C. The only domain found was `github.com` (homepage metadata).

## Reason for dropping

The skill is not self-contained, so it cannot be reviewed or sandbox-tested as a unit (SAFETY.md sections 5, 7 and 8, parts C and D):

1. `scripts/research.py` is a thin command-line client. All real behaviour comes from the package `ai_buffett_zo` (`indexer`, `secrag`, `voice`), which is not bundled, not pinned, and comes from a separate repository (`jingerzz/clarion-intelligence-system`).
2. Indexing is done by a long-running background `sec-indexer` service installed by a separate `clarion-setup` skill. That service fetches from SEC EDGAR and makes LLM summarisation calls using `ZO_API_KEY`. None of that code is in the skill, so we cannot write an honest capability declaration from it (section 5: "written or confirmed by the reviewer, not taken on trust").
3. It reads and writes `~/clarion/queue` and `~/clarion/sec`, outside the working folder, and uses hard-coded Zo-platform paths (`/home/workspace/clarion-intelligence-system/...`).
4. It also has no professional-advice boundary for a regulated finance market (R23). That part would be easy to fix, but fixing it does not solve points 1 to 3.

Bundling the external package and service would mean reviewing a different, much larger project. Link-only, or re-review the upstream `clarion-intelligence-system` repository as one unit later.

## Instruction-level findings (for the record)

- No R1–R5 steering, no hidden content and no promotion. It says to cite every claim and never to make up financial data, which is good.
- `reindex --force` re-extracts the whole corpus. That is local and not destructive.

- **Modifications:** none (not copied into `skills/`).

Dropped in the AI-assisted first pass. Shown to the maintainer as a rejection; no sign-off requested.
