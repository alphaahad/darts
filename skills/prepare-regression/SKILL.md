---
name: prepare-regression
description: Use when pinning before/after sources and collecting PR or commit context for a regression investigation.
---

> Modified by Darts, 2026-12-19: replaced references to files outside this skill with plain descriptions. Original: https://github.com/trailofbits/skills/tree/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/plugins/regression-hunt/skills/prepare-regression

*Modified by Darts, 2026-12-21: Step 2 now uses only local git output and gh output the user provides (no API fetch).*

# Prepare a change

## When to Use

Input: PR URL or repository plus commit/range, and registry assignment.
Follow the project's evidence guidance (if it has one) after resolving the target commit.

## When NOT to Use

The same inputs have a verified preparation record; reuse it.

## Prepare

1. Read the project's regression standard and evidence contract, if it has one.
   Pin the complete change as S0/S1:
   commit parent or explicit range baseline; merge base to frozen head for unmerged
   PRs; merge first parent to merge commit, squash parent to squash, or the complete
   rebased series for merged PRs. Ambiguous ranges and missing root baselines block
   preparation.
2. Freeze commit titles/messages or PR title, body, discussion, reviews and inline
   comments with URLs and collection time, using only local git output and `gh`
   output the user provides; do not fetch from APIs. Record what was not
   available. Locate security/threat-model documents in both states; record paths
   or search limitations.
3. Build a frozen snapshot in a new directory of S0 and S1 with equivalent Git
   commands (checkout, worktree or archive). Preserve dependency/submodule/LFS
   revisions. Exclude later history;
   keep exports pristine and build in separate copies.
4. Write and seal `prepare.json` with boundary explanations, frozen context and
   source artifacts. If blocked, preserve collected evidence and name the prerequisite.

## Report Back

Keep detailed evidence in the sealed package. Return only:

- Status: `complete` or `blocked`, matching the record.
- Record: sealed `prepare.json` path, or why none was produced.
- Result: selected S0/S1 and material collection limitations.
- Blocker: missing prerequisite or required caller action, if blocked.

## Rationalizations to Reject

- “The PR is merged”: that does not identify the complete change boundary.
