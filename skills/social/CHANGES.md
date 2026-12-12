# Changes from the original

**Skill:** `social`
**Original:** https://github.com/coreyhaines31/marketingskills/tree/64d38bd2457a813a7c8db1f2f7d0a0cd87bdecb1/skills/social @ `64d38bd2457a813a7c8db1f2f7d0a0cd87bdecb1`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `references/listening.md` | Fetches limited to the named services (Reddit, HN Algolia, Bluesky public API, YouTube feeds); removed the generic "any blog feed" recipe (open-ended network): the user pastes other feeds | SAFETY.md R12 | not yet |
| 2026-12-12 | `references/listening.md` | The Homebrew/apt installs of `jq` and `libxml2-utils` became user prerequisites; the agent does not install them | SAFETY.md R11 | not yet |
| 2026-12-12 | `references/listening.md`, `references/listening-sources-template.md`, `references/chinese-platforms.md`, `SKILL.md` | The user's logged-in browser (LinkedIn, X, Chinese platforms) is used only when the user explicitly asks, each time; the default is posts the user pastes | SAFETY.md R13 (browser session), R3/R21 spirit; account-risk warning in the skill itself | not yet |
| 2026-12-12 | `references/reverse-engineering.md` | Removed the advice to use Apify LinkedIn/Twitter scrapers and Phantom Buster, which contradicted the skill's own warning that LinkedIn's terms prohibit automated access; replaced with exports, official APIs and manual collection | SAFETY.md R19 (internal contradiction), R20 | not yet |
| 2026-12-12 | `references/listening.md` | Removed links to files outside the skill folder (`../../../tools/REGISTRY.md`, `../../../tools/integrations/mentiondrop.md`) | SAFETY.md R9 | not yet |
| 2026-12-12 | `SKILL.md` | Scheduling through a connected tool: the user approves each post before it is scheduled | SAFETY.md R21 | not yet |
| 2026-12-12 | `LICENSE` | Added: copied verbatim from the repository root at the pinned commit (the skill folder had none) | CREDITS.md (licence must travel with the files) | not yet |
| 2026-12-12 | `SKILL.md`, `references/short-form-video.md` | Removed the "Check the tools registry" sentence (an unpinned, mutable file on an undeclared domain) and the dangling `tools/REGISTRY.md` reference | SAFETY.md R4, R12 | not yet |
| 2026-12-12 | `references/platforms.md` | The influencer-marketing link is now plain text (it was an unpinned link to another skill) | SAFETY.md R4 | not yet |
| 2026-12-12 | `SKILL.md`, `references/platforms.md` | Unsourced statistics replaced ("Captions increase watch time by 25-40%" and "Reels get 2x reach of static posts"); best-time lists marked as rough starting points to test | Honesty (unsourced claims) | not yet |
| 2026-12-12 | `references/reverse-engineering.md`, `references/post-templates.md` | Added a line that SKILL.md's "No AI Tells" rules override the examples here (broetry, engagement bait and manufactured-vulnerability examples) | The skill contradicted its own rules | not yet |
| 2026-12-12 | `references/reverse-engineering.md` | Step "SCRAPE" renamed "COLLECT"; "500-1000+ posts" replaced by a sample the user collects or exports; the checklist item matches; the "$50K" hook example is labelled hypothetical | Conflicted with the skill's own no-scraping rule; honesty | not yet |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```
