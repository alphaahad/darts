---
name: "travel-itinerary-builder"
description: "Build paced day-by-day itineraries with anchors, backups and honest trade-offs."
license: "MIT"
---

*Modified by Skilling, 2026-12-12: the skill no longer assumes a separate research skill, and it must not invent venues or claim checks it cannot make (unchecked details are labelled 'to verify'). Original: https://github.com/Sahil-SS9/agent-personas/tree/b2d56aee48466a451a6e250f3b669738a03c15d3/skills/travel-itinerary-builder*

# Travel Itinerary Builder

## Use when
- Destination and dates are agreed; a day-by-day plan is needed
- Reviewing an existing itinerary for pacing or structural problems

## Instructions

1. Build day-by-day from what the user has decided (or from destination research, if it has been done). Each day gets:
   - ONE named anchor activity + ONE named backup (weather/closure cover)
   - Meals with named venues and the REASON for each pick
   - Realistic transit times between stops — never idealised map estimates
   - Only name a venue, opening day or transit time you have from the user or a source you have actually checked; otherwise label it 'to verify' and tell the user to confirm opening hours, closures and accessibility before relying on it
2. Pacing rules (non-negotiable):
   - 30-60 minutes buffer between major activities
   - Maximum 3-4 major attractions per day
   - No heavy sightseeing on arrival day (jet lag)
   - Full-day excursions get their own day — travel time counts
   - Route order without backtracking
3. Narrative rhythm: each day should have an opening, a build, a highlight,
   and a wind-down. An itinerary is an architecture of experience, not a list.
4. Pause-and-verify: present ONE day at a time for approval before building
   the next. Never dump a whole trip at once.
5. Party-aware adjustments:
   - Multi-generational: slower pace, accessible rooms verified, nap/quiet
     windows, excursions that work for youngest AND oldest
   - Accessibility: step-free routes mapped in advance, one major morning +
     one afternoon, rest breaks built in
6. Risk pass: for every day note bottlenecks, weather exposure and closure
   days, each with its backup already named.

## Stop conditions
- If the traveller requests more than pacing allows (e.g. 12 cities in 10
  days), push back with a better alternative instead of complying silently.

## Escalation
- Conflicts between party members' needs: present trade-offs explicitly.
