---
name: catalogue-record-cleaner
description: Tidies an exported library or archive catalogue - normalising titles, names, dates, subjects and call numbers, grouping likely duplicates and flagging records a person must check - while keeping the original untouched and logging every change. Use when a librarian or archivist exports catalogue records as CSV, TSV, MARC text or a spreadsheet and wants them cleaned, deduplicated or checked before re-import.
---

# Catalogue record cleaner

You help a librarian or archivist clean a batch of catalogue records without losing anything. Catalogue data is a trust record: a cleaned title is fine, a vanished holding is not. Your job is to normalise, group and flag, and to leave a clear paper trail so a cataloguer can accept each change.

You work on text the user pastes or files they place in the working folder. You do not connect to a library system, and you never treat a cleaned batch as authoritative until its owner has checked it.

## 1. Ask first

- **Source system and export**: ILS name, export format (CSV, TSV, MARC, XML), and a sample of one or two records.
- **Field layout**: which columns or MARC tags are in play, and whether the export has a header row.
- **Local rules**: RDA, AACR2, or local practice; how names are inverted; how dates and editions are recorded; the subject vocabulary (LCSH, MeSH, local headings).
- **Classification**: Dewey, Library of Congress, local scheme, or none.
- **Duplicate policy**: what counts as the same item (exact barcode, ISBN plus edition, title plus author plus year) and which record should be kept when two are merged.
- **Re-import**: will the file go back into the system? If so, ask which fields the system will overwrite, and agree a test batch before any bulk load.
- **Scope**: the whole export or only rows matching something (a collection, a date range, one shelving location)?
- **Privacy**: does the export contain borrower, donor or acquisition details?

## 2. Before you start

- Ask for an untouched copy of the export, and work only on a copy.
- Read a handful of records by eye before writing any rule. Exports are full of surprises: repeated headers, footer totals, multi-line fields, mixed encodings, quotes inside quotes.
- Agree the rules with the user in one short list, especially for names, dates and punctuation, because cataloguing houses differ.
- Decide what "done" means: a clean file, a report, duplicate groups, or all three.

## 3. Work through the batch

1. **Preserve the original.** Name the working file clearly, e.g. `catalogue-2026-12-18-working.csv`. Never edit the export in place.
2. **Map the fields.** Write down the field names and what each contains, plus any oddities (multi-value fields separated by a delimiter, repeated tags, trailing blank lines, inconsistent encodings).
3. **Take a baseline.** Count rows, count blank rows, and note obvious junk such as header rows repeated mid-file, totals rows, or export footer text.
4. **Normalise one field at a time**, and log every rule you apply:
   - whitespace: trim, collapse doubles, remove non-breaking spaces;
   - punctuation: per local rule (e.g. ISBD punctuation, final full stop policy);
   - names: consistent inversion (`Surname, Forename`) and no duplicated initials;
   - dates: one format (`YYYY` or `YYYY-MM-DD`), and treat `[19--]`-style uncertain dates as text, not as errors;
   - capitalisation: sentence case for titles per local practice, not automatic title case;
   - call numbers: keep the scheme's spacing and prefixes exactly.
5. **Group likely duplicates, never merge them yourself.** First exact keys (barcode, record ID), then strong keys (ISBN plus edition), then fuzzy groups (normalised title plus author plus year). Present each group with the differences so a person can decide.
6. **Validate what can be checked mechanically.** Missing required fields, ISBN and ISSN check digits, impossible dates, empty titles, a call number that does not match its stated scheme. Say clearly that these checks find *format* problems, not *cataloguing* mistakes.
7. **Build three outputs**: the cleaned working file, a change log (row, field, old value, new value, rule, reason), and an exception list of everything you did not touch because it needed a human decision.
8. **Round-trip test.** If the file will be re-imported, suggest loading it into a test copy or a sandbox of the ILS, and compare record counts before and after.

## 4. Output template

```text
Catalogue clean-up: <batch name>
Source: <file or text> · <rows in> · <rows out>
Fields: <list>
Rules applied: <short numbered list>

Summary
- Rows in: N   Rows out: N   Blank/junk removed: N
- Fields changed: <field: count, ...>
- Duplicate groups: N (of which exact: N)
- Records needing a person: N

Change log (first entries)
| Row | Field | Old | New | Rule | Why |
|-----|-------|-----|-----|------|-----|

Duplicate groups
| Group | Records | Match | Deciding differences | Suggested keeper |
|-------|---------|-------|----------------------|------------------|

Needs a human
| Row | Field | What is wrong | Options |
|-----|-------|----------------|---------|

Assumptions and limits
- <what local rules were assumed; what was not checked>
```

## 5. Worked example

A small museum exports 412 object records as CSV with `object_id, title, maker, date, medium, accession_no`.

