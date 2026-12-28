# Batch 013

**240 original-author candidates reviewed on 2026-12-28. 176 standalone Class A skills are approved and live after human maintainer sign-off (129 clean unmodified, 47 modified with `CHANGES.md`); 37 Class B/C candidates were deferred; 27 were dropped or rejected.**

Every file across all 240 candidates was downloaded at its exact pinned 40-hex commit into a scratch directory outside the repo, scanned with `python -I scripts/scan_skill.py`, and read in full on the primary high-reasoning model against `SAFETY.md v1.2` (`R1–R24`) and `CREDITS.md`.

## Summary

- Candidates reviewed: 240
- Approved (`approved`, Risk Class A, signed off by `@alphaahad`): 176 (129 unmodified, 47 modified with `CHANGES.md`)
- Deferred (Class B/C, kept out of this Class A batch): 37
- Dropped / rejected: 27 (including `fable-safe-prompt` rejected under R3/R20 — see `reviews/rejected/fable-safe-prompt.md`, and `k-dense-ai-scvi-tools` dropped under R22 for licence header ambiguity)
- Primary markets covered by prepared skills: product 94, marketing 27, engineering 22, design 9, business 7, media 7, data 5, everyday 3, legal 1, sales 1
- Projected approved total after human sign-off: 2,838 + 176 = **3,014**

## Candidates

