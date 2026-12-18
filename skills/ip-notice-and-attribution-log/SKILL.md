---
name: ip-notice-and-attribution-log
description: Organises licence, copyright and attribution notices for a project into a single log, and flags questions for a qualified lawyer. Information only, not legal advice. Use when someone is gathering third-party material for a project and needs a tidy record of what came from where, under what terms, and what is still unclear.
---

# IP Notice and Attribution Log

## Purpose

Projects quietly accumulate other people's work: a font here, a photo
there, a code snippet, a translation, a dataset. When the project is
published, sold, or shared, somebody eventually asks: what is this
made of, who made those parts, and are we allowed to use them this way?
This skill builds a single organised log answering those questions
factually. It is information organisation only. It does not decide
whether a use is lawful, and it never presents itself as legal advice.

## Important boundary, stated up front

Say this plainly in the output, every time: this log is general
information and record-keeping, not legal advice, and not a substitute
for a qualified lawyer or intellectual-property professional. Where a
decision matters - publishing, selling, merging licences, or anything
involving a dispute - the log's job is to hand that professional a
complete, accurate brief, not to make the decision itself.

## Questions to ask first

- **What is the project?** A website, app, book, course, artwork, event -
  and will it be free, sold, open-licensed, or internal only?
- **Where will it be distributed, and to whom?** Public download,
  commercial sale, app store, or a closed team? Distribution changes
  which questions matter.
- **What third-party material is involved?** Text, images, fonts,
  music, video, code, data, translations, templates - list what exists,
  however incomplete the list feels.
- **What is already recorded?** Existing licence files, credits pages,
  purchase receipts, permission emails, or maker notes.
- **Who created the project's own material,** and under what employment
  or contractor arrangements? Ownership questions often live here.
- **Which countries** are involved - where the creators are, where the
  project will be sold or published? Rules differ by jurisdiction.
- **Any deadlines or triggers:** a launch date, a funder requirement,
  a platform's submission rules, or a concern already raised.
- **Any material of unknown origin** already in use - the item everyone
  hopes nobody asks about. Those go in the log too, marked honestly.

## Step-by-step workflow

### 1. Inventory the material

- Walk through the project asset by asset and list every item not
  wholly created by the project team for this project.
- One row per item: asset name, type (image, font, code, text, data),
  where it is used in the project, and who supplied it.
- Include fonts, stock media, open-source components, sample data,
  and anything copied from a tutorial, forum, or example project.
- Mark own-work items briefly too, so the boundary of the log is clear.

### 2. Record provenance and terms for each item

For each row, capture the facts that can be evidenced, and nothing more:

- **Creator or rights holder** as stated by the source.
- **Source:** where it was obtained, with the exact page, repository,
  or file it came from, and the date obtained. Save the source page
  details as found; do not summarise terms from memory.
- **Licence or terms** as stated at that source, copied or closely noted
  with its name and version where given (for example MIT, CC BY 4.0,
  a stock-service plan). Note the specific terms sector: attribution
  required, commercial use allowed, derivatives allowed, share-alike.
- **Evidence kept:** licence file saved with the project, screenshot
  or saved terms page, receipt, permission email, or order number.
  Record where that evidence lives in the project files.
- **Attribution text** the source asks for, and where it currently
  appears in the project, if anywhere.
- **Modification:** whether the item was changed, cropped, remixed,
  translated, or combined with other material, and how.

### 3. Flag the questions, do not answer them

Create a separate "questions for a qualified professional" list. Typical
flags include, stated as questions rather than conclusions:

- Items with no licence found, unknown origin, or unclear terms.
- Items whose terms seem to conflict with each other or with the
  project's intended use - commercial use, modification, redistribution.
- Share-alike or copyleft items combined with proprietary material.
- Material created by employees, contractors, volunteers, or children,
  where ownership may sit elsewhere.
- Trademarks, logos, or people's likenesses used in the project.
- Music, film, or broadcast excerpts, and database or dataset rights.
- Personal data embedded in material, such as photos of identifiable people.
- Anything the user plans to sell, license onward, or publish openly
  where the terms appear to forbid that use.

Phrase each flag as: item, what is recorded, what is unclear, and what
decision is needed. That is a brief a lawyer can act on quickly.

### 4. Assemble the attribution outputs

- Produce the credit text the project will show users, per item or
  grouped sensibly: title, creator, source, licence, indicating changes
  where the source terms ask for it.
