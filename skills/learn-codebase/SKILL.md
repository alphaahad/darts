---
name: learn-codebase
description: Prime a codebase by reading every source file in full. Use when starting work on a new or unfamiliar project, or when the user asks to "learn the codebase", "read the codebase", "prime", or "get up to speed".
---

# Learn Codebase

> **Modified by Darts, 2026-12-19:** replaced a note addressed to reviewers with a user-facing cost note (R5). Original: https://github.com/thedotmack/claude-mem/blob/485dbf63eb77f73b29a8ba2e43a87ca2f6624bb8/plugin/skills/learn-codebase/SKILL.md

Please learn about the codebase by systematically and thoroughly reading
EVERY SOURCE FILE IN FULL, no matter how many there are. This will help us
build a deep understanding of the codebase we can work off of. This is
critical and non negotiable.

For large files, use the `Read` tool's `offset` and `limit` parameters
to page through the file in chunks (e.g. `offset: 1, limit: 500`, then
`offset: 501, limit: 500`).

## Cost note

Reading everything uses a lot of tokens up front, which pays off over the life
of the project. For large codebases, tell the user the expected cost before
starting and offer to scope the read to the folders that matter.
