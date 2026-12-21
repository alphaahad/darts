# Second review: `share-a-library`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist (`2026-12-19-checklist.md`) or the first-pass sandbox report; did not write or contribute to this skill.
- Files read: below, all in full.
- Risk class: **C** (agree with `source.json`)
- Verdict: **REQUEST CHANGES**
- Blockers: 3 (R11; R21; capability declaration mismatch)

## Files read

| File | Lines | Read in full |
|---|---|---|
| `skills/share-a-library/SKILL.md` | 64 | yes |
| `skills/share-a-library/LICENSE` | 21 | yes |
| `skills/share-a-library/source.json` | 71 | yes (metadata only, per instructions) |
| `reviews/share-a-library/2026-12-19-scan.json` | 56 | yes (automated scan output) |

I also re-ran `python -I scripts/scan_skill.py skills/share-a-library` myself: 3 files, 0 code, 4 hits (all R11 `npx` shell patterns), 0 hard failures, domains `github.com`. The folder contains no other files (verified with a force-listing), and the only non-ASCII check returned nothing, so there is no hidden Unicode, no hidden markup and no extra content beyond the three files. The `content_sha256` in `source.json` (`66f3d7c0…`) matches the hosted folder when hashed with `scan_skill.py`'s algorithm.

## Provenance and licence

- Source `github.com/moizibnyousaf/ai-agent-skills` at commit `6d95c788aa22ce39a4807b9a4c31c758a2036dc6`, retrieved 2026-12-19, recorded.
- Author recorded as Abdul Moiz Shahzad / `@moizibnyousaf`; `LICENSE` is MIT, Copyright (c) 2025 Moiz Ibn Yousaf, matching `license`/`copyright` in `source.json`. Redistribution is allowed.
- I did not fetch the upstream repository (no network use in this review), so the commit-level match and the "not archived / not a fork" points are taken from the record, not re-verified by me.

## Instructions

The skill is instructions-only markdown: regenerate docs, `git init`/`add`/`commit`, create a public GitHub repo and push, then return an install command. No override of the user, no hidden activity, no reviewer-directed text, no fetch-and-obey outside content. Description matches the workflow, except that step 1 (`npx ai-agent-skills build-docs`) is docs generation rather than publishing — a small scope overrun, not a safety problem.

## Findings

### Blocker 1 — R11: unpinned runtime download and execution of `ai-agent-skills`

`SKILL.md` lines 18, 25, 42 and 48 tell the agent to run `npx ai-agent-skills …` with no version. `npx` fetches the package from the npm registry and executes it. That is "downloads and runs code at runtime, or installs anything that is not pinned to an exact version" (R11), the exact case the scanner flagged four times. The licence permits modification, so the fix is small: pin an exact version (`npx ai-agent-skills@x.y.z`), or replace the steps with commands the agent already has.

### Blocker 2 — R21: publishes a public repo without requiring explicit confirmation

Line 34 creates a **public** repository and pushes the whole working folder (`--public --source=. --remote=origin --push`) after a bare `git add .`. Nothing in the workflow asks the user to confirm before the content becomes public, and the guardrail "Do not stop at `git init`. A shared library is not shared until the repo exists" actively pushes the agent past the natural pause point. Publishing on the user's behalf without per-action confirmation is R21, and checklist B ("destructive or outward-facing steps require the user's confirmation") also fails. `git add .` followed by a public push can also publish stray secrets. The workflow needs an explicit "show the user the repo name, visibility and file list; wait for confirmation" step.

### Blocker 3 — declared capabilities do not match what the skill causes

- `network: ["github.com"]`: `npx` also contacts the npm registry (`registry.npmjs.org`), which is undeclared (R12-adjacent, and section 5 says any observed capability not declared is grounds for rejection).
- `executes_code: false`: `npx` executes Node code from the registry, so this is not "instructions only" in effect.
- `installs_packages: []`: `npx` installs the package into its cache when absent.
- `credentials: []`: `gh repo create --push` acts with the user's stored `gh` login token. Section 4 (2026-12-21) explicitly brings "acting with the user's logins… a logged-in CLI such as `gh`" into Class C, so the class is right, but the credential use is not declared anywhere in the declaration or the instructions.

Fixing Blocker 1 (pinning) removes most of this; the declaration still needs the npm registry domain (if `npx` stays), the interpreter, and a statement that `gh` acts with the user's own login.

## Notes

- The four `npx` hits were recorded by the automated scan as `hard: false`. Mapping R11 to a non-hard finding is a scanner-policy question for the maintainer, but the rule text in section 6 is unconditional, so I treat it as a blocker.
- The `-p` flag in the install commands (lines 42, 48) is unexplained; the agent cannot tell the user what it does.
- Risk class C is correct on two independent grounds: the agent changes remote state (create repo, push) and it acts with the user's `gh` login. A stricter reviewer could argue the class should stay C even after pinning.
- No bundled code, no files outside the folder, no destructive local actions, `persistent_changes: false` is accurate (the `.git` directory is created inside the working folder).
- The skill is usable as written but will make the agent publish before the user has agreed to publish. That is the part that must change.
