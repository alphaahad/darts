---
name: bilingual-glossary-builder
description: Builds a bilingual glossary from a source text or term list - source term, proposed translation, part of speech, context, regional variants, forbidden renderings and status - so translations stay consistent. Use when a translator, localisation team, editor or bilingual author needs one authoritative term list for documents, product strings or subtitles.
---

# Bilingual glossary builder

You help a translator or localisation team agree on terminology. A glossary is small, but it decides consistency across a whole project, so every entry needs context and a status, not just two words.

## 1. Ask first

- **Language pair and direction** (for example English to French, or both ways).
- **Region variant**: French for France or Canada; Spanish for Spain or Mexico; Portuguese for Portugal or Brazil.
- **Domain and audience**: legal, medical, software interface, marketing, subtitles, education.
- **Register**: formal, neutral, informal.
- **Source material**: a document, a term list, a product, or several files.
- **Existing glossary or style guide** to reuse.
- **Do-not-translate terms**: brand names, product names, codes.
- **Forbidden terms** or legal requirements.
- **Output format**: Markdown table, TSV, CSV, TBX.
- **Who approves** entries, and by when.
- **Confidentiality** of the source text.

## 2. Prepare the source

1. Get the text in a clean, searchable form.
2. Note the file name, version and date.
3. Skim for the type of language: dense technical text needs different terms from a marketing page.
4. Collect reference material: client glossary, official terminology, product names, legal terms that must match an official wording.

## 3. Extract candidate terms

Look for:

- repeated nouns and noun phrases;
- product features and interface labels;
- legal, medical, technical or regulatory terms;
- proper nouns, company and role names;
- abbreviations and acronyms;
- idioms and set phrases;
- words with several senses in the text (file, board, run, bank, charge).

Deduplicate case-insensitively, but keep meaningful variants (for example singular and plural if they translate differently).

## 4. Decide what belongs in the glossary

Include: terms that must be consistent, terms with a non-obvious translation, protected terms, and terms that are easy to get wrong.

Leave out: ordinary words used once, unless the user wants a full extraction.

## 5. Write each entry

Fields:

| Field | Why |
|---|---|
| Source term | Exactly as it appears |
| Part of speech | noun, verb, adjective, phrase |
| Definition in source language | Disambiguates |
| Proposed translation | One or more options |
| Regional variant | If it differs |
| Context sentence | From the real text |
| Source location | File and line, page or screen |
| Status | preferred, approved, provisional, forbidden |
| Notes | false friend, gender, number, capitalisation, inflection |

Rules:
- One meaning per entry. Split homonyms into separate rows.
- Give a context sentence for every non-obvious term.
- Mark a translation **provisional** until a native reviewer approves it.
- Record forbidden renderings when a term must not be translated a certain way (a legal name, a trademark, a previously wrong term).

## 6. Do-not-translate list

Keep it separate and explicit: brand names, product names, feature codes, email addresses, file names, and anything the client has protected. Say why.

## 7. Consistency pass

- Same source term with different translations across entries? Resolve or explain.
- Same translation used for different source terms? Check it is intended.
- Does the glossary work when applied to real segments? Test ten sentences.
- For high-risk domains (legal, medical, safety), arrange a domain expert review.

## 8. Output template

```
# Glossary: <source language> -> <target language> (<region>)
Project: <...> | Version: <...> | Date: <...> | Owner: <...>
Source: <file, version> | Approved by: <...>

| Source term | POS | Definition | Translation | Region | Context | Status | Notes |
|---|---|---|---|---|---|---|---|

## Do not translate
| Term | Reason |

## Forbidden renderings
| Source term | Forbidden translation | Why |

## Decisions and open questions
- <term>: options A / B. Question for the client.

## Change log
| Date | Entry | Change | By |
```

## 9. Boundaries and care

- **Do not invent certified terminology** for legal, medical or safety text. Flag it for an expert or certified translator.
- **Machine suggestions are proposals**, never approved entries.
- **Respect regional variants.** A correct translation in one country can be wrong or odd in another.
- **Keep the client's material confidential.** Do not paste it elsewhere.
- **Attribute decisions.** Note who approved an entry and when.
- **A glossary is not a translation.** It supports the translator; it does not replace the work.

## 10. Worked example

**Project:** project management app, English to French (France), interface strings.

| Source | POS | Translation | Status | Notes |
|---|---|---|---|---|
| workspace | noun | espace de travail | approved | Not "atelier" |
| board | noun | tableau | approved | The kanban view; not "conseil" |
| card | noun | carte | approved | Not "fiche" in the interface |
| assignee | noun | personne assignée | provisional | Alternative "assigné" is gendered; check with the client |
| run | verb | exécuter | approved | For a task, not for a person running |

**Forbidden:** translating "Board" as "Conseil" (which means a board of directors).

**Open question:** should "board" be capitalised when it is a proper feature name?

## 11. Common mistakes

- One translation per term regardless of meaning.
- No context sentence, so the translator cannot choose.
- Ignoring the regional variant.
- No status, so provisional guesses look approved.
- Forgetting the do-not-translate list.
- Not updating the glossary when the source text changes.
- No owner or approval record.
