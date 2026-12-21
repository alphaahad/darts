# Review checklist: `review-team`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 18)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mvschwarz/openrig @ `08516bc754890bf2eb87d6ea7f3de7384303d5ed` (path `packages/daemon/specs/agents/shared/skills/pods/review-team`)
- **Content SHA-256 (as downloaded):** `d7c18345ff05903528ac57fde11c136ac94cd26135ce063e1ae3aa4186b20437`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 190 lines | yes |
| `SKILL.md` | 168 lines | yes |

## Findings disposition

Scanner: 0 hard failures; soft findings: R14 x1; domains seen: www.apache.org.

No hard failures. One R14 soft hit: reading the project's `CLAUDE.md` conventions doc as review context - a read of a project file, not a change to agent configuration; not a finding. `www.apache.org` is the licence URL. Instructions only. The `rig whoami`, `rig send` and `rig chatroom send` commands are the user's own OpenRig CLI and post findings to the user's own orchestrator/chatroom (local rig infrastructure; no outside service named). It references OpenRig docs by path (`docs/reference/...`, `$OPENRIG_HOME/reference/...`) in the user's project/install, not files of this skill. It explicitly says to stop and ask at hard lines (credentials, destructive deletes, money, publishing). Apache-2.0: LICENSE copied verbatim; no NOTICE file in the source. Target role in the batch plan was `people/managers`; corrected to `engineering/code-review` to match the content.

## Capabilities

Instructions only - reads the change, source and project docs in the working folder and writes review notes under `docs/review/` there; posts findings through the user's own `rig` CLI; no bundled code, no network domain of its own, no credentials, no installs, no destructive actions.

## Modifications

None - copied verbatim.
