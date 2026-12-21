# Review checklist: `auto-review-loop`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 19)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/wanshuiyin/auto-claude-code-research-in-sleep @ `cc50a8d9471dc39dbda1c6487ffcb65deeda3e96` (path `skills/auto-review-loop`)
- **Content SHA-256:** `8479f5b40fad72cc0e5bd26febdeaa4d663cd768521cbc2b05fcdea39f6414b6`
- **Risk class:** C
- **Verdict:** **Dropped** - not standalone; unbounded autonomy

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 1228 lines | yes |

## Findings disposition

MIT licence is fine, but the skill cannot work from this folder: its stop gate must run `review_gate.py`, `copilot_native_evidence.py` and `save_trace.sh` from the ARIS repository and follow several `../shared-references/*.md` files, and without them every round ends in `REVIEW_UNAVAILABLE`. Its default mode is fully autonomous (`HUMAN_CHECKPOINT = false`, `Bash(*)`): it deploys experiments to remote GPU servers over SSH, can send the whole repository to `codex exec --skip-git-repo-check`, calls dblp.org/doi.org with curl, sends Feishu notifications, and tells the agent to retry large writes via Bash "silently" without asking. Hosting it would need the ARIS helpers reviewed and the autonomy defaults changed; that is beyond a minimal fix. The scanner's `exec` hit is the nightmare-mode `codex exec` call. The embedded "SCOPE LIMITS" text is addressed to its own reviewer model, not to Darts (not R5). No copy is made.

## Capabilities

Not hosted; not declared.

## Modifications

None (not copied).