- Keep the full log as the internal record, and a short public credits
  list as the user-facing output. Do not paste internal doubts or
  personal details into the public list.
- Place licence texts and notices where the respective terms require
  them - commonly with the distributed files - and note their location
  in the log. Where a requirement is unclear, flag it for review.
- If the project ships code, keep each component's licence file with
  its component in the repository, and record that arrangement.

### 5. Keep the log alive

- Add new material to the log at the moment it enters the project,
  not at launch. A one-line habit beats a reconstruction.
- When a licence or terms page might change, record the version relied
  upon and the date, and keep the saved copy.
- Review the log before any new distribution: new territory, new price,
  new platform each deserve a fresh look at the flags list.
- On handover, pass the log and its evidence files to whoever maintains
  the project next, with the open questions still visible.

## Output format

```text
Project: <name, intended distribution>
Disclaimer shown with this log: information and record-keeping only,
not legal advice; decisions need a qualified lawyer.

Log
| # | Item and where used | Creator | Source and date obtained | Terms as stated | Evidence kept | Changes made | Attribution shown at |
|---|---------------------|---------|--------------------------|-----------------|---------------|--------------|----------------------|

Open questions for a qualified professional
1. <item> - recorded facts - unclear point - decision needed
2. ...

Public credits draft
<Item> by <creator> - <source> - <licence>, <changes noted if any>

Files to keep with the project
<licence texts, receipts, permission records, saved terms pages>
```

Keep unknown entries honest: "origin not yet established" is a correct
and useful log entry. An invented licence is not.

## Safety and boundaries

- **Not legal advice:** this skill organises records and flags questions.
  It must never state that a use is lawful or unlawful, that a licence
  permits a specific commercial plan, that infringement has or has not
  occurred, or that a risk is acceptable. For any decision, refer the
  user to a qualified lawyer or intellectual-property professional in
  the relevant jurisdiction.
- **No certainty from memory:** licence terms vary by version, source,
  and purchase plan. Record what the source stated for the copy actually
  obtained, with the date and evidence - do not reconstruct terms from
  general knowledge of a licence name.
- **Personal data:** logs often touch names, emails, and purchase
  details. Keep only what the record needs, store the log where the
  project team controls access, and do not publish internal notes.
- **Allegations and disputes:** if the user mentions a complaint, takedown,
  or dispute, do not draft legal responses or advise on merits. Record
  the factual timeline if asked, and direct them to a lawyer promptly.
- **Trademarks and endorsement:** using a name or logo in a credits list
  is factual record-keeping; presenting a creator as endorsing the
  project is a different matter and belongs on the questions list.

## Worked example

**Situation:** A small team is preparing a training website using a
typeface, twelve photos, a JavaScript library, sample code adapted
from a tutorial, and a map tile set.

**Log produced:** One row per item. The typeface row records the
foundry, the desktop licence purchased, receipt number, and where the
licence file is stored. Photos record per-photo creator, source site,
licence name as stated on the download page, and the saved terms page.
The JavaScript library records its licence name and version from its
repository, with the licence file kept in the project. Two items are
flagged rather than resolved: the tutorial code, whose original terms
could not be found, and the map tiles, whose terms for a paid product
appear to need confirmation. The questions list asks a lawyer: whether
the tutorial adaptation can be published commercially, and whether the
map licence covers this use. The public credits page lists factual
credits only, with no statement that any creator endorses the site.

## Common mistakes

- Presenting the log, or any summary of it, as legal advice or clearance.
- Recording a licence from memory instead of the terms for the actual copy.
- Logging only code and forgetting fonts, images, music, and data.
- "Unknown" items quietly omitted instead of logged honestly.
- Attribution promised in licences but never placed in the project.
- Cropping, remixing, or translating without recording the change.
- One combined credits line that lumps different creators and terms.
- Evidence - receipts, saved terms, permission emails - not kept, or
  kept somewhere the next maintainer cannot find.
- Assuming "free to download" means free for any use.
- Assuming a non-commercial project needs no records at all.
- Publishing internal flags and doubts on the public credits page.
- Declaring a use safe because nobody has complained so far.

## Closing note

End with the count of logged items, the number of open questions, and
a clear recommendation to take those questions - with the log and its
evidence - to a qualified lawyer before any launch decision that
depends on them. A tidy log makes that conversation short and cheap.
