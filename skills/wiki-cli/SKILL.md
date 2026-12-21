---
name: wiki-cli
description: "Detect and use the official Obsidian command-line interface as a read-only vault transport; use for wiki-cli, Obsidian CLI, Obsidian read, Obsidian search, vault transport, which transport, transport detection, backlinks, tags, or Obsidian command line. Route general vault Q&A to wiki-query and BM25 indexing or reranking to wiki-retrieve. Mutations always go through the claude-obsidian transaction core."
---

*Modified by Darts, 2026-12-21: removed promotional or dangling external references; removed the transport-detector script section and the remaining wiki references path text (kept Obsidian CLI reads with a filesystem fallback)*

# Obsidian CLI read transport

Use this skill only to detect transport and read or search a selected vault.
The official executable is `obsidian`; binary presence alone does not prove it
is usable.

## Detect safely

Check whether `obsidian` is on the PATH, then try one harmless read-only
command from the selected vault (see below). Treat the CLI as usable only when
that command returns a normal result. A supported CLI can still be unavailable
because the Obsidian app is not running, command line access is disabled, or
its response is an error. Do not write any transport or configuration file.
Use filesystem reads as the portable fallback.

## Read and search

Run official CLI commands from the selected vault so Obsidian resolves the
correct workspace. Confirm supported syntax with the installed CLI before
relying on optional commands. Typical read-only forms are:

```bash
(cd "$VAULT" && obsidian read path="$NOTE")
(cd "$VAULT" && obsidian search query="$QUERY")
```

Always double-quote `"$NOTE"` and `"$QUERY"`, pass key-value form (`path=` /
`query=`) or `--` where supported, and reject untrusted vault titles or queries
starting with `-` that could be interpreted as CLI options.

Use read-only commands for backlinks, tags, or Bases results only when the
CLI is usable. Otherwise read files under `$VAULT` directly
and use `rg` for search. Reject absolute note arguments, traversal, symlinks, or
resolved paths outside the selected vault.

## Mutation boundary

Do not use CLI create, write, append, property-set, daily-append, move, rename,
or delete commands. Do not replace those commands with direct filesystem
writes. Any knowledge or configuration change must be expressed as one
reviewed transaction through the portable core (the claude-obsidian
transaction core, not included here).

Transport choice never changes mutation semantics. The CLI is an optional read
surface, not a lock manager, transaction engine, or Git checkpoint mechanism.

## Checkpoint

Observe actual capability, think about the least complex read transport, verify
that every resolved path stays in the vault, and accept filesystem fallback
when the CLI is not ready.