| # | Id | Source | Licence | Class | Role | Modified | Note |
|---|---|---|---|---|---|---|---|
| 1 | `4x4` | davidondrej/skills / `skills/4x4` | MIT | A | `product/pm` | N | approved (2026-12-28) |
| 2 | `account-handover` | PostHog/skills / `skills/team/product-led-sales/account-handover` | MIT | C | - | - | deferred Class C (Class C: requires live authenticated Vitally MCP tools (vitally:find_account_by_name, get_account_full, get_account_user) |
| 3 | `adr-verbatim` | davidondrej/skills / `skills/adr-verbatim` | MIT | A | `engineering/architecture` | N | approved (2026-12-28) |
| 4 | `advising-pydantic-ai-repos` | pydantic/skills / `plugins/ai/skills/advising-pydantic-ai-repos` | MIT | C | - | - | deferred Class C (Class C: instructs running authenticated `gh` CLI issue/PR/GraphQL searches, `git fetch --unshallow`, installing package) |
| 5 | `aesthetic-usability` | owl-listener/designer-skills / `ui-design/skills/aesthetic-usability` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 6 | `affinity-diagram` | owl-listener/designer-skills / `design-research/skills/affinity-diagram` | MIT | A | `product/research` | N | approved (2026-12-28) |
| 7 | `album-art-director` | bitwize-music-studio/claude-ai-music-skills / `skills/album-art-director` | CC0-1.0 | C | - | - | deferred Class C (Class C: relies on live MCP servers (bitwize-music-mcp and mcp__suno__*) and Codex CLI to generate and download images u) |
| 8 | `album-conceptualizer` | bitwize-music-studio/claude-ai-music-skills / `skills/album-conceptualizer` | CC0-1.0 | A | `design/music-audio` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 9 | `album-ideas` | bitwize-music-studio/claude-ai-music-skills / `skills/album-ideas` | CC0-1.0 | B | - | - | deferred Class B (Class B: relies on unbundled local MCP server bitwize-music-mcp (get_config, get_ideas, find_album), /bitwize-music:* pl) |
| 10 | `analyze-feature-requests` | phuryn/pm-skills / `pm-product-discovery/skills/analyze-feature-requests` | MIT | A | `product/pm` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 11 | `ansoff-matrix` | phuryn/pm-skills / `pm-product-strategy/skills/ansoff-matrix` | MIT | A | `business/strategy` | N | approved (2026-12-28) |
| 12 | `anthropics-code-review` | anthropics/knowledge-work-plugins / `engineering/skills/code-review` | Apache-2.0 | A | `engineering/code-review` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 13 | `anthropics-incident-response` | anthropics/knowledge-work-plugins / `engineering/skills/incident-response` | Apache-2.0 | A | `engineering/devops` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 14 | `anthropics-tech-debt` | anthropics/knowledge-work-plugins / `engineering/skills/tech-debt` | Apache-2.0 | A | `engineering/eng-management` | N | approved (2026-12-28) |
| 15 | `ask-then-build` | davidondrej/skills / `skills/ask-then-build` | MIT | A | `engineering/fullstack` | N | approved (2026-12-28) |
| 16 | `auditing-skills` | dbt-labs/dbt-agent-skills / `.claude/skills/auditing-skills` | Apache-2.0 | - | - | - | dropped (Tightly coupled to dbt-labs/dbt-agent-skills internal repo harness (metadata) |
| 17 | `azure-verified-modules` | hashicorp/agent-skills / `plugins/terraform/skills/azure-verified-modules` | MPL-2.0 | A | `engineering/devops` | N | approved (2026-12-28) |
| 18 | `beachhead-segment` | phuryn/pm-skills / `pm-go-to-market/skills/beachhead-segment` | MIT | A | `marketing/product-marketing` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 19 | `before-building` | davidondrej/skills / `skills/before-building` | MIT | - | - | - | dropped (Stub skill under 20 lines (13 lines total, 6 lines of body text) offering no substantive methodology or standalone value) |
| 20 | `behavioural-analytics` | owl-listener/designer-skills / `design-research/skills/behavioural-analytics` | MIT | A | `product/research` | N | approved (2026-12-28) |
| 21 | `better-prompt` | davidondrej/skills / `skills/better-prompt` | MIT | - | - | - | dropped (8-line stub (single-sentence body) lacking structured workflow or standalone skill substance) |
| 22 | `big-fish-lead` | PostHog/skills / `skills/team/new-business-sales/big-fish-lead` | MIT | C | - | - | deferred Class C (Class C skill requiring live Vitally MCP and Gmail MCP connectors with account credentials plus mandatory web_fetch URL ) |
| 23 | `bitwize-music-studio-resume` | bitwize-music-studio/claude-ai-music-skills / `skills/resume` | CC0-1.0 | - | - | - | dropped (Tightly coupled to the bitwize-music-studio private plugin harness (requires bitwize-music-mcp write tools update_sessio) |
| 24 | `bitwize-music-studio-setup` | bitwize-music-studio/claude-ai-music-skills / `skills/setup` | CC0-1.0 | - | - | - | dropped (Unfixable R9/R11/R14/R15 and tightly coupled to external bitwize-music plugin: references missing ) |
| 25 | `brainstorm-experiments-new` | phuryn/pm-skills / `pm-product-discovery/skills/brainstorm-experiments-new` | MIT | A | `product/pm` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 26 | `business-design` | owl-listener/designer-skills / `ux-strategy/skills/business-design` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 27 | `business-model` | phuryn/pm-skills / `pm-product-strategy/skills/business-model` | MIT | A | `business/strategy` | N | approved (2026-12-28) |
| 28 | `card-sort-analysis` | owl-listener/designer-skills / `design-research/skills/card-sort-analysis` | MIT | A | `product/research` | N | approved (2026-12-28) |
| 29 | `case-study` | owl-listener/designer-skills / `designer-toolkit/skills/case-study` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 30 | `choosing-a-workflow` | jetbrains/thinkrail / `packages/pi-thinkrail-workflow/skills/choosing-a-workflow` | Apache-2.0 | - | - | - | dropped (Broken router tightly coupled to `jetbrains/thinkrail`'s private workflow skill family (`setting-up-a-project`, `shippin) |
| 31 | `click-test-plan` | owl-listener/designer-skills / `prototyping-testing/skills/click-test-plan` | MIT | A | `product/research` | N | approved (2026-12-28) |
| 32 | `color-system` | owl-listener/designer-skills / `ui-design/skills/color-system` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 33 | `competitive-battlecard` | phuryn/pm-skills / `pm-go-to-market/skills/competitive-battlecard` | MIT | A | `marketing/product-marketing` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 34 | `competitor-analysis` | phuryn/pm-skills / `pm-market-research/skills/competitor-analysis` | MIT | A | `product/pm` | N | approved (2026-12-28) |
| 35 | `compose-outreach` | anthropics/knowledge-work-plugins / `partner-built/common-room/skills/compose-outreach` | Apache-2.0 | C | - | - | deferred Class C (Class C: requires live Common Room SaaS/MCP connectors (commonroom_create_object, commonroom_list_action_destinations, c) |
| 36 | `concept-selection` | owl-listener/designer-skills / `prototyping-testing/skills/concept-selection` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 37 | `contact-research` | anthropics/knowledge-work-plugins / `partner-built/common-room/skills/contact-research` | Apache-2.0 | C | - | - | deferred Class C (Class C: requires live Common Room SaaS/MCP connectors (commonroom_list_objects, commonroom_get_catalog, commonroom_crea) |
| 38 | `content-idea-generator` | brianrwagner/ai-marketing-skills / `content-idea-generator` | MIT | A | `marketing/content` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 39 | `conversational-ux` | owl-listener/designer-skills / `interaction-design/skills/conversational-ux` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 40 | `coreyhaines31-marketing-ideas` | coreyhaines31/marketingskills / `skills/marketing-ideas` | MIT | A | `marketing/growth` | N | approved (2026-12-28) |
| 41 | `coreyhaines31-marketing-psychology` | coreyhaines31/marketingskills / `skills/marketing-psychology` | MIT | A | `marketing/growth` | N | approved (2026-12-28) |
| 42 | `coreyhaines31-onboarding` | coreyhaines31/marketingskills / `skills/onboarding` | MIT | A | `marketing/growth` | N | approved (2026-12-28) |
| 43 | `coreyhaines31-programmatic-seo` | coreyhaines31/marketingskills / `skills/programmatic-seo` | MIT | A | `marketing/seo` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 44 | `coreyhaines31-seo-audit` | coreyhaines31/marketingskills / `skills/seo-audit` | MIT | A | `marketing/seo` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 45 | `coreyhaines31-site-architecture` | coreyhaines31/marketingskills / `skills/site-architecture` | MIT | A | `marketing/seo` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 46 | `cowork-plugin-customizer` | anthropics/knowledge-work-plugins / `cowork-plugin-management/skills/cowork-plugin-customizer` | Apache-2.0 | - | - | - | dropped (Unfixable R14 and coupled to Anthropic Cowork desktop harness (mnt/) |
| 47 | `create-cowork-plugin` | anthropics/knowledge-work-plugins / `cowork-plugin-management/skills/create-cowork-plugin` | Apache-2.0 | A | `engineering/ml-ai` | N | approved (2026-12-28) |
| 48 | `create-prd` | phuryn/pm-skills / `pm-execution/skills/create-prd` | MIT | A | `product/pm` | N | approved (2026-12-28) |
| 49 | `critique-affordance` | owl-listener/designer-skills / `visual-critique/skills/critique-affordance` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 50 | `critique-brand-consistency` | owl-listener/designer-skills / `visual-critique/skills/critique-brand-consistency` | MIT | A | `design/brand` | N | approved (2026-12-28) |
| 51 | `critique-color` | owl-listener/designer-skills / `visual-critique/skills/critique-color` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 52 | `critique-composition` | owl-listener/designer-skills / `visual-critique/skills/critique-composition` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 53 | `critique-information-density` | owl-listener/designer-skills / `visual-critique/skills/critique-information-density` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 54 | `critique-typography` | owl-listener/designer-skills / `visual-critique/skills/critique-typography` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 55 | `critique-visual-hierarchy` | owl-listener/designer-skills / `visual-critique/skills/critique-visual-hierarchy` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 56 | `daily-briefing-builder` | brianrwagner/ai-marketing-skills / `daily-briefing-builder` | MIT | C | - | - | deferred Class C (Class C: instructs running bash `curl -s --max-time 5 "wttr) |
| 57 | `dark-mode-design` | owl-listener/designer-skills / `ui-design/skills/dark-mode-design` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 58 | `decision-models` | davidondrej/skills / `skills/decision-models` | MIT | C | - | - | deferred Class C (Requires live external HTTP API fetching ('Check live catalogs first': GET openrouter) |
| 59 | `decisions` | davidondrej/skills / `skills/decisions` | MIT | - | - | - | dropped (Minimal 16-line stub (10 lines of casual prose) with no structured methodology, checklist, or standalone skill value) |
| 60 | `design-brief` | owl-listener/designer-skills / `ux-strategy/skills/design-brief` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 61 | `design-debt-audit` | owl-listener/designer-skills / `design-ops/skills/design-debt-audit` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 62 | `design-impact-reporting` | owl-listener/designer-skills / `design-ops/skills/design-impact-reporting` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 63 | `design-negotiation` | owl-listener/designer-skills / `designer-toolkit/skills/design-negotiation` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 64 | `design-principles` | owl-listener/designer-skills / `ux-strategy/skills/design-principles` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 65 | `design-rationale` | owl-listener/designer-skills / `designer-toolkit/skills/design-rationale` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 66 | `design-review-process` | owl-listener/designer-skills / `design-ops/skills/design-review-process` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 67 | `design-sprint-plan` | owl-listener/designer-skills / `design-ops/skills/design-sprint-plan` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 68 | `design-system-adoption` | owl-listener/designer-skills / `designer-toolkit/skills/design-system-adoption` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 69 | `design-system-governance` | owl-listener/designer-skills / `design-systems/skills/design-system-governance` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 70 | `design-token` | owl-listener/designer-skills / `design-systems/skills/design-token` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 71 | `design-token-audit` | owl-listener/designer-skills / `designer-toolkit/skills/design-token-audit` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 72 | `designs` | davidondrej/skills / `skills/designs` | MIT | - | - | - | dropped (Terse personal shorthand (24 body lines) tightly coupled to the author's private Cloudroom harness (`ui-change-preview` ) |
| 73 | `diary-study-plan` | owl-listener/designer-skills / `design-research/skills/diary-study-plan` | MIT | A | `product/research` | N | approved (2026-12-28) |
| 74 | `discover-brand` | anthropics/knowledge-work-plugins / `partner-built/brand-voice/skills/discover-brand` | Apache-2.0 | C | - | - | deferred Class C (Class C: requires live authenticated enterprise SaaS/MCP connectors (stops if zero document platforms are connected), de) |
| 75 | `dispatching-parallel-agents` | obra/superpowers / `skills/dispatching-parallel-agents` | MIT | A | `engineering/fullstack` | N | approved (2026-12-28) |
| 76 | `document-hunter` | bitwize-music-studio/claude-ai-music-skills / `skills/document-hunter` | CC0-1.0 | C | - | - | deferred Class C (Class C out of scope for Class A batch: instructs installing unpinned Playwright/beautifulsoup4/requests and Chromium, d) |
| 77 | `documentation-template` | owl-listener/designer-skills / `design-systems/skills/documentation-template` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 78 | `doherty-threshold` | owl-listener/designer-skills / `interaction-design/skills/doherty-threshold` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 79 | `draft-nda` | phuryn/pm-skills / `pm-toolkit/skills/draft-nda` | MIT | A | `legal/contracts` | N | approved (2026-12-28) |
| 80 | `dummy-dataset` | phuryn/pm-skills / `pm-execution/skills/dummy-dataset` | MIT | A | `data/analyst` | N | approved (2026-12-28) |
| 81 | `empathy-map` | owl-listener/designer-skills / `design-research/skills/empathy-map` | MIT | A | `product/research` | N | approved (2026-12-28) |
| 82 | `error-handling-ux` | owl-listener/designer-skills / `interaction-design/skills/error-handling-ux` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 83 | `executing-plans` | obra/superpowers / `skills/executing-plans` | MIT | - | - | - | dropped (Class B bundled bash scripts (scripts/task-start, scripts/task-done) hard-depend on external sibling scripts (`) |
| 84 | `explicit-checker` | bitwize-music-studio/claude-ai-music-skills / `skills/explicit-checker` | CC0-1.0 | A | `design/music-audio` | N | approved (2026-12-28) |
| 85 | `fable-safe-prompt` | davidondrej/skills / `skills/fable-safe-prompt` | MIT | - | - | - | rejected (see reviews/rejected/) |
| 86 | `feedback-patterns` | owl-listener/designer-skills / `interaction-design/skills/feedback-patterns` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 87 | `finishing-a-development-branch` | obra/superpowers / `skills/finishing-a-development-branch` | MIT | C | - | - | deferred Class C (Class C per SAFETY) |
| 88 | `fitts-law` | owl-listener/designer-skills / `interaction-design/skills/fitts-law` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 89 | `five-sentences` | davidondrej/skills / `skills/five-sentences` | MIT | - | - | - | dropped (Stub skill under 20 lines (16 lines total, 5 short sentences of body text) with no structured methodology) |
| 90 | `form-design` | owl-listener/designer-skills / `interaction-design/skills/form-design` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 91 | `gesture-patterns` | owl-listener/designer-skills / `interaction-design/skills/gesture-patterns` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 92 | `grammar-check` | phuryn/pm-skills / `pm-toolkit/skills/grammar-check` | MIT | A | `media/editing` | N | approved (2026-12-28) |
| 93 | `growth-loops` | phuryn/pm-skills / `pm-go-to-market/skills/growth-loops` | MIT | A | `marketing/growth` | N | approved (2026-12-28) |
| 94 | `gtm-motions` | phuryn/pm-skills / `pm-go-to-market/skills/gtm-motions` | MIT | A | `marketing/product-marketing` | N | approved (2026-12-28) |
| 95 | `guideline-generation` | anthropics/knowledge-work-plugins / `partner-built/brand-voice/skills/guideline-generation` | Apache-2.0 | A | `marketing/brand` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 96 | `handoff-spec` | owl-listener/designer-skills / `design-ops/skills/handoff-spec` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 97 | `heuristic-evaluation` | owl-listener/designer-skills / `prototyping-testing/skills/heuristic-evaluation` | MIT | A | `product/research` | N | approved (2026-12-28) |
| 98 | `hicks-law` | owl-listener/designer-skills / `interaction-design/skills/hicks-law` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 99 | `homepage-audit` | brianrwagner/ai-marketing-skills / `homepage-audit` | MIT | A | `marketing/growth` | N | approved (2026-12-28) |
| 100 | `identify-assumptions-existing` | phuryn/pm-skills / `pm-product-discovery/skills/identify-assumptions-existing` | MIT | A | `product/pm` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 101 | `identify-assumptions-new` | phuryn/pm-skills / `pm-product-discovery/skills/identify-assumptions-new` | MIT | A | `product/pm` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 102 | `importing-a-codebase` | jetbrains/thinkrail / `packages/pi-thinkrail-workflow/skills/importing-a-codebase` | Apache-2.0 | - | - | - | dropped (Tightly coupled to JetBrains ThinkRail's private harness: requires proprietary non-existent tools (spec_grep, spec_graph) |
| 103 | `inbound-lead` | PostHog/skills / `skills/team/new-business-sales/inbound-lead` | MIT | C | - | - | deferred Class C (Class C skill requiring live Vitally MCP lookups (`vitally:search_users`, `vitally:get_account_full`) with account crede) |
| 104 | `information-architecture` | owl-listener/designer-skills / `ux-strategy/skills/information-architecture` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 105 | `intended-vs-implemented` | phuryn/pm-skills / `pm-ai-shipping/skills/intended-vs-implemented` | MIT | - | - | - | dropped (18-line broken redirect stub ('Intended vs Implemented has moved') with no actual workflow, instructing installation of ) |
| 106 | `interfaces-that-feel` | owl-listener/designer-skills / `interaction-design/skills/interfaces-that-feel` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 107 | `interview-script` | phuryn/pm-skills / `pm-product-discovery/skills/interview-script` | MIT | A | `product/research` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 108 | `jakobs-law` | owl-listener/designer-skills / `interaction-design/skills/jakobs-law` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 109 | `jetbrains-brainstorming` | jetbrains/thinkrail / `packages/pi-thinkrail-workflow/skills/brainstorming` | Apache-2.0 | - | - | - | dropped (Tightly coupled to JetBrains Thinkrail private harness tools (spec_create, spec_update, spec_validate, ) |
| 110 | `job-stories` | phuryn/pm-skills / `pm-execution/skills/job-stories` | MIT | A | `product/pm` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 111 | `k-dense-ai-scvi-tools` | K-Dense-AI/scientific-agent-skills / `skills/scvi-tools` | MIT | - | - | - | dropped (R22 licence ambiguity: SKILL) |
| 112 | `law-of-closure` | owl-listener/designer-skills / `ui-design/skills/law-of-closure` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 113 | `law-of-common-region` | owl-listener/designer-skills / `ui-design/skills/law-of-common-region` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 114 | `law-of-continuity` | owl-listener/designer-skills / `ui-design/skills/law-of-continuity` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 115 | `law-of-figure-ground` | owl-listener/designer-skills / `ui-design/skills/law-of-figure-ground` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 116 | `law-of-proximity` | owl-listener/designer-skills / `ui-design/skills/law-of-proximity` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 117 | `law-of-similarity` | owl-listener/designer-skills / `ui-design/skills/law-of-similarity` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 118 | `layout-grid` | owl-listener/designer-skills / `ui-design/skills/layout-grid` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 119 | `lead-magnets` | coreyhaines31/marketingskills / `skills/lead-magnets` | MIT | A | `marketing/growth` | N | approved (2026-12-28) |
| 120 | `lean-canvas` | phuryn/pm-skills / `pm-product-strategy/skills/lean-canvas` | MIT | A | `business/founder` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 121 | `librarian` | jetbrains/thinkrail / `thinkrail-extensions/web-access/skills/librarian` | Apache-2.0 | C | - | - | deferred Class C (Class C out of scope for Class A batch: relies on logged-in gh CLI queries, remote GitHub repo cloning, Pi/ThinkRail's c) |
| 122 | `linkedin-authority-builder` | brianrwagner/ai-marketing-skills / `linkedin-authority-builder` | MIT | A | `marketing/social` | N | approved (2026-12-28) |
| 123 | `linkedin-profile-optimizer` | brianrwagner/ai-marketing-skills / `linkedin-profile-optimizer` | MIT | A | `everyday/career` | N | approved (2026-12-28) |
| 124 | `live-qa` | phuryn/pm-skills / `pm-execution/skills/live-qa` | MIT | C | - | - | deferred Class C (Class C: agent workflow drives live state mutations on AskOne's remote MCP server (https://askone) |
| 125 | `loading-states` | owl-listener/designer-skills / `interaction-design/skills/loading-states` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 126 | `localization-design` | owl-listener/designer-skills / `design-systems/skills/localization-design` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 127 | `lyric-refiner` | bitwize-music-studio/claude-ai-music-skills / `skills/lyric-refiner` | CC0-1.0 | A | `design/music-audio` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 128 | `lyric-reviewer` | bitwize-music-studio/claude-ai-music-skills / `skills/lyric-reviewer` | CC0-1.0 | A | `design/music-audio` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 129 | `lyric-video` | bitwize-music-studio/claude-ai-music-skills / `skills/lyric-video` | CC0-1.0 | C | - | - | deferred Class C (Class C out of scope for Class A batch: requires live Suno MCP (mcp__suno__*) and bitwize-music-mcp connectors, uploads ) |
| 130 | `lyric-writer` | bitwize-music-studio/claude-ai-music-skills / `skills/lyric-writer` | CC0-1.0 | A | `design/music-audio` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 131 | `market-sizing` | phuryn/pm-skills / `pm-market-research/skills/market-sizing` | MIT | A | `product/pm` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 132 | `marketing-council` | coreyhaines31/marketingskills / `skills/marketing-council` | MIT | A | `marketing/brand` | N | approved (2026-12-28) |
| 133 | `marketing-plan` | coreyhaines31/marketingskills / `skills/marketing-plan` | MIT | C | - | - | deferred Class C (Class C out of scope for Class A batch: pulls live authenticated data via connected MCP/API tools (Ahrefs API with AHREF) |
| 134 | `marketing-principles` | brianrwagner/ai-marketing-skills / `marketing-principles` | MIT | A | `marketing/growth` | N | approved (2026-12-28) |
| 135 | `mastering-engineer` | bitwize-music-studio/claude-ai-music-skills / `skills/mastering-engineer` | CC0-1.0 | B | - | - | deferred Class B (Class B: requires local bitwize-music-mcp server running unbundled Python audio processing libraries (matchering, pyloud) |
| 136 | `meeting-prep` | brianrwagner/ai-marketing-skills / `meeting-prep` | MIT | A | `sales/ae` | N | approved (2026-12-28) |
| 137 | `metrics-definition` | owl-listener/designer-skills / `ux-strategy/skills/metrics-definition` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 138 | `micro-interaction-spec` | owl-listener/designer-skills / `interaction-design/skills/micro-interaction-spec` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 139 | `millers-law` | owl-listener/designer-skills / `interaction-design/skills/millers-law` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 140 | `mix-engineer` | bitwize-music-studio/claude-ai-music-skills / `skills/mix-engineer` | CC0-1.0 | B | - | - | deferred Class B (Class B: requires local bitwize-music-mcp server executing unbundled Python DSP libraries (noisereduce, scipy, numpy, so) |
| 141 | `monetization-strategy` | phuryn/pm-skills / `pm-product-strategy/skills/monetization-strategy` | MIT | A | `product/pm` | N | approved (2026-12-28) |
| 142 | `monthly-to-annual` | PostHog/skills / `skills/team/customer-success/monthly-to-annual` | MIT | C | - | - | deferred Class C (Class C: requires live authenticated MCP connectors and internal warehouse queries across PostHog production SQL, Slack ) |
| 143 | `motion-system` | owl-listener/designer-skills / `design-systems/skills/motion-system` | MIT | A | `design/motion` | N | approved (2026-12-28) |
| 144 | `naming-convention` | owl-listener/designer-skills / `design-systems/skills/naming-convention` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 145 | `neon-postgres` | neondatabase/agent-skills / `plugins/antigravity/skills/neon-postgres` | Apache-2.0 | C | - | - | deferred Class C (Class C: instructs using authenticated neon CLI and Neon MCP server to mutate live cloud database infrastructure (create) |
| 146 | `new-album` | bitwize-music-studio/claude-ai-music-skills / `skills/new-album` | CC0-1.0 | B | - | - | deferred Class B (Requires live local MCP server tool (bitwize-music-mcp create_album_structure) and external plugin files (~/) |
| 147 | `north-star-vision` | owl-listener/designer-skills / `ux-strategy/skills/north-star-vision` | MIT | A | `product/pm` | N | approved (2026-12-28) |
| 148 | `obra-test-driven-development` | obra/superpowers / `skills/test-driven-development` | MIT | A | `engineering/qa` | N | approved (2026-12-28) |
| 149 | `obra-verification-before-completion` | obra/superpowers / `skills/verification-before-completion` | MIT | A | `engineering/qa` | N | approved (2026-12-28) |
| 150 | `obra-writing-plans` | obra/superpowers / `skills/writing-plans` | MIT | A | `engineering/architecture` | N | approved (2026-12-28) |
| 151 | `onboarding-lead` | PostHog/skills / `skills/team/new-business-sales/onboarding-lead` | MIT | C | - | - | deferred Class C (Class C: PostHog-internal workflow requiring live authenticated Vitally MCP (search_accounts_advanced, get_account_full,) |
| 152 | `opportunity-framework` | owl-listener/designer-skills / `ux-strategy/skills/opportunity-framework` | MIT | A | `product/pm` | N | approved (2026-12-28) |
| 153 | `opportunity-solution-tree` | phuryn/pm-skills / `pm-product-discovery/skills/opportunity-solution-tree` | MIT | A | `product/pm` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 154 | `outcome-roadmap` | phuryn/pm-skills / `pm-execution/skills/outcome-roadmap` | MIT | A | `product/pm` | N | approved (2026-12-28) |
| 155 | `owl-listener-accessibility-audit` | owl-listener/designer-skills / `design-systems/skills/accessibility-audit` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 156 | `owl-listener-competitive-analysis` | owl-listener/designer-skills / `ux-strategy/skills/competitive-analysis` | MIT | A | `product/research` | N | approved (2026-12-28) |
| 157 | `owl-listener-component-spec` | owl-listener/designer-skills / `design-systems/skills/component-spec` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 158 | `owl-listener-content-strategy` | owl-listener/designer-skills / `ux-strategy/skills/content-strategy` | MIT | A | `marketing/content` | N | approved (2026-12-28) |
| 159 | `owl-listener-data-visualization` | owl-listener/designer-skills / `ui-design/skills/data-visualization` | MIT | A | `data/bi` | N | approved (2026-12-28) |
| 160 | `owl-listener-design-critique` | owl-listener/designer-skills / `design-ops/skills/design-critique` | MIT | A | `product/design` | N | approved (2026-12-28) |
| 161 | `owl-listener-experience-map` | owl-listener/designer-skills / `ux-strategy/skills/experience-map` | MIT | A | `product/research` | N | approved (2026-12-28) |
| 162 | `owl-listener-interview-script` | owl-listener/designer-skills / `design-research/skills/interview-script` | MIT | A | `product/research` | N | approved (2026-12-28) |
| 163 | `pestle-analysis` | phuryn/pm-skills / `pm-product-strategy/skills/pestle-analysis` | MIT | A | `business/strategy` | N | approved (2026-12-28) |
| 164 | `phuryn-code-review` | phuryn/pm-skills / `pm-ai-shipping/skills/code-review` | MIT | - | - | - | dropped (Useless 18-line stub/redirect containing no actual code-review skill instructions; only tells the agent to direct users ) |
| 165 | `phuryn-cohort-analysis` | phuryn/pm-skills / `pm-data-analytics/skills/cohort-analysis` | MIT | A | `product/analyst` | N | approved (2026-12-28) |
| 166 | `phuryn-customer-journey-map` | phuryn/pm-skills / `pm-market-research/skills/customer-journey-map` | MIT | A | `product/pm` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 167 | `phuryn-marketing-ideas` | phuryn/pm-skills / `pm-marketing-growth/skills/marketing-ideas` | MIT | A | `marketing/growth` | N | approved (2026-12-28) |
| 168 | `phuryn-metrics-dashboard` | phuryn/pm-skills / `pm-product-discovery/skills/metrics-dashboard` | MIT | A | `product/analyst` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 169 | `phuryn-pricing-strategy` | phuryn/pm-skills / `pm-product-strategy/skills/pricing-strategy` | MIT | A | `product/pm` | N | approved (2026-12-28) |
| 170 | `phuryn-sql-queries` | phuryn/pm-skills / `pm-data-analytics/skills/sql-queries` | MIT | A | `data/analyst` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 171 | `phuryn-stakeholder-map` | phuryn/pm-skills / `pm-execution/skills/stakeholder-map` | MIT | A | `product/pm` | N | approved (2026-12-28) |
| 172 | `phuryn-value-proposition` | phuryn/pm-skills / `pm-product-strategy/skills/value-proposition` | MIT | A | `product/pm` | N | approved (2026-12-28) |
| 173 | `plagiarism-checker` | bitwize-music-studio/claude-ai-music-skills / `skills/plagiarism-checker` | CC0-1.0 | A | `design/music-audio` | N | approved (2026-12-28) |
| 174 | `popups` | coreyhaines31/marketingskills / `skills/popups` | MIT | A | `marketing/growth` | N | approved (2026-12-28) |
| 175 | `porters-five-forces` | phuryn/pm-skills / `pm-product-strategy/skills/porters-five-forces` | MIT | A | `business/strategy` | N | approved (2026-12-28) |
| 176 | `positioning-basics` | brianrwagner/ai-marketing-skills / `positioning-basics` | MIT | A | `marketing/product-marketing` | N | approved (2026-12-28) |
| 177 | `positioning-ideas` | phuryn/pm-skills / `pm-marketing-growth/skills/positioning-ideas` | MIT | A | `marketing/product-marketing` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 178 | `postgres-best-practices` | neondatabase/agent-skills / `vendor/github.com/neondatabase/postgres-skills/skills/postgres-best-practices` | Apache-2.0 | A | `engineering/backend` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 179 | `pre-mortem` | phuryn/pm-skills / `pm-execution/skills/pre-mortem` | MIT | A | `product/pm` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 180 | `prioritization-frameworks` | phuryn/pm-skills / `pm-execution/skills/prioritization-frameworks` | MIT | A | `product/pm` | N | approved (2026-12-28) |
| 181 | `prioritize-assumptions` | phuryn/pm-skills / `pm-product-discovery/skills/prioritize-assumptions` | MIT | A | `product/pm` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 182 | `prioritize-features` | phuryn/pm-skills / `pm-product-discovery/skills/prioritize-features` | MIT | A | `product/pm` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 183 | `product-strategy` | phuryn/pm-skills / `pm-product-strategy/skills/product-strategy` | MIT | A | `product/pm` | N | approved (2026-12-28) |
| 184 | `product-vision` | phuryn/pm-skills / `pm-product-strategy/skills/product-vision` | MIT | A | `product/pm` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 185 | `promo-director` | bitwize-music-studio/claude-ai-music-skills / `skills/promo-director` | CC0-1.0 | C | - | - | deferred Class C (Class C: calls paid remote Suno account MCP tools (`mcp__suno__video-create`, `audio-download`, `account-usage`, `visual) |
| 186 | `promo-reviewer` | bitwize-music-studio/claude-ai-music-skills / `skills/promo-reviewer` | CC0-1.0 | A | `marketing/social` | N | approved (2026-12-28) |
| 187 | `promo-writer` | bitwize-music-studio/claude-ai-music-skills / `skills/promo-writer` | CC0-1.0 | C | - | - | deferred Class C (Requires custom MCP server `bitwize-music-mcp` (`find_album`, `get_session`, `get_album_full`, `load_override`) and is t) |
| 188 | `promote-idea` | bitwize-music-studio/claude-ai-music-skills / `skills/promote-idea` | CC0-1.0 | B | - | - | deferred Class B (Class B: tightly coupled wrapper around unbundled bitwize-music-mcp tools (get_ideas, search, promote_idea) and /bitwize) |
| 189 | `pronunciation-specialist` | bitwize-music-studio/claude-ai-music-skills / `skills/pronunciation-specialist` | CC0-1.0 | C | - | - | deferred Class C (Class C / harness-coupled: relies on bitwize-music-mcp server tools (load_override, extract_section, check_homographs, s) |
| 190 | `provider-actions` | hashicorp/agent-skills / `plugins/terraform/skills/provider-actions` | MPL-2.0 | A | `engineering/devops` | N | approved (2026-12-28) |
| 191 | `provider-configuration` | hashicorp/agent-skills / `plugins/terraform/skills/provider-configuration` | MPL-2.0 | A | `engineering/devops` | N | approved (2026-12-28) |
| 192 | `provider-docs` | hashicorp/agent-skills / `plugins/terraform/skills/provider-docs` | MPL-2.0 | A | `media/technical-writing` | N | approved (2026-12-28) |
| 193 | `provider-ephemeral-resources` | hashicorp/agent-skills / `plugins/terraform/skills/provider-ephemeral-resources` | MPL-2.0 | A | `engineering/devops` | N | approved (2026-12-28) |
| 194 | `provider-framework-migration` | hashicorp/agent-skills / `plugins/terraform/skills/provider-framework-migration` | MPL-2.0 | A | `engineering/devops` | N | approved (2026-12-28) |
| 195 | `provider-resources` | hashicorp/agent-skills / `plugins/terraform/skills/provider-resources` | MPL-2.0 | A | `engineering/devops` | N | approved (2026-12-28) |
| 196 | `provider-test-patterns` | hashicorp/agent-skills / `plugins/terraform/skills/provider-test-patterns` | MPL-2.0 | A | `engineering/devops` | N | approved (2026-12-28) |
| 197 | `receiving-code-review` | obra/superpowers / `skills/receiving-code-review` | MIT | A | `engineering/code-review` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 198 | `release-director` | bitwize-music-studio/claude-ai-music-skills / `skills/release-director` | CC0-1.0 | C | - | - | deferred Class C (Class C: requires custom bitwize-music-mcp and mcp__suno__* live MCP tools that mutate remote state on suno) |
| 199 | `release-notes` | phuryn/pm-skills / `pm-execution/skills/release-notes` | MIT | A | `media/technical-writing` | N | approved (2026-12-28) |
| 200 | `requesting-code-review` | obra/superpowers / `skills/requesting-code-review` | MIT | A | `engineering/code-review` | N | approved (2026-12-28) |
| 201 | `researchers-biographical` | bitwize-music-studio/claude-ai-music-skills / `skills/researchers-biographical` | CC0-1.0 | A | `media/journalism` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 202 | `researchers-financial` | bitwize-music-studio/claude-ai-music-skills / `skills/researchers-financial` | CC0-1.0 | C | - | - | deferred Class C (Class C / non-standalone: requires live external web fetching (WebFetch/WebSearch across 12 financial domains), download) |
| 203 | `researchers-gov` | bitwize-music-studio/claude-ai-music-skills / `skills/researchers-gov` | CC0-1.0 | - | - | - | dropped (Internal non-standalone subagent (user-invocable: false, context: fork) tightly coupled to bitwize-music-studio's unbund) |
| 204 | `researchers-historical` | bitwize-music-studio/claude-ai-music-skills / `skills/researchers-historical` | CC0-1.0 | - | - | - | dropped (Internal non-standalone subagent (user-invocable: false, context: fork) tightly coupled to bitwize-music-studio's unbund) |
| 205 | `researchers-legal` | bitwize-music-studio/claude-ai-music-skills / `skills/researchers-legal` | CC0-1.0 | A | `media/journalism` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 206 | `researchers-primary-source` | bitwize-music-studio/claude-ai-music-skills / `skills/researchers-primary-source` | CC0-1.0 | A | `media/journalism` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 207 | `researchers-security` | bitwize-music-studio/claude-ai-music-skills / `skills/researchers-security` | CC0-1.0 | - | - | - | dropped (Tightly coupled internal subagent (user-invocable: false, context: fork) referencing missing external plugin files (${CL) |
| 208 | `researchers-tech` | bitwize-music-studio/claude-ai-music-skills / `skills/researchers-tech` | CC0-1.0 | C | - | - | deferred Class C (Class C / non-standalone: requires live external web fetching (WebFetch/WebSearch across 17 domains), running `git clone) |
| 209 | `researchers-verifier` | bitwize-music-studio/claude-ai-music-skills / `skills/researchers-verifier` | CC0-1.0 | - | - | - | dropped (Tightly coupled to bitwize-music-studio's private plugin harness (`user-invocable: false`, `context: fork`, broken paren) |
| 210 | `review-resume` | phuryn/pm-skills / `pm-toolkit/skills/review-resume` | MIT | A | `everyday/career` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 211 | `reviewing-a-pr` | jetbrains/thinkrail / `packages/pi-thinkrail-workflow/skills/reviewing-a-pr` | Apache-2.0 | C | - | - | deferred Class C (Class C: uses logged-in gh CLI to query GitHub and mutate remote state by posting PR reviews (gh api --method POST repos) |
| 212 | `schema` | coreyhaines31/marketingskills / `skills/schema` | MIT | A | `marketing/seo` | N | approved (2026-12-28) |
| 213 | `score-eval` | neondatabase/agent-skills / `evals/neon-postgres-egress-optimizer/.claude/skills/score-eval` | Apache-2.0 | - | - | - | dropped (Useless 12-line stub with an empty frontmatter description, tightly coupled to missing private eval files (`eval-rubric) |
| 214 | `sentiment-analysis` | phuryn/pm-skills / `pm-market-research/skills/sentiment-analysis` | MIT | A | `product/research` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 215 | `setting-up-a-project` | jetbrains/thinkrail / `packages/pi-thinkrail-workflow/skills/setting-up-a-project` | Apache-2.0 | - | - | - | dropped (38-line dispatcher tightly coupled to the JetBrains Thinkrail app private harness (spec_grep, spec_graph, Set-up-project) |
| 216 | `shipping-artifacts` | phuryn/pm-skills / `pm-ai-shipping/skills/shipping-artifacts` | MIT | - | - | - | dropped (18-line redirect stub ('Shipping Artifacts has moved') that contains no substantive skill instructions and only directs ) |
| 217 | `signup` | coreyhaines31/marketingskills / `skills/signup` | MIT | A | `marketing/growth` | N | approved (2026-12-28) |
| 218 | `sms` | coreyhaines31/marketingskills / `skills/sms` | MIT | A | `marketing/email-crm` | N | approved (2026-12-28) |
| 219 | `spec-graph` | jetbrains/thinkrail / `packages/spec-graph/skills/spec-graph` | Apache-2.0 | B | - | - | deferred Class B (Class B: requires JetBrains ThinkRail's unbundled custom spec_* MCP/tool harness (spec_search, spec_grep, spec_get, spec) |
| 220 | `startup-canvas` | phuryn/pm-skills / `pm-product-strategy/skills/startup-canvas` | MIT | A | `business/founder` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 221 | `strategy-red-team` | phuryn/pm-skills / `pm-execution/skills/strategy-red-team` | MIT | A | `product/pm` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 222 | `subagent-driven-development` | obra/superpowers / `skills/subagent-driven-development` | MIT | B | - | - | deferred Class B (Class B: bundles 4 executable bash/awk scripts (scripts/review-package, scripts/sdd-repo, scripts/sdd-workspace, scripts) |
| 223 | `summarize-interview` | phuryn/pm-skills / `pm-product-discovery/skills/summarize-interview` | MIT | A | `product/research` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 224 | `survey-design` | phuryn/pm-skills / `pm-market-research/skills/survey-design` | MIT | A | `product/research` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 225 | `swot-analysis` | phuryn/pm-skills / `pm-product-strategy/skills/swot-analysis` | MIT | A | `business/strategy` | N | approved (2026-12-28) |
| 226 | `todos` | jetbrains/thinkrail / `packages/pi-todos/skills/todos` | Apache-2.0 | - | - | - | dropped (Tightly coupled to JetBrains Thinkrail's private `pi-todos` harness: requires 7 proprietary host tools (`todo_list`, `to) |
| 227 | `torch-geometric` | K-Dense-AI/scientific-agent-skills / `skills/torch-geometric` | MIT | A | `engineering/ml-ai` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 228 | `transition-leads` | PostHog/skills / `skills/team/new-business-sales/transition-leads` | MIT | C | - | - | deferred Class C (Class C: requires live authenticated Vitally MCP (get_user_details, get_account_full, get_account_users, get_account_con) |
| 229 | `tweet-draft-reviewer` | brianrwagner/ai-marketing-skills / `tweet-draft-reviewer` | MIT | A | `marketing/social` | N | approved (2026-12-28) |
| 230 | `umap-learn` | K-Dense-AI/scientific-agent-skills / `skills/umap-learn` | MIT | A | `data/scientist` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 231 | `upgrading-core-dependencies` | jetbrains/thinkrail / `.agents/skills/upgrading-core-dependencies` | Apache-2.0 | - | - | - | dropped (Tightly coupled to JetBrains ThinkRail's internal repository paths, compatibility registries, scripts, and harness skill) |
| 232 | `user-deep-dive` | PostHog/skills / `skills/team/customer-success/user-deep-dive` | MIT | C | - | - | deferred Class C (Class C out of scope for Class A batch: requires live authenticated PostHog MCP (query-run) or curl API fallback and Vit) |
| 233 | `using-git-worktrees` | obra/superpowers / `skills/using-git-worktrees` | MIT | A | `engineering/devops` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 234 | `vault-cleanup-auditor` | brianrwagner/ai-marketing-skills / `vault-cleanup-auditor` | MIT | A | `everyday/organising` | N | approved (2026-12-28) |
| 235 | `video` | coreyhaines31/marketingskills / `skills/video` | MIT | A | `design/photo-video` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 236 | `voice-extractor` | brianrwagner/ai-marketing-skills / `voice-extractor` | MIT | A | `media/copywriting` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
| 237 | `weekly-prep-brief` | anthropics/knowledge-work-plugins / `partner-built/common-room/skills/weekly-prep-brief` | Apache-2.0 | C | - | - | deferred Class C (Class C: relies on live ~~calendar and Common Room SaaS/MCP connectors (via coupled account-research and contact-researc) |
| 238 | `workload-analysis` | PostHog/skills / `skills/team/customer-success/workload-analysis` | MIT | C | - | - | deferred Class C (Class C: requires live Vitally CRM MCP account tools (`vitally:find_account_by_name`, `vitally:get_account_full`) and li) |
| 239 | `writing-specs` | jetbrains/thinkrail / `packages/pi-thinkrail-workflow/skills/writing-specs` | Apache-2.0 | - | - | - | dropped (Explicitly not a standalone skill ('not a workflow, nothing to execute' on line 3; 'what to draft and when stays with th) |
| 240 | `zarr-python` | K-Dense-AI/scientific-agent-skills / `skills/zarr-python` | MIT | A | `data/scientist` | Y (CHANGES.md) | approved (2026-12-28); modified (CHANGES.md) |
