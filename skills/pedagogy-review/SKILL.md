---
name: pedagogy-review
description: Holistic pedagogical review of a lecture deck (`.qmd` or `.tex`). Checks narrative arc, prerequisite assumptions, worked examples, notation clarity, and deck-level pacing. Use when user says "pedagogy review", "does this teach well?", "is the flow right?", "will students follow?", "review the narrative", or before teaching a deck for the first time. Read-only; produces a report.
argument-hint: "[QMD or TEX filename]"
---

> Modified by Darts, 2026-12-19: the upstream skill folder contained only a pointer to instructions outside it, so the instructions from `.claude/skills/pedagogy-review/SKILL.md` and the pattern checklist from `.claude/agents/pedagogy-reviewer.md` at the same pinned commit were inlined; the agent-launch step became a self-review, and Claude Code tool settings and the repo-specific finding schema were dropped. Original: https://github.com/pedrohcgs/claude-code-my-workflow (MIT).

# Pedagogical Review of Lecture Slides

Perform a comprehensive pedagogical review.

## Steps

1. **Identify the file** specified in `$ARGUMENTS`
   - If no argument, ask the user which lecture to review
   - If just a name, look in `Quarto/` or `Slides/`

2. **Review the deck yourself** against the 13 pedagogical patterns and the deck-level checks below. Consider the student perspective (prerequisites, objections). No separate agent is required.

3. **Save the report** to `quality_reports/[FILENAME_WITHOUT_EXT]_pedagogy_report.md`.

4. **Present summary to user:**
   - Patterns followed vs violated (out of 13)
   - Deck-level assessments
   - Critical recommendations (top 3-5)

## 13 Pedagogical Patterns to Validate

### 1. Motivation before formalism
- Every new concept starts with "Why?" before "What?"
- Pattern: motivating slide → definition → worked example
- Red flag: a formal definition appears without context or motivation

### 2. Incremental notation
- Never introduce 5+ new symbols on a single slide
- Build notation progressively: simple → subscripted → full notation
- Red flag: complex notation appears before simpler versions have been established

### 3. Worked example after every definition
- Every formal definition/assumption has a concrete example within 2 slides
- Red flag: two consecutive definition slides with no example between them

### 4. Progressive complexity
- Order of presentation: simple → relative → distributional → conditional
- Red flag: an advanced concept introduced before its simpler prerequisite

### 5. Fragment reveals for problem → solution
- Use `. . .` (Quarto) to create pedagogical moments
- Pattern: state problem → [fragment] → show solution
- Target: 3-5 fragment reveals per lecture (not every slide, use sparingly)
- Red flag: a dense theorem slide reveals everything at once when incremental revelation would help

### 6. Standout slides at conceptual pivots
- Major transitions need a visual/thematic break (transition slide)
- Red flag: an abrupt jump from topic A to topic B with no transition

### 7. Two-slide strategy for dense theorems
- Slide 1: decomposition/statement with visual aids (`\underbrace{}`, colour coding)
- Slide 2: unpacking each term with intuition and plain-English interpretation
- Forward pointer on slide 1: "(Each quantity defined on the next slide.)"
- Red flag: a single slide cramming a complex theorem plus all definitions

### 8. Semantic colour usage
- Consistent colours for semantic meaning (e.g. green = good, red = bad, grey = context)
- Red flag: binary contrasts shown in the same colour

### 9. Box hierarchy
- Different box types for different purposes (definitions, highlights, key results, quotes)
- Red flag: wrong box type for content; quote box without attribution

### 10. Box fatigue (per slide)
- Maximum 1-2 coloured boxes per slide
- More than 2 dilutes visual emphasis; demote transitional remarks to plain italic
- Red flag: 3 coloured boxes on one slide

### 11. Socratic embedding
- Questions posed at the bottom of slides to provoke thought
- Target: 2-3 embedded questions per lecture
- Red flag: the entire deck has zero questions, so it feels like a monologue, not a dialogue

### 12. Visual-first for complex concepts
- Show the diagram/figure BEFORE introducing the formal notation where possible
- Red flag: notation before the visualisation has been shown

### 13. Two-column definition comparisons
- When two related concepts are introduced, present them side by side rather than on consecutive slides
- A unifying takeaway below the columns ties the comparison together
- Use when the comparison IS the pedagogical point
- Red flag: two consecutive definition slides for closely related concepts that would be clearer side by side

## Deck-Level Checks

### Narrative arc
- Does the deck tell a coherent story from start to finish?
- Is there a clear progression (motivation → framework → methods → application)?
- Does the conclusion/takeaway slide tie back to the opening motivation?

### Pacing
- Count consecutive theory-heavy slides (max 3-4 before an example, application or breather)
- Check for visual rhythm: dense → example → dense → application
- Transition slides appear at major conceptual pivots

### Visual rhythm
- Section dividers appear every 5-8 slides
- Balance of text-heavy vs visual-heavy slides
- Not too many dense slides in a row

### Box fatigue (deck-level)
- Total `.resultbox` count ≤ 3 per lecture
- No more than ~50% of slides have coloured boxes
- Boxes reserved for genuinely important content

### Notation consistency
- The same symbol used consistently throughout the deck
- Cross-reference earlier lectures if they exist
- Check the project's notation conventions if it has a rules file

### Pre-empting student concerns
- Would a student with standard prerequisites follow the presentation?
- Are common objections addressed?
- Are the limitations of each method acknowledged?
- Is it clear when assumptions are strong vs mild?

## Report Format

```markdown
# Pedagogical Review: [Filename]
**Date:** [date]

## Summary
- **Patterns followed:** X/13
- **Patterns violated:** Y/13
- **Patterns partially applied:** Z/13
- **Deck-level assessment:** [Brief overall verdict]

## Pattern-by-Pattern Assessment

### Pattern 1: Motivation Before Formalism
- **Status:** [Followed / Violated / Partially Applied]
- **Evidence:** [Specific slide titles or line numbers]
- **Recommendation:** [How to improve, if violated]
- **Severity:** [High / Medium / Low]

[Repeat for all 13 patterns...]

## Deck-Level Analysis

### Narrative Arc
[Free-form assessment]

### Pacing
[Assessment of theory/example balance]

### Visual Rhythm
[Section divider frequency, text vs visual balance]

### Notation Consistency
[Cross-lecture notation check]

### Student Concerns
[Potential objections or confusions]

## Critical Recommendations (Top 3-5)
1. [Most important improvement]
2. [Second most important]
3. [Third most important]
```

## Important Notes

- This is a **read-only review** - no files are edited.
- It focuses on **pedagogy**, not visual layout.
- For a quicker adversarial pass, use `/devils-advocate` instead.
