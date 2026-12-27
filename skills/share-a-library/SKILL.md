---
name: share-a-library
description: Use when a managed library is ready to publish to GitHub and hand to teammates as an install command. Run the GitHub publishing steps, then return the exact shareable install command.
category: workflow
version: 4.1.0
---

# Share A Library

> Modified by Darts, 2026-12-27: pinned every `npx ai-agent-skills` call to `@4.3.2` and required explicit user confirmation before creating a public GitHub repo or pushing files. Original: https://github.com/moizibnyousaf/ai-agent-skills/blob/6d95c788aa22ce39a4807b9a4c31c758a2036dc6/skills/share-a-library/SKILL.md

## Goal

Turn a finished local library into a real shared artifact with a repo URL and an install command another agent can use.

## Preconditions

- You are already inside a managed library workspace.
- The library has been sanity-checked.
- `npx ai-agent-skills@4.3.2 build-docs` has already run, or you run it now before publishing.

## Workflow

1. Regenerate docs if needed.

```bash
npx ai-agent-skills@4.3.2 build-docs
```

2. Confirm with the user before publishing. Show the proposed repository name (`<owner>/<repo>`), visibility (`--public`), and the list of files that will be staged (do not blindly commit `.env` or secret files), and wait for explicit approval. Once confirmed:

```bash
git init
git add .
git commit -m "Initialize skills library"
gh repo create <owner>/<repo> --public --source=. --remote=origin --push
```

3. Return the exact shareable install command.

If the library has a `starter-pack` collection:

```bash
npx ai-agent-skills@4.3.2 install <owner>/<repo> --collection starter-pack -p
```

Otherwise:

```bash
npx ai-agent-skills@4.3.2 install <owner>/<repo> -p
```

## Guardrails

- Always get explicit user confirmation before running `gh repo create --public` or `git push`.
- If the repo already exists, connect the existing remote and push instead of creating a duplicate.
- Prefer the collection install command when a curated starter pack exists.
- Return the actual repo coordinates you used, not placeholders.

## Done

Return:

- the repo URL
- whether you shared a collection or the whole library
- the exact install command to hand to teammates
