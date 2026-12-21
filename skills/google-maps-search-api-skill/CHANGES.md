# Changes

## 2026-12-21

- **scripts/google_maps_search_api.py** - the polling loop `break`s on `finished` and then fell straight into the "timed out" error and `return None`, so the result-fetch block was unreachable and the script never returned data. Moved the timeout message into a `while ... else:` clause so a finished task proceeds to fetch its results. Added a modification notice at the top of the file.
  Why: SAFETY.md §10 step 5 - a skill that does not do its job is not listed; minimal functional fix, no behaviour added.

The original skill is MIT-licensed; these changes are offered under the same licence.
Original: https://github.com/browser-act/skills/tree/593316aa0f8ccd88bdf745c92b24a50641701973/solutions/lead-generation/google-maps-search-api-skill
