# Review checklist: `obsidian-cli`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 18)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/iusztinpaul/ai-research-os-workshop @ `dc6660555266239cd36483cf51b5ab39febacf02` (path `plugins/ai-research-os/skills/obsidian-cli`)
- **Content SHA-256 (as downloaded):** `8190a36dd8bce1411cd2e290ee88d43c0500048e0efeae08adf6a6e584ad8a78`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 121 lines | yes |

## Findings disposition

Scanner: 0 hard failures; soft findings: none; domains seen: help.obsidian.md.

No scanner findings (`help.obsidian.md` is a documentation link). Instructions for the local `obsidian` CLI that ships with the Obsidian desktop app; it talks to the running app, not to a network service. Two capabilities needed a guard: the `overwrite` flag replaces an existing note, and `obsidian eval` runs JavaScript inside the app with full vault access. The original had no confirmation wording, so one was added (R16). `OBSIDIAN_CLI` is a path to the executable, not a credential. A sibling skill `/research` is mentioned by name only. Target role in the batch plan was `product/ops`; corrected to `everyday/organising` (note management) with `engineering/frontend` for plugin development.

## Capabilities

Instructions only - drives the local Obsidian CLI to read and write notes in the user's vault and may save screenshots in the working folder; no bundled code, no network, no credentials, no installs; overwriting notes and vault-changing `eval` need explicit confirmation.

## Modifications

Added a rule to show the command and get explicit confirmation before using `overwrite` or running `obsidian eval` code that changes the vault. Recorded in `CHANGES.md`; a “Modified by Darts” notice was added at the top of `SKILL.md`.
