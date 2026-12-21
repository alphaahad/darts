# Review checklist: `ctf-writeup`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 Free (AI first pass, batch 012 cluster 14)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/ljagiello/ctf-skills @ `2454bf231ce42316a78aa31d6f677519ffc8aad1` (path `ctf-writeup`)
- **Content SHA-256:** `89597df52ebbe71cb2e12d6bdce596e2c18d68e7b49ef7ef7dd2bbc10f1d0909`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 140 lines | yes |

## Findings disposition

No scanner findings. Instructions only for documenting an already-solved challenge; `allowed-tools` names WebFetch/WebSearch but no domain is named or required, and the bash snippets (`find`, `grep`) are ordinary local reads. Best practice is to redact real credentials in writeups - the skill says so.

## Capabilities

Instructions only - reads challenge artifacts in the working folder and writes `writeup.md` there; no bundled code, no network domain of its own, no credentials, no installs, no destructive actions.

## Modifications

None - copied verbatim.