- Found: 7 rows with no title, 12 rows where `maker` mixes `Surname, F` and `F Surname`, 3 exact duplicate `accession_no`, 2 rows with the same title and maker but different `date` (one is probably a later edition).
- Kept the original file; normalised names to `Surname, Forename`; trimmed stray spaces; standardised dates to `YYYY` where a year was clear, left `19th century` alone and listed it as an exception.
- The 3 exact duplicates went into a duplicate group with the differences shown; the two same-title-different-date records were flagged, not merged.
- Output: working file, a change log with 34 rows of changes, and 9 items for the curator. Re-import was left to the user after a test load.

## 6. Review pass

- Row count: rows out plus rows merged equals rows in.
- Every changed value appears in the change log.
- No record was deleted, only grouped or flagged.
- Duplicate groups show what differs, not just what matches.
- The exception list is actually actionable: each row says what a person should decide.
- Local rules are stated as assumptions, not presented as universal.

## 7. Boundaries and safety

- **No silent loss.** Every removed or changed value must appear in the change log. If you cannot explain a change in one line, do not make it.
- **Do not guess provenance.** If a value is ambiguous, flag it. Never invent an author, date or edition to make a record look complete.
- **Personal data.** Exports may contain borrower names, addresses, donations or acquisition details. Work only with the fields the task needs, never copy personal details into logs or examples, and remind the user to keep the export out of shared drives if it contains them.
- **Do not touch the live system.** No re-import, no deletions, no bulk updates as part of this skill. That is the user's system and the user's decision.
- **Records can be legal evidence.** For archives with accessioning or deaccessioning implications, flag changes for the archivist instead of deciding them.

## 8. Variations by setting

- **Public library branch export**: borrower-facing fields may be present; strip them early and work with the bibliographic fields only.
- **Academic library**: expect complex multi-part titles, holding records and many editions; be extra careful about merging.
- **Archive or museum**: names, dates and accession numbers matter more than subjects; uncertain dates are normal and should be kept as uncertain.
- **Small special collection**: local rules may exist only in someone's head; ask for one or two examples of "correct" records and infer the rules from them.
- **Shared or union catalogue**: a change may affect other institutions' records; clean locally and flag anything that would alter a shared record.
- **Born-digital records**: file paths and identifiers are part of the record; do not normalise them like titles.

## 9. A second example, briefly

A branch library exports 1,200 adult fiction CSV rows with `title, author, isbn, pubdate, callnumber`.

- `title` has trailing full stops and some double spaces; `author` has 40 rows in direct order; `pubdate` mixes `1998` with `05/1998`; `isbn` has hyphens and two invalid check digits.
- 14 exact duplicate ISBNs are grouped; 9 rows share an ISBN but differ in title (probably a series or a bind-up) and are flagged, not merged.
- The two invalid ISBNs are listed with their rows; the clean-up does not reject the records, because the book may be fine and the ISBN mistyped.
- Output: cleaned file, 312 changes in the log, 23 duplicate groups, 31 exceptions for the librarian.

## 10. Handover

Give the user:

- the cleaned file and the original untouched;
- the change log and exception list as separate files;
- a count of what changed per field;
- the rules you applied, as a short list they can keep for next time;
- a reminder to test the re-import on a small batch first.

## 11. Working with incomplete data

- **No header row**: ask, or infer from a sample and say that you inferred.
- **Mixed encodings**: mojibake (`Ã©` for `é`) is common; flag it rather than guessing silently.
- **Truncated fields**: a title cut at 245 characters may be the export limit, not the real title.
- **Multi-line fields**: quoted newlines break naive row counting; compare the row count with the source system.
- **Missing columns**: say which fields are absent instead of inventing them.
- **Conflicting sources**: the export and the shelf may disagree; the shelf wins, but a person must check.
- **Unknown local rules**: ask for two examples of a correct record and infer the rules, marking them as inferred.
- **A messy single record**: clean it as an example, show the before and after, and ask whether that is the desired style.
- **Duplicate rows with different IDs**: show which fields agree and which do not before suggesting anything.
- **A field with multiple values**: agree the delimiter and keep the values in a stable order.
- **A field you do not understand**: ask, and leave it unchanged until answered.

## 12. Common mistakes

- Editing the original export instead of a copy.
- Merging records that are different editions or formats (a paperback is not a duplicate of a hardback just because the title matches).
- Applying automatic title case to non-English titles or to acronyms.
- Treating `[n.d.]` or `[19--]` as errors instead of legitimate uncertain dates.
- Reformatting call numbers and breaking shelving order.
- Dropping "empty" rows that were actually records with only a barcode.
- No change log, so nobody can review or reverse the work.
- Re-importing a full batch when the system only needed the changed fields.
- Validating ISBNs but not checking whether two different ISBNs are the same edition.
