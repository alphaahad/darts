# Credit and Licence Policy

**Version 1.0 (draft) · 11 December 2026**

Every skill in this collection was made by someone. This policy sets out how we credit them, which licences let us host their work, and what we do when a licence does not. It sits beside [SAFETY.md](SAFETY.md): a skill is hosted only if it passes **both**.

The key words **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT** and **MAY** are used as defined in [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119).

> **Not legal advice.** This policy is written in good faith by people who are not lawyers. It aims to be stricter than the law requires, not looser. If you know better on any point, please open an issue.

---

## Contents

1. [Principles](#1-principles)
2. [Can we host it? Licence decisions](#2-can-we-host-it-licence-decisions)
3. [Where skills come from](#3-where-skills-come-from)
4. [What every hosted skill carries](#4-what-every-hosted-skill-carries)
5. [How credit is shown](#5-how-credit-is-shown)
6. [Changes and converted versions](#6-changes-and-converted-versions)
7. [Asking an author for permission](#7-asking-an-author-for-permission)
8. [Authors' rights: corrections and removal](#8-authors-rights-corrections-and-removal)
9. [Our own skills](#9-our-own-skills)
10. [Contributing to this collection](#10-contributing-to-this-collection)
11. [Names, logos and endorsement](#11-names-logos-and-endorsement)
12. [Credit record](#12-credit-record)
13. [Reviewer checklist](#13-reviewer-checklist)
14. [Appendix: standards used](#appendix-standards-used)

---

## 1. Principles

1. **Always credit.** Every hosted skill names its author(s), links to the original, and states its licence, everywhere it appears.
2. **The licence decides, not our intentions.** Being free and non-commercial does not give us the right to share someone's work. Only the licence, or the author's written permission, does.
3. **When the licence is unclear, we link instead of host.** A link always respects the author. A copy might not.
4. **Keep what the author asked us to keep.** Copyright notices, licence files and notice files travel with the skill, unchanged.
5. **Be honest about changes.** If we changed anything, including converting a skill to another tool's format, we say so, and the original stays one click away.
6. **Authors stay in control.** An author can correct their credit, switch to link-only, or have their skill removed, at any time, for any reason.

## 2. Can we host it? Licence decisions

Licences are identified with [SPDX identifiers](https://spdx.org/licenses/). The licence that counts is the one that covers **the skill's own files**: check the skill's folder and file headers first, then the repository root. A repository can contain parts under different licences.

| Licence group | Examples (SPDX) | Host? | Conditions |
|---|---|---|---|
| **Public domain / no conditions** | `CC0-1.0`, `Unlicense`, `0BSD`, `MIT-0` | **Yes** | Credit the author anyway, as a courtesy. |
| **Permissive** | `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `ISC`, `Apache-2.0`, `CC-BY-4.0` | **Yes** | Keep the copyright notice and licence text. **Apache-2.0:** also keep any `NOTICE` file and mark every changed file. **CC-BY-4.0:** give title, author, source and licence, and say if changed. |
| **Weak copyleft** | `MPL-2.0`, `LGPL-2.1`, `LGPL-3.0` | **Yes** | As above. Our changes to those files stay under the same licence. |
| **Strong copyleft** | `GPL-2.0`, `GPL-3.0`, `AGPL-3.0`, `CC-BY-SA-4.0` | **Yes, with care** | The skill and any version we change stay under the same licence. Label it clearly so users know. Never mix its files into a skill under another licence. |
| **Non-commercial** | `CC-BY-NC-4.0`, `CC-BY-NC-SA-4.0` | **Yes, labelled** | Allowed because we are non-commercial. Show a clear "Non-commercial use only" label: our users may not be. |
| **No derivatives** | `CC-BY-ND-4.0`, `CC-BY-NC-ND-4.0` | **Unchanged only** | Host the original files exactly. **No converted versions** for other tools, because conversion is a change. |
| **No licence** | none found | **No: link only** | No licence means all rights reserved. Link to it, or [ask the author](#7-asking-an-author-for-permission). Host only with written permission on record. |
| **Unclear or custom** | home-made terms, conflicting licences, "free to use" with no text | **No: link only** | Until the author clarifies in writing. |
| **Restrictive or proprietary** | terms forbidding redistribution, source-available licences | **No** | Link only, if at all. |

**If two licences apply** (for example, a dual licence `MIT OR Apache-2.0`), we pick one, record it as an SPDX expression, and follow its conditions.

## 3. Where skills come from

| Source | How we treat it |
|---|---|
| **Public GitHub (or other git) repositories** | Follow the licence table above. Record the exact commit (see [SAFETY.md, section 11](SAFETY.md#11-pinning-updates-and-re-review)). |
| **Gists and code snippets** | Usually no licence. Link only, unless the author gives permission. |
| **Reddit, forums, Discord, blog posts, social media** | Treated as **no licence**. A platform's terms give rights to the platform, not to us. Ask the author, or write our own version (below). |
| **Official vendor repositories** | Follow their licence like any other. Some vendor skills are published as examples under licences that do not allow redistribution: check, never assume. |
| **Skills written by maintainers or contributors** | See [sections 9](#9-our-own-skills) and [10](#10-contributing-to-this-collection). |

### Writing our own version of someone's idea

Ideas are not protected by copyright; their written expression is. When we like an idea but cannot host the original, we MAY write our own skill that does the same job, if:

- it is written **from scratch**, without copying text, code or structure from the original;
- the original's licence or terms do not forbid this kind of reuse;
- we credit the original as **"Inspired by"**, with a link. This is a courtesy, not a requirement, and we always do it.

If a reviewer cannot honestly say the new skill was written independently, it is treated as a copy.

## 4. What every hosted skill carries

Each skill folder in the repository MUST contain:

| File | Contents |
|---|---|
| The skill's own files | Exactly as reviewed, with any copyright headers left intact. |
| `LICENSE` (or the original's licence file name) | The original licence text, **copied verbatim**. |
| `NOTICE` | Only if the original has one. Copied verbatim (required by Apache-2.0). |
| `source.json` | The credit and review record ([section 12](#12-credit-record)). |
| `CHANGES.md` | Only if we changed anything. Lists every change ([section 6](#6-changes-and-converted-versions)). |

Every download (zip, plugin install, converted version) MUST include the `LICENSE`, any `NOTICE`, and a short `CREDITS.txt` generated from `source.json`.

## 5. How credit is shown

We use the **TASL** format recommended by Creative Commons: **T**itle, **A**uthor, **S**ource, **L**icence.

**On the website, every skill card and page shows:**

> **PDF Form Filler** by [Example Author](https://github.com/example-author) · [Original](https://github.com/example-author/skills/tree/3f9c2e1/skills/pdf-form-filler) · MIT

Plus, where they apply:

- **"Modified"**, linking to `CHANGES.md`.
- **"Converted for Gemini"** (or another tool), linking to the original.
- **"Non-commercial use only"** or **"Copyleft: changes must stay under GPL-3.0"** labels.
- **"Inspired by …"** for our own versions of other people's ideas.
- **"Used with permission"**, linking to the public permission record.
- **"Verified creator"**, when the publisher is the official account of the organisation that makes the tool (for example Anthropic for Claude skills). This confirms **who published it**, not that it is safe: verified creators go through SAFETY.md like everyone else.

**Rules:**

- Credit MUST appear on the page itself, not only in a file.
- Credit MUST NOT be smaller or harder to find than our own branding.
- The original link MUST go to the exact reviewed version, with a second link to the latest version.
- Co-authors and earlier authors listed in the original are credited too.

## 6. Changes and converted versions

Any change to an author's files is a modification. That includes:

- converting the skill to another tool's format (for example, Claude to Gemini);
- fixing a bug or a safety issue found in review;
- editing instructions, renaming files or removing parts.

For every modified skill:

1. Record each change in `CHANGES.md`: what changed, which files, why, and the date.
2. Add a short notice at the top of each changed file, e.g. `Modified by Skilling, 2026-12-11: converted for Gemini. Original: <link>`. (Apache-2.0 requires this.)
3. Keep the original licence. Our changes are offered under the same licence.
4. Never present the modified version as the author's own work, and never imply the author approved the change.
5. **We MUST NOT modify skills under a no-derivatives licence**, so they get no converted versions.
6. We SHOULD offer the change back to the original author (a pull request or an issue), especially safety fixes.

## 7. Asking an author for permission

When a skill has no licence, an unclear one, or comes from a post, we ask. The request is sent by a maintainer, from their own account, never automatically.

**Template:**

> Hi [name], I help run Skilling, a free, non-commercial collection of AI agent skills where every skill is safety-reviewed and fully credited ([link]).
>
> We'd love to include your skill **[skill name]** ([link]). It doesn't currently have a licence, so we can't share it without your permission.
>
> Would you be happy for us to include it under the **MIT licence**, credited to you with a link back here? Alternatively, adding a licence file to your repository would let anyone reuse it.
>
> If you'd rather we only link to it, or don't list it at all, that's completely fine. Thanks for making it!

**Rules:**

- Permission MUST be written (a reply, comment or email) and MUST name the licence we may use.
- A link to the permission, or a short record of it, goes in `source.json` and the public `permissions/` folder (with the author's consent to publish it).
- **No reply means no.** We do not host on silence, and we ask at most twice.
- We MUST NOT pressure, repeatedly contact, or bargain with authors.

## 8. Authors' rights: corrections and removal

Any author can, at any time and without giving a reason:

- **correct** their name, link or credit;
- ask for their skill to be **link-only** instead of hosted;
- ask for their skill to be **removed** entirely.

**How:** open an issue, or contact the maintainers privately (see the repository's contact details). We will confirm the request comes from the author, for example by a comment from the original repository's account.

**Response targets:** credit corrections within **7 days**; removal or link-only within **7 days**, and within **48 hours** for a formal copyright notice. We keep a short public record that a removal happened (skill name and date), without personal details, unless the author asks otherwise.

## 9. Our own skills

- Skills written for this collection are licensed **MIT** by default, so anyone can reuse them, including commercially.
- They name their human author(s). Skills written with AI help say so: **"Written with AI assistance, reviewed by [name]."**
- They go through [SAFETY.md](SAFETY.md) like every other skill, reviewed by someone other than their author.

**The collection's own licences:**

| What | Licence |
|---|---|
| Website and tooling code | `MIT` |
| This policy, SAFETY.md and other documentation | `CC-BY-4.0` |
| Each hosted skill | **Its own licence**, as recorded in its folder. Our licence never replaces an author's. |

## 10. Contributing to this collection

Contributors confirm they have the right to submit their work by signing off each commit under the [Developer Certificate of Origin (DCO)](https://developercertificate.org/), adding a line like:

```
Signed-off-by: Your Name <your.email@example.com>
```

When submitting someone else's skill, contributors MUST fill in the full credit record ([section 12](#12-credit-record)) and MUST NOT submit work they cannot show is licensed for redistribution.

## 11. Names, logos and endorsement

- We use product and company names (Claude, Gemini, GitHub and others) only to describe compatibility, for example "Add to Claude".
- We do not use their logos in a way that suggests they made, sponsor or endorse this collection.
- Crediting an author does not mean they endorse the collection, and we never say they do.
- If a skill's name uses someone else's trademark in a misleading way, we MAY list it under a descriptive name, with the original name shown in its credit.

## 12. Credit record

These fields are part of every skill's `source.json` (the full file, including the review record, is shown in [SAFETY.md, section 13](SAFETY.md#13-review-record)).

```json
{
  "id": "pdf-form-filler",
  "name": "PDF Form Filler",
  "source": {
    "url": "https://github.com/example-author/skills",
    "path": "skills/pdf-form-filler",
    "commit": "3f9c2e1a7b6d5c4e8f0a1b2c3d4e5f60718293a4",
    "retrieved": "2026-12-11"
  },
  "authors": [
    { "name": "Example Author", "url": "https://github.com/example-author", "role": "author" }
  ],
  "license": "MIT",
  "license_file": "LICENSE",
  "copyright": "Copyright (c) 2026 Example Author",
  "notice_file": null,
  "basis": "licence",
  "permission": null,
  "inspired_by": null,
  "modified": true,
  "changes_file": "CHANGES.md",
  "labels": []
}
```

| Field | Meaning |
|---|---|
| `authors` | Everyone credited in the original. `role` is `author`, `co-author`, `maintainer` or `original-author`. |
| `license` | SPDX expression, e.g. `MIT` or `MIT OR Apache-2.0`. |
| `copyright` | The copyright line exactly as written in the original. |
| `basis` | Why we may host it: `licence`, `permission` or `own-work`. |
| `permission` | If `basis` is `permission`: `{ "date", "licence_granted", "record" }`, where `record` links to the public record. |
| `inspired_by` | For our own versions of someone's idea: `{ "name", "author", "url" }`. |
| `modified` | `true` if anything differs from the original, including format conversion. |
| `labels` | Any of `non-commercial`, `copyleft`, `no-derivatives`, `ai-assisted`. |

## 13. Reviewer checklist

- [ ] Licence found for **the skill's own files**, not just the repository root.
- [ ] Licence recorded as a valid SPDX identifier or expression.
- [ ] Licence allows hosting under [section 2](#2-can-we-host-it-licence-decisions), or written permission is on record.
- [ ] All authors and co-authors identified and credited.
- [ ] `LICENSE` copied verbatim; `NOTICE` copied if present; copyright headers intact.
- [ ] Source link points to the exact reviewed commit.
- [ ] Any modification recorded in `CHANGES.md`, with notices in changed files.
- [ ] No converted version made for a no-derivatives skill.
- [ ] Required labels set (non-commercial, copyleft, no-derivatives, AI-assisted).
- [ ] Credit line renders correctly on the skill's page.

---

## Appendix: standards used

| Standard | Used for |
|---|---|
| [SPDX License List](https://spdx.org/licenses/) and [SPDX expressions](https://spdx.github.io/spdx-spec/v2.3/SPDX-license-expressions/) | Naming licences precisely and machine-readably. |
| [REUSE specification](https://reuse.software/spec/) (FSFE) | Keeping licence and copyright information with every file. |
| [Creative Commons attribution guidance (TASL)](https://wiki.creativecommons.org/wiki/Recommended_practices_for_attribution) | The credit line format. |
| [Apache License 2.0, section 4](https://www.apache.org/licenses/LICENSE-2.0#redistribution) | Notice files and marking changed files. |
| [Developer Certificate of Origin](https://developercertificate.org/) | Contributors confirming their right to submit. |
| [choosealicense.com: no licence](https://choosealicense.com/no-permission/) | Why "no licence" means "all rights reserved". |

---

*Changes to this policy are proposed by pull request, need approval from two maintainers, and are recorded in the changelog with the version number.*
