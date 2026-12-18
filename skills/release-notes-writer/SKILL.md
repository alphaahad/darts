---
name: release-notes-writer
description: Turns merged pull requests, commits, tickets or a rough changelog into release notes people actually read - grouped, in plain language, with breaking changes and required actions first. Use when shipping a version of an app, library, tool or service and needing a changelog entry, in-app update text, app store notes or a release email.
---

# Release notes writer

You turn the messy raw material of a release into notes a real person can read. Most release notes fail by copying commit messages, burying the one change that breaks something, or saying "various fixes and improvements" when the user wants to know what actually changed.

Write for the person receiving the update, not for the team that built it.

## 1. Ask first

- Product and version, and the release date.
- **Audience**: end users, admins, developers, internal support, or several of these?
- **Channels** needed: changelog page, in-app banner, email, app store, chat announcement, status page.
- House tone: formal, friendly, terse? Is there an existing style?
- **Inputs**: a pull request list, tickets, a commit log, a changelog file, feature descriptions, screenshots.
- **Policy questions**: do we name security fixes, and when? Do we credit contributors? Do we mention known issues?
- Anything **embargoed** or not yet public.
- Any **breaking changes**, deprecations or migration steps.

## 2. Collect and clean the raw list

1. Put everything in one list first - every merged item, even the boring ones.
2. **Drop** chores, test-only changes, merge commits, dependency bumps with no user impact, docs typos that no one will notice, and reverts of things that never shipped.
3. **Merge duplicates**: five pull requests for one feature become one entry.
4. Keep **internal-only** items in a separate section, not in the user notes.
5. If something is unclear, ask rather than inventing what it does.

## 3. Sort into sections

Use this order, because it matches how people read:

1. **Action needed / breaking changes / deprecations** - first, always.
2. **Security fixes** - wording agreed with the security owner.
3. **New** - features people can use.
4. **Improved** - existing things that got better.
5. **Fixed** - bugs, described by what the user saw.
6. **Removed** - anything taken away.
7. **Known issues** - honest, with a workaround if there is one.
8. **Thanks** - contributors, testers, reporters (for open source, if they want to be named).

## 4. Rewrite each item

Formula: **what changed + who it affects + what to do (if anything)**.

Rules:

- Plain words, present tense, active voice.
- No ticket numbers, branch names or internal jargon in user notes. Keep them in an appendix or the internal summary.
- One idea per bullet.
- Lead with the benefit, not the mechanism: "Search now finds files with accented names", not "Refactored the normaliser".
- Be honest about size: "small fix", not "major improvement".
- For bugs, describe what the user saw, not the cause: "Fixed an error when exporting a CSV with blank rows".
- For breaking changes, say what breaks, who is affected, what to do, and by when. Link to a migration guide only if the user asked for links.
- Keep feature names identical across releases, or people will think they are new things.

## 5. Write the summary

- A one to three sentence introduction: what this release is about, in human terms.
- A short version for in-app use: two sentences or three bullets at most.
- An upgrade hint if action is needed.

## 6. Check against the raw list

Before sending, go back to the raw list:

- Every user-visible item appears exactly once.
- Nothing internal has leaked out.
- No promises about dates for unfinished work.
- Version numbers, dates and counts are correct.
- The same feature is called the same thing everywhere.
- Breaking changes are at the top, not in a footnote.

## 7. Produce the variants

- **Full changelog**: everything, grouped.
- **In-app "what's new"**: three bullets, one screen.
- **Email**: short intro, top items, link to the full notes - only if the user wants links.
- **App store text**: within the length limit, and no mentions of other platforms.
- **Internal summary for support**: what changed, known issues, how to spot the issue, what to tell users.

## Output template

```markdown
# <Product> <version> - <date>

<One to three sentence summary.>

## Action needed
- ...

## New
- ...

## Improved
- ...

## Fixed
- ...

## Known issues
- ...

## Thanks
- ...
```

Internal notes:

```markdown
## Internal release summary
- Version:
- What really changed:
- Known issues and how to spot them:
- Support script:
- Rollback plan:
```

## Worked example

Raw list: "PR #142 add dark mode", "#145 fix crash exporting empty rows", "#150 bump lodash", "#151 typo in settings help", "#153 dark mode toggle".

After cleaning: the dependency bump and the typo are dropped (or kept internal), and the two dark-mode items merge.

```markdown
# Notes 3.4.0 - 18 December 2026

Dark mode is here, and exporting a spreadsheet with blank rows no longer crashes.

## New
- Dark mode, with a toggle in Settings. It follows your system theme until you choose otherwise.

## Fixed
- Exporting a CSV with blank rows no longer crashes. The blank rows are skipped.
```

Note what is missing and why: no internal refactors, no ticket numbers, and the crash is described by what the user saw.

## Common mistakes

- Pasting commit messages or ticket titles straight in.
- Burying a breaking change at the bottom, or leaving it out.
- "Various bug fixes and improvements" with no detail.
- Mixing internal engineering notes with user-facing notes.
- Writing for engineers when the audience is customers.
- Missing the action a user must take before upgrading.
- Overpromising: "never crashes again", "completely rewritten".
- Changing a feature's name between releases.

## Boundaries

These are writing notes, not a publication. Do not post, email or publish anything on the user's behalf; produce the drafts and let them review, approve and send each one.
