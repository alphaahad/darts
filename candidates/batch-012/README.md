# Batch 012

**500 candidates selected on 2026-12-21. 187 are approved and live after QA; 201 await human sign-off; 112 were dropped or rejected.**

The batch mixed a large carry-over set already approved before QA with newly prepared skills. During QA the
2026-12-21 rules were applied (offensive technique rejected under R20; Class C for network actions through the
agent's own tools), and failed or misgraded approvals were pulled back to `awaiting-sign-off`.

## Summary

- Candidates: 500 (187 approved, 201 awaiting sign-off, 112 dropped/rejected)
- Risk class (present): A 307, B 8, C 73
- Demoted from live during QA: 89 (see `DECISIONS.md` and `reviews/rejected/` for outright rejections)
- Roles covered: 82 markets/roles (top: engineering/ml-ai 23, engineering/code-review 20, engineering/devops 17, engineering/fullstack 13, engineering/backend 12, engineering/qa 12, product/pm 12, design/music-audio 10)

Rejected outright during QA (records in `reviews/rejected/`): offensive-initial-access, offensive-dependency-confusion,
using-offensive-claude, hunt-race-condition, hunt-dispatch, red-team, ssrf-oob, offensive-ai-security,
offensive-exploit-dev-course.

## Candidates

| # | Id | Source | Licence | Class | Role | Modified | Note |
|---|---|---|---|---|---|---|---|
| 1 | `woocommerce-copy-guidelines` | secondsky/claude-skills / `plugins/woocommerce-copy-guidelines/skills/woocommerce-copy-guidelines` | MIT | A | `media/copywriting` | N | awaiting sign-off |
| 2 | `create-skill` | cherryhq/cherry-studio / `.agents/skills/create-skill` | AGPL-3.0 | A | `engineering/fullstack` | N |  |
| 3 | `oxidize-shared-database` | jakub-lipinski/oxidize-for-laravel / `examples/shop-php/.agents/skills/oxidize-shared-database` | MIT | A | `engineering/backend` | N |  |
| 4 | `using-streamlit-cli` | iusztinpaul/designing-real-world-ai-agents-workshop / `.agents/skills/developing-with-streamlit/skills/using-streamlit-cli` | MIT | A | `engineering/fullstack` | Y (CHANGES.md) | awaiting sign-off |
| 5 | `tool_skill` | tiangolo/library-skills / `ts/src/tool_skill` | - | - | - | - | dropped (see reviews/) |
| 6 | `make-pr-easy-to-review` | michael-denyer/pstack-claude / `plugins/pstack/skills/make-pr-easy-to-review` | MIT | A | `engineering/code-review` | N |  |
| 7 | `next-step` | bitwize-music-studio/claude-ai-music-skills / `skills/next-step` | CC0-1.0 | A | `design/music-audio` | N |  |
| 8 | `review-my-team` | paperclipai/paperclip / `integrations/assistant-plugins/claude/paperclip/skills/review-my-team` | MIT | A | `people/managers` | N |  |
| 9 | `fix-issue` | frappe/skills / `skills/fix-issue` | - | - | - | - | dropped (see reviews/) |
| 10 | `keep-track` | davidondrej/skills / `skills/keep-track` | MIT | A | `everyday/organising` | N |  |
| 11 | `open-pr` | pascalorg/editor / `.agents/skills/open-pr` | MIT | A | `engineering/devops` | N | awaiting sign-off |
| 12 | `in-your-own-words` | michael-denyer/pstack-claude / `plugins/pstack/skills/in-your-own-words` | MIT | A | `everyday/organising` | N |  |
| 13 | `file-based-plan` | oott123/skills / `file-based-plan` | - | - | - | - | dropped (see reviews/) |
| 14 | `occams-razor` | davidondrej/skills / `skills/occams-razor` | MIT | A | `everyday/organising` | N |  |
| 15 | `templates` | sadlay/agent-skills / `plugins/codex-sadlay-skills/skills/skill-author/assets/templates` | - | - | - | - | dropped (see reviews/) |
| 16 | `skill-router` | rohitg00/pro-workflow / `skills/skill-router` | - | - | - | - | dropped (see reviews/) |
| 17 | `content-planner` | jeremybrasher/grokbot-skills / `collections/notfair/skills/content-planner` | MIT | A | `marketing/seo` | Y (CHANGES.md) | awaiting sign-off |
| 18 | `mpp-stripe-client` | openlinksoftware/ai-agent-skills / `mpp-stripe-client` | MIT | C | `engineering/fullstack` | N | sandbox + second review pending |
| 19 | `apktool` | guocheng1378/android-reverse-skills / `apktool` | - | - | - | - | dropped (see reviews/) |
| 20 | `zergbnb-skill` | idanbeck/claude-skills / `zergbnb-skill` | - | - | - | - | dropped (see reviews/) |
| 21 | `distill` | exiao/skills / `design/impeccable/commands/distill` | - | - | - | - | dropped (see reviews/) |
| 22 | `bug-fix-brief` | giuseppe-trisciuoglio/developer-kit / `plugins/developer-kit-core/skills/bug-fix-brief` | MIT | A | `engineering/code-review` | N |  |
| 23 | `ablation-planner` | wanshuiyin/auto-claude-code-research-in-sleep / `skills/ablation-planner` | MIT | A | `data/scientist` | N | awaiting sign-off |
| 24 | `learn-rule` | rohitg00/pro-workflow / `skills/learn-rule` | - | - | - | - | dropped (see reviews/) |
| 25 | `openspec-new-change` | rpamis/comet / `eval/local/skills/benchmarks/dependency/openspec/openspec-new-change` | MIT | A | `engineering/architecture` | N | awaiting sign-off |
| 26 | `flutter-change-notifier` | evanca/flutter-ai-rules / `skills/flutter-change-notifier` | MIT | A | `engineering/mobile` | N |  |
| 27 | `share-a-library` | moizibnyousaf/ai-agent-skills / `skills/share-a-library` | MIT | C | `engineering/devops` | N | sandbox + second review pending |
| 28 | `api-changelog-versioning` | secondsky/claude-skills / `plugins/api-changelog-versioning/skills/api-changelog-versioning` | MIT | A | `engineering/backend` | N |  |
| 29 | `google-shopping-optimization` | nexscope-ai/ecommerce-skills / `google-shopping-optimization` | MIT | A | `marketing/performance` | Y (CHANGES.md) |  |
| 30 | `dev-browser` | sawyerhood/dev-browser / `skills/dev-browser` | MIT | A | `engineering/qa` | Y (CHANGES.md) | awaiting sign-off |
| 31 | `content-repurposing` | scrapecreators/social-media-research-skills / `skills/content-repurposing` | MIT | C | `marketing/content` | N | sandbox + second review pending |
| 32 | `product-marketing-context` | davidpc007/openclaw-marketing-skills / `skills/product-marketing-context` | MIT | A | `marketing/product-marketing` | N |  |
| 33 | `vercel` | hoodini/ai-agents-skills / `skills/vercel` | - | - | - | - | dropped (see reviews/) |
| 34 | `learn-codebase` | thedotmack/claude-mem / `plugin/skills/learn-codebase` | Apache-2.0 | A | `engineering/code-review` | Y (CHANGES.md) |  |
| 35 | `starting-a-new-project` | jetbrains/thinkrail / `packages/pi-thinkrail-workflow/skills/starting-a-new-project` | Apache-2.0 | A | `product/pm` | Y (CHANGES.md) |  |
| 36 | `connecting-streamlit-to-snowflake` | iusztinpaul/designing-real-world-ai-agents-workshop / `.agents/skills/developing-with-streamlit/skills/connecting-streamlit-to-snowflake` | MIT | C | `engineering/data-eng` | N | sandbox + second review pending |
| 37 | `td-watch-and-ask` | oott123/skills / `td-watch-and-ask` | - | - | - | - | dropped (see reviews/) |
| 38 | `asking-user-questions` | jetbrains/thinkrail / `packages/pi-thinkrail-workflow/skills/asking-user-questions` | Apache-2.0 | A | `product/pm` | N |  |
| 39 | `using-offensive-claude` | hypnguyen1209/offensive-claude / `skills/using-offensive-claude` | - | - | - | - | rejected (see reviews/rejected/) |
| 40 | `requirements-writer` | mvschwarz/openrig / `packages/daemon/specs/agents/shared/skills/pm/requirements-writer` | Apache-2.0 | A | `product/pm` | N |  |
| 41 | `add-office365` | microsoft/power-platform-skills / `plugins/code-apps/skills/add-office365` | MIT | C | `engineering/fullstack` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 42 | `planar-binding` | hmbown/wizards-of-the-ghosts / `generated/hermes/actions-access-and-automation/planar-binding` | CC0-1.0 | A | `engineering/architecture` | N |  |
| 43 | `content-writer` | jeremybrasher/grokbot-skills / `collections/notfair/skills/content-writer` | - | - | - | - | dropped (see reviews/) |
| 44 | `cli-e2e-testcase-writer` | larksuite/cli / `tests/cli_e2e/cli-e2e-testcase-writer` | MIT | C | `engineering/qa` | N | sandbox + second review pending |
| 45 | `wechat-article-writer` | ricky-theseus/daisywriter / `skills/wechat-article-writer` | GPL-3.0-only | A | `marketing/content` | N |  |
| 46 | `gws-events-subscribe` | googleworkspace/cli / `skills/gws-events-subscribe` | Apache-2.0 | C | `business/admin` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 47 | `data-extractor` | claude-office-skills/skills / `data-extractor` | MIT | A | `data/analyst` | Y (CHANGES.md) |  |
| 48 | `leaky-data` | confluentinc/agent-skills / `skills/confluent-skill-reviewer/evals/mock-skills/leaky-data` | - | - | - | - | dropped (see reviews/) |
| 49 | `using-streamlit-session-state` | iusztinpaul/designing-real-world-ai-agents-workshop / `.agents/skills/developing-with-streamlit/skills/using-streamlit-session-state` | MIT | A | `engineering/ml-ai` | N | awaiting sign-off |
| 50 | `onboarding-orchestrator` | guia-matthieu/clawfu-skills / `skills/customer-success/onboarding-orchestrator` | MIT | A | `sales/success` | N |  |
| 51 | `icp-deep-scanner` | onewave-ai/claude-skills / `icp-deep-scanner` | MIT | A | `marketing/product-marketing` | N | awaiting sign-off |
| 52 | `openspec-ff-change` | rpamis/comet / `eval/local/skills/benchmarks/dependency/openspec/openspec-ff-change` | MIT | A | `engineering/fullstack` | N | awaiting sign-off |
| 53 | `openspec-onboard` | rpamis/comet / `eval/local/skills/benchmarks/dependency/openspec/openspec-onboard` | MIT | A | `engineering/fullstack` | N |  |
| 54 | `github-integration` | inbharatai/claude-skills / `skills/github-integration` | MIT | A | `engineering/devops` | Y (CHANGES.md) |  |
| 55 | `firebase-cloud-functions` | evanca/flutter-ai-rules / `skills/firebase-cloud-functions` | MIT | A | `engineering/mobile` | Y (CHANGES.md) |  |
| 56 | `vertical-onboarding` | jeremybrasher/grokbot-skills / `collections/great-cto/skills/vertical-onboarding` | - | - | - | - | dropped (see reviews/) |
| 57 | `design-qa-checklist` | owl-listener/designer-skills / `design-ops/skills/design-qa-checklist` | MIT | A | `product/design` | N |  |
| 58 | `create-flow` | microsoft/power-platform-skills / `plugins/power-automate/skills/create-flow` | MIT | A | `business/operations` | N | awaiting sign-off |
| 59 | `ffind` | brownfinesecurity/iothackbot / `skills/ffind` | MIT | A | `engineering/security` | Y (CHANGES.md) |  |
| 60 | `build-flow` | microsoft/power-platform-skills / `plugins/power-automate/skills/build-flow` | MIT | A | `business/operations` | N | awaiting sign-off |
| 61 | `jtagprobe` | brownfinesecurity/iothackbot / `skills/jtagprobe` | MIT | A | `engineering/embedded` | N |  |
| 62 | `nw-ab-migrate-monolith` | nwave-ai/nwave / `nWave/skills/nw-ab-migrate-monolith` | MIT | A | `engineering/ml-ai` | N |  |
| 63 | `monarch-screen-setup` | indiesoftby/defold-agent-config / `.agents/skills/monarch-screen-setup` | CC0-1.0 | A | `engineering/games` | N |  |
| 64 | `north-star-metric` | phuryn/pm-skills / `pm-marketing-growth/skills/north-star-metric` | MIT | A | `product/analyst` | N |  |
| 65 | `roblox-security` | tabooharmony/roblox-brain / `skills/core/roblox-security` | MIT | A | `engineering/games` | N |  |
| 66 | `sprint-plan` | phuryn/pm-skills / `pm-execution/skills/sprint-plan` | MIT | A | `business/project-management` | N |  |
| 67 | `retro` | phuryn/pm-skills / `pm-execution/skills/retro` | MIT | A | `business/project-management` | N |  |
| 68 | `livestock-manager` | moshe-ship/hurmoz / `livestock-manager` | MIT | A | `industry/agriculture` | N |  |
| 69 | `brainstorm-experiments-existing` | phuryn/pm-skills / `pm-product-discovery/skills/brainstorm-experiments-existing` | MIT | A | `product/pm` | N | awaiting sign-off |
| 70 | `pt-analysis-reporting` | santosomar/ethical-hacking-agent-skills / `skills/pt-analysis-reporting` | Apache-2.0 | A | `engineering/security` | N | awaiting sign-off |
| 71 | `competitive-analyst` | inbharatai/claude-skills / `skills/competitive-analyst` | MIT | A | `business/strategy` | N | awaiting sign-off |
| 72 | `ads-test` | agricidaniel/claude-ads / `plugins/paid-ads/skills/ads-test` | MIT | A | `marketing/performance` | N | awaiting sign-off |
| 73 | `a-b-test-design` | owl-listener/designer-skills / `prototyping-testing/skills/a-b-test-design` | MIT | A | `product/analyst` | N | awaiting sign-off |
| 74 | `derive-metric` | microsoft/power-platform-skills / `plugins/process-intelligence/skills/derive-metric` | MIT | A | `data/analyst` | Y (CHANGES.md) | awaiting sign-off |
| 75 | `ads-launch` | agricidaniel/claude-ads / `plugins/paid-ads/skills/ads-launch` | MIT | A | `marketing/performance` | N | awaiting sign-off |
| 76 | `album-dashboard` | bitwize-music-studio/claude-ai-music-skills / `skills/album-dashboard` | CC0-1.0 | A | `design/music-audio` | N | awaiting sign-off |
| 77 | `retention-diagnostic-advisor` | deanpeters/product-manager-skills / `plugins/pm-deliver/skills/retention-diagnostic-advisor` | CC-BY-NC-SA-4.0 | A | `sales/success` | Y (CHANGES.md) | awaiting sign-off |
| 78 | `organize-inbox` | wzh4464/claude-skills / `organize-inbox` | - | - | - | - | dropped (see reviews/) |
| 79 | `asc-crash-triage` | rorkai/app-store-connect-cli-skills / `skills/asc-crash-triage` | MIT | C | `engineering/mobile` | N | sandbox + second review pending |
| 80 | `obsidian-cli` | iusztinpaul/ai-research-os-workshop / `plugins/ai-research-os/skills/obsidian-cli` | MIT | A | `everyday/organising` | Y (CHANGES.md) | awaiting sign-off |
| 81 | `shopify-admin-order-hold-and-release` | 40rty-ai/shopify-admin-skills / `skills/fulfillment-ops/shopify-admin-order-hold-and-release` | MIT | C | `industry/logistics` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 82 | `ecommerce-business-plan` | nexscope-ai/ecommerce-skills / `ecommerce-business-plan` | MIT | A | `business/small-business` | Y (CHANGES.md) | awaiting sign-off |
| 83 | `shopify-admin-fulfillment-status-digest` | 40rty-ai/shopify-admin-skills / `skills/fulfillment-ops/shopify-admin-fulfillment-status-digest` | MIT | C | `industry/logistics` | N | sandbox + second review pending |
| 84 | `testimonial-collector` | brianrwagner/ai-marketing-skills / `testimonial-collector` | MIT | A | `marketing/content` | N | awaiting sign-off |
| 85 | `wiki-dashboard` | ar9av/obsidian-wiki / `skills/wiki-dashboard` | MIT | A | `data/bi` | Y (CHANGES.md) |  |
| 86 | `dashboard` | ricky-theseus/daisywriter / `skills/webnovel/dashboard` | GPL-3.0 | B | `media/creative-writing` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 87 | `analytics-metrics` | hoodini/ai-agents-skills / `skills/analytics-metrics` | - | - | - | - | dropped (see reviews/) |
| 88 | `metrics-dashboard` | emotixco/claude-skills-founder / `plugin/skills/metrics-dashboard` | MIT | A | `data/bi` | Y (CHANGES.md) |  |
| 89 | `dashboard-builder` | inbharatai/claude-skills / `skills/dashboard-builder` | MIT | A | `data/bi` | Y (CHANGES.md) |  |
| 90 | `longstrider` | hmbown/wizards-of-the-ghosts / `generated/hermes/actions-access-and-automation/longstrider` | CC0-1.0 | A | `engineering/backend` | N |  |
| 91 | `conversion-path-analysis` | ryze-ai-adgent/marketing-engineering-skills / `skills/conversion-path-analysis` | - | - | - | - | dropped (see reviews/) |
| 92 | `agency-project-management-experiment-tracker` | webwakahub/manus-agency-skills / `agency-project-management-experiment-tracker` | - | - | - | - | dropped (see reviews/) |
| 93 | `coauthor-brief` | pedrohcgs/claude-code-my-workflow / `.claude/skills/coauthor-brief` | MIT | A | `education/researchers` | Y (CHANGES.md) |  |
| 94 | `rev-idapython` | guocheng1378/android-reverse-skills / `rev-idapython` | - | - | - | - | dropped (see reviews/) |
| 95 | `founding-data-scientist` | with-logic/crew-skills / `founding-data-scientist` | MIT | A | `data/scientist` | N |  |
| 96 | `shopify-admin-delivery-time-analysis` | 40rty-ai/shopify-admin-skills / `skills/fulfillment-ops/shopify-admin-delivery-time-analysis` | MIT | C | `industry/logistics` | N | sandbox + second review pending |
| 97 | `ab-test-analysis` | phuryn/pm-skills / `pm-data-analytics/skills/ab-test-analysis` | MIT | B | `product/analyst` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 98 | `analyze-results` | wanshuiyin/auto-claude-code-research-in-sleep / `skills/analyze-results` | MIT | A | `data/scientist` | Y (CHANGES.md) |  |
| 99 | `update-installed-skills` | moizibnyousaf/ai-agent-skills / `skills/update-installed-skills` | - | - | - | - | dropped (see reviews/) |
| 100 | `insights` | rohitg00/pro-workflow / `skills/insights` | - | - | - | - | dropped (see reviews/) |
| 101 | `design-screen` | plugin87/ux-ui-agent-skills / `.claude/skills/design-screen` | MIT | C | `product/design` | N | sandbox + second review pending |
| 102 | `debugging-methodology` | developersglobal/ai-agent-skills / `skills/debugging-methodology` | MIT | A | `engineering/qa` | Y (CHANGES.md) |  |
| 103 | `file-operations` | mhattingpete/claude-skills-marketplace / `code-operations-plugin/skills/file-operations` | Apache-2.0 | A | `engineering/code-review` | N |  |
| 104 | `power-analysis` | pedrohcgs/claude-code-my-workflow / `.claude/skills/power-analysis` | MIT | A | `data/statistics` | Y (CHANGES.md) |  |
| 105 | `telemetry` | microsoft/power-platform-skills / `plugins/power-apps-mobile-extension/skills/telemetry` | - | - | - | - | dropped (see reviews/) |
| 106 | `gog` | wxsc2500/agents / `skills/gog` | - | - | - | - | dropped (see reviews/) |
| 107 | `project-bootstrapper` | mhattingpete/claude-skills-marketplace / `productivity-skills-plugin/skills/project-bootstrapper` | Apache-2.0 | A | `engineering/devops` | N |  |
| 108 | `manage-desktop-flows` | microsoft/power-platform-skills / `plugins/power-automate/skills/manage-desktop-flows` | MIT | A | `business/operations` | N | awaiting sign-off |
| 109 | `content-aeo-optimizer` | ryze-ai-adgent/marketing-engineering-skills / `skills/content-aeo-optimizer` | - | - | - | - | dropped (see reviews/) |
| 110 | `reddit-serp` | illyism/seo-skills / `seo/reddit-serp` | MIT | C | `marketing/seo` | N | sandbox + second review pending |
| 111 | `add-datasource` | microsoft/power-platform-skills / `plugins/code-apps/skills/add-datasource` | MIT | A | `engineering/fullstack` | Y (CHANGES.md) |  |
| 112 | `recall` | michael-denyer/pstack-claude / `plugins/pstack/skills/recall` | MIT | A | `engineering/fullstack` | Y (CHANGES.md) |  |
| 113 | `slack-notifications-setup` | aden-hive/hive / `core/framework/skills/_default_skills/slack-notifications-setup` | Apache-2.0 | C | `engineering/devops` | N | sandbox + second review pending |
| 114 | `ggsql` | posit-dev/skills / `ggsql/ggsql` | MIT | A | `data/bi` | N |  |
| 115 | `ideal-customer-profile` | phuryn/pm-skills / `pm-go-to-market/skills/ideal-customer-profile` | MIT | A | `marketing/product-marketing` | N |  |
| 116 | `market-segments` | phuryn/pm-skills / `pm-market-research/skills/market-segments` | MIT | A | `marketing/product-marketing` | N |  |
| 117 | `xiaohongshu-technical-post-copy` | ricky-theseus/daisywriter / `skills/xiaohongshu-technical-post-copy` | GPL-3.0-only | A | `marketing/social` | N |  |
| 118 | `infographic` | claude-office-skills/skills / `infographic` | MIT | A | `design/graphic` | Y (CHANGES.md) |  |
| 119 | `brandkit` | plugin87/ux-ui-agent-skills / `.claude/skills/brandkit` | MIT | C | `design/brand` | N | sandbox + second review pending |
| 120 | `product-name` | phuryn/pm-skills / `pm-marketing-growth/skills/product-name` | MIT | A | `marketing/brand` | N |  |
| 121 | `claude-design-system-architect` | onewave-ai/claude-skills / `claude-design-system-architect` | MIT | C | `design/brand` | N | sandbox + second review pending |
| 122 | `open-design` | eigent-ai/agent-skills / `skills/web-and-frontend-development/open-design` | Apache-2.0 | A | `product/design` | Y (CHANGES.md) |  |
| 123 | `setup-datamodel` | microsoft/power-platform-skills / `plugins/mobile-apps/skills/setup-datamodel` | - | - | - | - | dropped (see reviews/) |
| 124 | `social-listening-brief` | scrapecreators/social-media-research-skills / `skills/social-listening-brief` | MIT | C | `marketing/social` | N | sandbox + second review pending |
| 125 | `paid-ads-setup` | jeremybrasher/grokbot-skills / `collections/notfair/skills/paid-ads-setup` | - | - | - | - | dropped (see reviews/) |
| 126 | `brand-voice` | guia-matthieu/clawfu-skills / `skills/branding/brand-voice` | MIT | A | `marketing/brand` | N |  |
| 127 | `creator-profile-teardown` | scrapecreators/social-media-research-skills / `skills/creator-profile-teardown` | MIT | C | `marketing/social` | N | sandbox + second review pending |
| 128 | `customer-journey-mapping-workshop` | deanpeters/product-manager-skills / `plugins/pm-discover/skills/customer-journey-mapping-workshop` | CC-BY-NC-SA-4.0 | A | `product/research` | Y (CHANGES.md) |  |
| 129 | `amazon-price-tracker` | nexscope-ai/amazon-skills / `amazon-price-tracker` | MIT | A | `services/retail` | Y (CHANGES.md) | awaiting sign-off |
| 130 | `jobs-to-be-done` | owl-listener/designer-skills / `design-research/skills/jobs-to-be-done` | MIT | A | `product/research` | N |  |
| 131 | `remotion` | eigent-ai/agent-skills / `skills/image-and-video-generation/remotion` | Apache-2.0 | B | `design/motion` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 132 | `06-motion-design-ad` | akcodez/higgsfield-claude-skills / `06-motion-design-ad` | - | - | - | - | dropped (see reviews/) |
| 133 | `animation-vocabulary` | emilkowalski/skills / `skills/animation-vocabulary` | MIT | A | `design/motion` | Y (CHANGES.md) |  |
| 134 | `delight` | exiao/skills / `design/impeccable/commands/delight` | - | - | - | - | dropped (see reviews/) |
| 135 | `animation-principles` | owl-listener/designer-skills / `interaction-design/skills/animation-principles` | MIT | A | `design/motion` | N |  |
| 136 | `user-flow-diagram` | owl-listener/designer-skills / `prototyping-testing/skills/user-flow-diagram` | MIT | A | `product/design` | N |  |
| 137 | `user-persona` | owl-listener/designer-skills / `design-research/skills/user-persona` | MIT | A | `product/research` | N |  |
| 138 | `defold-docs-fetch` | indiesoftby/defold-agent-config / `.agents/skills/defold-docs-fetch` | CC0-1.0 | C | `engineering/games` | N | sandbox + second review pending |
| 139 | `pixel-art` | wanshuiyin/auto-claude-code-research-in-sleep / `skills/pixel-art` | MIT | A | `design/illustration` | N |  |
| 140 | `icon-system` | owl-listener/designer-skills / `design-systems/skills/icon-system` | MIT | A | `design/graphic` | N |  |
| 141 | `illustration-style` | owl-listener/designer-skills / `ui-design/skills/illustration-style` | MIT | A | `design/illustration` | N |  |
| 142 | `r-tidyverse-style` | posit-dev/skills / `r-lib/r-tidyverse-style` | MIT | A | `engineering/code-review` | N |  |
| 143 | `iso-figure` | mrbongoc/ai-iso-skill / `skills/iso-figure` | MIT | A | `design/illustration` | N |  |
| 144 | `cowork-folder-organizer` | onewave-ai/claude-skills / `cowork-folder-organizer` | MIT | A | `everyday/organising` | N |  |
| 145 | `pre-generation-check` | bitwize-music-studio/claude-ai-music-skills / `skills/pre-generation-check` | CC0-1.0 | A | `design/music-audio` | Y (CHANGES.md) |  |
| 146 | `image-prompt` | davidondrej/skills / `skills/image-prompt` | MIT | A | `design/illustration` | N |  |
| 147 | `docx-manipulation` | claude-office-skills/skills / `docx-manipulation` | MIT | B | `everyday/paperwork` | N | sandbox + second review pending |
| 148 | `skill-builder` | yusufkaraaslan/skill_seekers / `distribution/claude-plugin/skills/skill-builder` | MIT | C | `engineering/ml-ai` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 149 | `repurpose` | blotato-inc/blotato-skills / `blotato/skills/repurpose` | - | - | - | - | dropped (see reviews/) |
| 150 | `thumbnail` | exiao/skills / `video/thumbnail` | - | - | - | - | dropped (see reviews/) |
| 151 | `get-started` | mutonby/openshorts / `integrations/chatgpt-app/plugin/skills/get-started` | MIT | C | `design/photo-video` | N | sandbox + second review pending |
| 152 | `cloud-uploader` | bitwize-music-studio/claude-ai-music-skills / `skills/cloud-uploader` | CC0-1.0 | C | `design/music-audio` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 153 | `genre-creator` | bitwize-music-studio/claude-ai-music-skills / `skills/genre-creator` | CC0-1.0 | A | `design/music-audio` | N |  |
| 154 | `wjs-voicedrop-reading-aloud` | jianshuo/claude-skills / `wjs-voicedrop-reading-aloud` | MIT | C | `design/music-audio` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 155 | `scribiz` | illyism/seo-skills / `content/scribiz` | MIT | C | `media/creators` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 156 | `transcription-to-content` | guia-matthieu/clawfu-skills / `skills/audio/transcription-to-content` | MIT | A | `marketing/content` | Y (CHANGES.md) |  |
| 157 | `import-audio` | bitwize-music-studio/claude-ai-music-skills / `skills/import-audio` | CC0-1.0 | C | `design/music-audio` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 158 | `music-video` | bitwize-music-studio/claude-ai-music-skills / `skills/music-video` | CC0-1.0 | C | `design/music-audio` | N | sandbox + second review pending |
| 159 | `import-art` | bitwize-music-studio/claude-ai-music-skills / `skills/import-art` | CC0-1.0 | A | `design/music-audio` | N |  |
| 160 | `link-to-note` | ljyyano/skill-pack / `skills/link-to-note` | Apache-2.0 | C | `everyday/learning` | N | sandbox + second review pending |
| 161 | `composing-videos` | yikart/aitoearn / `project/aitoearn-backend/apps/aitoearn-ai/src/core/agent/skills/composing-videos` | MIT | A | `design/photo-video` | N | awaiting sign-off |
| 162 | `paper-slides` | wanshuiyin/auto-claude-code-research-in-sleep / `skills/paper-slides` | MIT | C | `design/presentations` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 163 | `wowerpoint` | thedotmack/claude-mem / `plugin/skills/wowerpoint` | Apache-2.0 | C | `design/presentations` | N | sandbox + second review pending |
| 164 | `vs-and-alternatives` | illyism/seo-skills / `seo/vs-and-alternatives` | MIT | A | `marketing/seo` | Y (CHANGES.md) | awaiting sign-off |
| 165 | `amazon-competitor-analysis` | nexscope-ai/amazon-skills / `amazon-competitor-analysis` | MIT | A | `marketing/performance` | N | awaiting sign-off |
| 166 | `firecrawl` | exiao/skills / `external-services/firecrawl` | - | - | - | - | dropped (see reviews/) |
| 167 | `google-ads-copy` | jeremybrasher/grokbot-skills / `collections/notfair/skills/google-ads-copy` | - | - | - | - | dropped (see reviews/) |
| 168 | `brainstorming-research-ideas` | orchestra-research/ai-research-skills / `21-research-ideation/brainstorming-research-ideas` | MIT | A | `education/researchers` | N |  |
| 169 | `amazon-display-ads` | nexscope-ai/amazon-skills / `amazon-display-ads` | MIT | A | `marketing/performance` | N | awaiting sign-off |
| 170 | `ads-copywriter` | claude-office-skills/skills / `ads-copywriter` | MIT | A | `marketing/performance` | Y (CHANGES.md) |  |
| 171 | `email-sequence-writer` | ryze-ai-adgent/marketing-engineering-skills / `skills/email-sequence-writer` | - | - | - | - | dropped (see reviews/) |
| 172 | `icp-research-assistant` | ryze-ai-adgent/marketing-engineering-skills / `skills/icp-research-assistant` | - | - | - | - | dropped (see reviews/) |
| 173 | `growth-skills` | ekinciio/saas-growth-marketing-skills / `skills/growth-skills` | MIT | A | `marketing/growth` | N | awaiting sign-off |
| 174 | `small-cap-growth-identifier` | yuping322/finskills / `China-market/small-cap-growth-identifier` | Apache-2.0 | A | `finance/investment-research` | Y (CHANGES.md) |  |
| 175 | `hunt-race-condition` | elementalsouls/claude-bughunter / `skills/hunt-race-condition` | - | - | - | - | rejected (see reviews/rejected/) |
| 176 | `prepare-regression` | trailofbits/skills / `plugins/regression-hunt/skills/prepare-regression` | CC-BY-SA-4.0 | A | `engineering/qa` | Y (CHANGES.md) |  |
| 177 | `git-workflow` | jezweb/claude-skills / `plugins/dev-tools/skills/git-workflow` | MIT | C | `engineering/devops` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 178 | `childhood` | thedotmack/claude-mem / `plugin/skills/childhood` | Apache-2.0 | A | `engineering/devops` | Y (CHANGES.md) | awaiting sign-off |
| 179 | `github-actions-gen` | laolaoshiren/claude-code-skills-zh / `skills/github-actions-gen` | MIT | A | `engineering/devops` | N |  |
| 180 | `response-coordinator` | guia-matthieu/clawfu-skills / `skills/crisis/response-coordinator` | MIT | A | `business/operations` | N |  |
| 181 | `choosing-streamlit-selection-widgets` | iusztinpaul/designing-real-world-ai-agents-workshop / `.agents/skills/developing-with-streamlit/skills/choosing-streamlit-selection-widgets` | MIT | A | `engineering/frontend` | N | awaiting sign-off |
| 182 | `nse-options` | taracodlabs/aiden / `skills/nse-options` | AGPL-3.0 | C | `finance/investment-research` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 183 | `concept-board-analyzer` | yuping322/finskills / `China-market/concept-board-analyzer` | Apache-2.0 | A | `finance/investment-research` | Y (CHANGES.md) |  |
| 184 | `cold-outreach-sequence` | brianrwagner/ai-marketing-skills / `cold-outreach-sequence` | MIT | A | `sales/sdr` | N | awaiting sign-off |
| 185 | `renewal-management` | guia-matthieu/clawfu-skills / `skills/customer-success/renewal-management` | MIT | A | `sales/success` | N | awaiting sign-off |
| 186 | `churn-prediction` | guia-matthieu/clawfu-skills / `skills/customer-success/churn-prediction` | MIT | A | `sales/success` | N | awaiting sign-off |
| 187 | `health-score-monitor` | guia-matthieu/clawfu-skills / `skills/customer-success/health-score-monitor` | MIT | A | `sales/success` | N | awaiting sign-off |
| 188 | `qbr-preparation` | guia-matthieu/clawfu-skills / `skills/customer-success/qbr-preparation` | MIT | A | `sales/success` | N | awaiting sign-off |
| 189 | `shopify-admin-promo-code-bulk-generator` | 40rty-ai/shopify-admin-skills / `skills/marketing/shopify-admin-promo-code-bulk-generator` | MIT | C | `marketing/performance` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 190 | `partner-with-admired` | kangarooking/buffett-letters-skill / `partner-with-admired` | MIT | A | `business/strategy` | N | awaiting sign-off |
| 191 | `chief-strategy-officer` | cbrock84/headcount / `plugins/corporate-strategy/skills/chief-strategy-officer` | MIT | A | `business/strategy` | N | awaiting sign-off |
| 192 | `block-deal-monitor` | yuping322/finskills / `China-market/block-deal-monitor` | Apache-2.0 | A | `finance/investment-research` | Y (CHANGES.md) | awaiting sign-off |
| 193 | `amazon-memo` | magnus919/agent-skills / `amazon-memo` | MIT | A | `business/strategy` | N | awaiting sign-off |
| 194 | `saas-idea-validator` | cbrock84/headcount / `plugins/executive/skills/saas-idea-validator` | MIT | A | `business/strategy` | N |  |
| 195 | `summarize-meeting` | phuryn/pm-skills / `pm-execution/skills/summarize-meeting` | MIT | A | `business/project-management` | N |  |
| 196 | `meeting-notes-to-tasks` | developersglobal/ai-agent-skills / `skills/meeting-notes-to-tasks` | MIT | A | `business/project-management` | Y (CHANGES.md) |  |
| 197 | `ln-12-product-requirements-builder` | levnikolaevich/claude-code-skills / `plugins/product-discovery-suite/skills/ln-12-product-requirements-builder` | MIT | A | `product/pm` | N |  |
| 198 | `investigate-process` | microsoft/power-platform-skills / `plugins/process-intelligence/skills/investigate-process` | MIT | A | `data/analyst` | Y (CHANGES.md) |  |
| 199 | `sequential-thinking` | secondsky/claude-skills / `plugins/sequential-thinking/skills/sequential-thinking` | MIT | A | `engineering/ml-ai` | N |  |
| 200 | `nw-agent-creation-workflow` | nwave-ai/nwave / `nWave/skills/nw-agent-creation-workflow` | MIT | A | `engineering/ml-ai` | N |  |
| 201 | `market-gap-analysis` | nexscope-ai/ecommerce-skills / `market-gap-analysis` | MIT | A | `business/strategy` | Y (CHANGES.md) |  |
| 202 | `agency-testing-workflow-optimizer` | webwakahub/manus-agency-skills / `agency-testing-workflow-optimizer` | - | - | - | - | dropped (see reviews/) |
| 203 | `offensive-dependency-confusion` | snailsploit/claude-red / `Skills/supply-chain/offensive-dependency-confusion` | - | - | - | - | rejected (see reviews/rejected/) |
| 204 | `offensive-initial-access` | snailsploit/claude-red / `Skills/infrastructure/offensive-initial-access` | - | - | - | - | rejected (see reviews/rejected/) |
| 205 | `shopify-admin-inventory-transfer-between-locations` | 40rty-ai/shopify-admin-skills / `skills/merchandising/shopify-admin-inventory-transfer-between-locations` | MIT | C | `business/procurement` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 206 | `gws-workflow-meeting-prep` | googleworkspace/cli / `skills/gws-workflow-meeting-prep` | Apache-2.0 | C | `business/admin` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 207 | `triage-inbox` | pedrohcgs/claude-code-my-workflow / `.claude/skills/triage-inbox` | MIT | C | `education/higher-ed` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 208 | `md-to-office` | claude-office-skills/skills / `md-to-office` | MIT | A | `everyday/paperwork` | Y (CHANGES.md) |  |
| 209 | `office-to-md` | claude-office-skills/skills / `office-to-md` | MIT | A | `everyday/paperwork` | Y (CHANGES.md) |  |
| 210 | `shopify-admin-payout-reconciliation` | 40rty-ai/shopify-admin-skills / `skills/finance/shopify-admin-payout-reconciliation` | MIT | C | `finance/accounting` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 211 | `financial-modeling` | claude-office-skills/skills / `financial-modeling` | MIT | A | `finance/fpa` | Y (CHANGES.md) |  |
| 212 | `reverse-dcf` | openminis/minisskills / `reverse-dcf` | MIT | A | `finance/investment-research` | Y (CHANGES.md) |  |
| 213 | `financial-model` | inbharatai/claude-skills / `skills/financial-model` | MIT | A | `finance/fpa` | Y (CHANGES.md) |  |
| 214 | `cash-flow-forecaster` | onewave-ai/claude-skills / `cash-flow-forecaster` | MIT | A | `finance/fpa` | Y (CHANGES.md) |  |
| 215 | `oversight-team` | mvschwarz/openrig / `packages/daemon/specs/agents/shared/skills/pods/oversight-team` | Apache-2.0 | A | `engineering/devops` | N |  |
| 216 | `hunt-dispatch` | elementalsouls/claude-bughunter / `skills/hunt-dispatch` | - | - | - | - | rejected (see reviews/rejected/) |
| 217 | `nw-document` | nwave-ai/nwave / `nWave/skills/nw-document` | MIT | A | `media/technical-writing` | N |  |
| 218 | `metadata-optimization` | exiao/skills / `app-store/aso/metadata-optimization` | - | - | - | - | dropped (see reviews/) |
| 219 | `on-page` | illyism/seo-skills / `seo/on-page` | MIT | C | `marketing/seo` | N | sandbox + second review pending |
| 220 | `thermo-nuclear-review` | michael-denyer/pstack-claude / `plugins/pstack/skills/thermo-nuclear-review` | MIT | A | `engineering/code-review` | Y (CHANGES.md) |  |
| 221 | `skill-audit` | softspark/ai-toolkit / `app/skills/skill-audit` | Apache-2.0 | A | `engineering/security` | Y (CHANGES.md) |  |
| 222 | `perf-astro` | tech-leads-club/agent-skills / `packages/skills-catalog/skills/(performance)/perf-astro` | CC-BY-4.0 | A | `engineering/frontend` | N |  |
| 223 | `antfu-repo-security` | antfu/skills / `skills/antfu-repo-security` | MIT | C | `engineering/security` | N | sandbox + second review pending |
| 224 | `panel-review` | trailofbits/skills / `plugins/code-improver/tests/fixtures/review-panel/skills/panel-review` | CC-BY-SA-4.0 | A | `engineering/code-review` | N | awaiting sign-off |
| 225 | `figure-it-out` | michael-denyer/pstack-claude / `plugins/pstack/skills/figure-it-out` | MIT | A | `engineering/architecture` | Y (CHANGES.md) |  |
| 226 | `accessibility-test-plan` | owl-listener/designer-skills / `prototyping-testing/skills/accessibility-test-plan` | MIT | A | `product/research` | N |  |
| 227 | `gws-gmail-read` | googleworkspace/cli / `skills/gws-gmail-read` | Apache-2.0 | C | `business/admin` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 228 | `lambchat-research` | yanyutin753/lambchat / `src/infra/onboarding/skills/lambchat-research` | MIT | A | `education/researchers` | Y (CHANGES.md) |  |
| 229 | `investment-memo` | claude-office-skills/skills / `investment-memo` | MIT | A | `finance/investment-research` | Y (CHANGES.md) |  |
| 230 | `wjs-trading-diary` | jianshuo/claude-skills / `wjs-trading-diary` | MIT | A | `finance/investment-research` | N | awaiting sign-off |
| 231 | `research-deep` | weizhena/deep-research-skills / `skills/research-codex-en/research-deep` | MIT | A | `data/analyst` | Y (CHANGES.md) |  |
| 232 | `nw-code-analysis-port` | nwave-ai/nwave / `nWave/skills/nw-code-analysis-port` | MIT | A | `engineering/code-review` | N |  |
| 233 | `output-mode` | softspark/ai-toolkit / `app/skills/output-mode` | Apache-2.0 | A | `everyday/writing-help` | Y (CHANGES.md) |  |
| 234 | `cowork-home-inventory` | onewave-ai/claude-skills / `cowork-home-inventory` | MIT | A | `everyday/home` | Y (CHANGES.md) |  |
| 235 | `cowork-medical-bill-auditor` | onewave-ai/claude-skills / `cowork-medical-bill-auditor` | MIT | A | `health/patients` | Y (CHANGES.md) |  |
| 236 | `template-skill` | mrgoonie/claudekit-skills / `.claude/skills/template-skill` | - | - | - | - | dropped (see reviews/) |
| 237 | `paper-write` | wanshuiyin/auto-claude-code-research-in-sleep / `skills/skills-codex-claude-review/paper-write` | MIT | C | `education/researchers` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 238 | `task-planning` | paperclipai/paperclip / `packages/skills-catalog/catalog/bundled/paperclip-operations/task-planning` | MIT | A | `business/project-management` | N | awaiting sign-off |
| 239 | `offensive-ai-security` | snailsploit/claude-red / `Skills/ai/offensive-ai-security` | - | - | - | - | rejected (see reviews/rejected/) |
| 240 | `serverless-modal` | wanshuiyin/auto-claude-code-research-in-sleep / `skills/serverless-modal` | MIT | C | `engineering/ml-ai` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 241 | `run-experiment` | wanshuiyin/auto-claude-code-research-in-sleep / `skills/run-experiment` | MIT | C | `engineering/ml-ai` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 242 | `qzcli` | wanshuiyin/auto-claude-code-research-in-sleep / `skills/qzcli` | - | - | - | - | dropped (see reviews/) |
| 243 | `automate-me` | michael-denyer/pstack-claude / `plugins/pstack/skills/automate-me` | MIT | A | `engineering/ml-ai` | Y (CHANGES.md) | awaiting sign-off |
| 244 | `offensive-exploit-dev-course` | snailsploit/claude-red / `Skills/exploit-dev/offensive-exploit-dev-course` | - | - | - | - | rejected (see reviews/rejected/) |
| 245 | `voice-ai-integration` | abcnuts/manus-skills / `skills/integration-skills/voice-ai-integration` | - | - | - | - | dropped (see reviews/) |
| 246 | `live-polls` | phuryn/pm-skills / `pm-execution/skills/live-polls` | MIT | C | `people/learning-dev` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 247 | `pua` | 0x43e96f/skills / `pua` | - | - | - | - | dropped (see reviews/) |
| 248 | `saudi-pay` | moshe-ship/hurmoz / `saudi-pay` | MIT | C | `engineering/backend` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 249 | `ssrf-oob` | forefy/.context / `skills/applicative-pentest/ssrf-oob` | - | - | - | - | rejected (see reviews/rejected/) |
| 250 | `no-comments` | michael-denyer/pstack-claude / `plugins/pstack/skills/no-comments` | MIT | A | `engineering/code-review` | N | awaiting sign-off |
| 251 | `multiplayer-sync` | jame581/godotprompter / `skills/multiplayer-sync` | MIT | A | `engineering/games` | N | awaiting sign-off |
| 252 | `clarion-sec-research` | zocomputer/skills / `External/clarion-sec-research` | - | - | - | - | dropped (see reviews/) |
| 253 | `legal-work-plugin` | eigent-ai/agent-skills / `skills/pdf-and-documents/legal-work-plugin` | Apache-2.0 | A | `legal/contracts` | N | awaiting sign-off |
| 254 | `vulnerability-scanning` | secondsky/claude-skills / `plugins/vulnerability-scanning/skills/vulnerability-scanning` | MIT | A | `engineering/security` | N |  |
| 255 | `app-store-submission-packager` | abcnuts/manus-skills / `app-store-submission-packager` | - | - | - | - | dropped (see reviews/) |
| 256 | `privacy-policy` | phuryn/pm-skills / `pm-toolkit/skills/privacy-policy` | MIT | A | `legal/privacy` | N |  |
| 257 | `gdpr-compliance` | guia-matthieu/clawfu-skills / `skills/legal/gdpr-compliance` | MIT | A | `legal/privacy` | N |  |
| 258 | `claude-for-legal` | eigent-ai/agent-skills / `skills/pdf-and-documents/claude-for-legal` | Apache-2.0 | A | `legal/privacy` | Y (CHANGES.md) | awaiting sign-off |
| 259 | `parasite-and-pr` | illyism/seo-skills / `marketing/parasite-and-pr` | MIT | A | `marketing/seo` | N | awaiting sign-off |
| 260 | `prior-art-search` | wanshuiyin/auto-claude-code-research-in-sleep / `skills/prior-art-search` | MIT | A | `legal/ip` | N | awaiting sign-off |
| 261 | `patent-novelty-check` | wanshuiyin/auto-claude-code-research-in-sleep / `skills/patent-novelty-check` | MIT | A | `legal/ip` | Y (CHANGES.md) | awaiting sign-off |
| 262 | `zoomeye-org-search` | knownsec/security-skills / `zoomeye-org-search` | MIT | C | `engineering/security` | N | sandbox + second review pending |
| 263 | `sentence-transformers` | orchestra-research/ai-research-skills / `15-rag/sentence-transformers` | MIT | A | `engineering/ml-ai` | Y (CHANGES.md) |  |
| 264 | `obsidian` | taracodlabs/aiden / `skills/obsidian` | - | - | - | - | dropped (see reviews/) |
| 265 | `intellectual-property` | cbrock84/headcount / `plugins/legal-risk/skills/intellectual-property` | MIT | A | `legal/ip` | Y (CHANGES.md) |  |
| 266 | `recon` | raddue/crucible / `skills/recon` | MIT | A | `engineering/code-review` | Y (CHANGES.md) | awaiting sign-off |
| 267 | `ctf-writeup` | ljagiello/ctf-skills / `ctf-writeup` | MIT | A | `engineering/security` | N |  |
| 268 | `case-study-builder` | brianrwagner/ai-marketing-skills / `case-study-builder` | MIT | A | `marketing/content` | Y (CHANGES.md) |  |
| 269 | `charter` | sno-ai/agent-skills / `plugins/sno-agent-skills-standalone/skills/charter` | Apache-2.0 | B | `business/project-management` | N | sandbox + second review pending |
| 270 | `review-a-skill` | moizibnyousaf/ai-agent-skills / `skills/review-a-skill` | MIT | C | `engineering/code-review` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 271 | `bro` | michael-denyer/pstack-claude / `plugins/pstack/skills/bro` | MIT | A | `everyday/writing-help` | N |  |
| 272 | `100x-setup` | deadinternetstudios/100x-engineer-skill / `plugins/100x/skills/100x-setup` | MIT | A | `engineering/devops` | N | awaiting sign-off |
| 273 | `template` | guanyang/open-agent-hub / `template` | - | - | - | - | dropped (see reviews/) |
| 274 | `zo-for-each-line` | zocomputer/skills / `Official/zo-for-each-line` | MIT | A | `engineering/data-eng` | N | awaiting sign-off |
| 275 | `session-card-broken` | jame581/godotprompter / `scripts/fixtures/session-card-broken` | - | - | - | - | dropped (see reviews/) |
| 276 | `openclaw-session-cleaner` | chujianyun/skills / `skills/openclaw-session-cleaner` | CC-BY-NC-SA-4.0 | A | `engineering/devops` | Y (CHANGES.md) | awaiting sign-off |
| 277 | `session-card-oversized` | jame581/godotprompter / `scripts/fixtures/session-card-oversized` | - | - | - | - | dropped (see reviews/) |
| 278 | `session-retro` | arman-kudaibergenov/1c-ai-development-kit / `.claude/skills/session-retro` | AGPL-3.0 | A | `engineering/eng-management` | N |  |
| 279 | `session-brain` | ar9av/obsidian-wiki / `skills/session-brain` | MIT | A | `engineering/fullstack` | N | awaiting sign-off |
| 280 | `error-recovery` | aden-hive/hive / `core/framework/skills/_default_skills/error-recovery` | Apache-2.0 | A | `engineering/devops` | Y (CHANGES.md) |  |
| 281 | `medplum-rules` | softspark/ai-toolkit / `app/skills/medplum-rules` | Apache-2.0 | A | `engineering/backend` | N |  |
| 282 | `git-worktree` | davidondrej/skills / `skills/git-worktree` | MIT | A | `engineering/devops` | Y (CHANGES.md) |  |
| 283 | `ask-sonner` | emilkowalski/skills / `skills/ask-sonner` | MIT | A | `engineering/frontend` | Y (CHANGES.md) |  |
| 284 | `phantom-camera` | jame581/godotprompter / `skills/phantom-camera` | MIT | A | `engineering/games` | N |  |
| 285 | `wot` | aibtcdev/skills / `wot` | - | - | - | - | dropped (see reviews/) |
| 286 | `go-defensive-coding` | eduardo-sl/go-agent-skills / `skills/(safety)/go-defensive-coding` | MIT | A | `engineering/backend` | N |  |
| 287 | `graviola-go-to-market` | heuv-technologies/graviola-skills / `plugins/graviola/skills/graviola-go-to-market` | - | - | - | - | dropped (see reviews/) |
| 288 | `cross-host-rig-commands` | mvschwarz/openrig / `packages/daemon/specs/agents/shared/skills/core/cross-host-rig-commands` | Apache-2.0 | A | `engineering/devops` | N | awaiting sign-off |
| 289 | `questions-are-not-instructions` | ntcoding/claude-skillz / `questions-are-not-instructions` | - | - | - | - | dropped (see reviews/) |
| 290 | `skill-feedback-writer` | topoteretes/cognee / `examples/demos/feedback/skill_feedback_loop/skills/skill-feedback-writer` | Apache-2.0 | A | `engineering/ml-ai` | N |  |
| 291 | `inbound-lead-qualifier` | onewave-ai/claude-skills / `inbound-lead-qualifier` | MIT | A | `sales/sdr` | N |  |
| 292 | `critical-peer-personality` | ntcoding/claude-skillz / `critical-peer-personality` | - | - | - | - | dropped (see reviews/) |
| 293 | `requesthunt` | resciencelab/opc-skills / `skills/requesthunt` | Apache-2.0 | C | `product/research` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 294 | `utility-pm-skill-iterate` | product-on-purpose/pm-skills / `skills/utility-pm-skill-iterate` | Apache-2.0 | A | `engineering/ml-ai` | Y (CHANGES.md) |  |
| 295 | `golang-naming` | samber/cc-skills-golang / `skills/golang-naming` | MIT | A | `engineering/backend` | N |  |
| 296 | `rag-eval` | glebis/claude-skills / `rag-eval` | MIT | B | `engineering/ml-ai` | N | sandbox + second review pending |
| 297 | `trail-checkin` | glebis/claude-skills / `trail-checkin` | MIT | B | `everyday/organising` | N | sandbox + second review pending |
| 298 | `devils-advocate` | pedrohcgs/claude-code-my-workflow / `.agents/skills/devils-advocate` | MIT | A | `education/teachers` | Y (CHANGES.md) |  |
| 299 | `pedagogy-review` | pedrohcgs/claude-code-my-workflow / `.agents/skills/pedagogy-review` | MIT | A | `education/teachers` | Y (CHANGES.md) |  |
| 300 | `respond-to-eval` | pedrohcgs/claude-code-my-workflow / `.agents/skills/respond-to-eval` | MIT | A | `education/teachers` | Y (CHANGES.md) |  |
| 301 | `scaffold-exercises` | pedrohcgs/claude-code-my-workflow / `.agents/skills/scaffold-exercises` | MIT | A | `education/teachers` | Y (CHANGES.md) |  |
| 302 | `generating-practice-questions` | https-deeplearning-ai/sc-agent-skills-files / `L4/custom_skills/generating-practice-questions` | - | - | - | - | dropped (see reviews/) |
| 303 | `brainstorm-okrs` | phuryn/pm-skills / `pm-execution/skills/brainstorm-okrs` | MIT | A | `product/pm` | Y (CHANGES.md) |  |
| 304 | `observability-design` | owl-listener/ai-design-skills / `claude-plugin/design-agent-orchestration/skills/observability-design` | MIT | A | `engineering/devops` | N |  |
| 305 | `learning-path` | inbharatai/claude-skills / `skills/learning-path` | MIT | A | `education/instructional-design` | Y (CHANGES.md) |  |
| 306 | `graphql-builder` | inbharatai/claude-skills / `skills/graphql-builder` | MIT | A | `engineering/backend` | Y (CHANGES.md) |  |
| 307 | `math-intuition-builder` | parcadei/continuous-claude-v3 / `.claude/skills/math/math-intuition-builder` | MIT | A | `education/tutors` | N |  |
| 308 | `saas-landing-builder` | ekinciio/saas-growth-marketing-skills / `skills/saas-landing-builder` | MIT | C | `marketing/growth` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 309 | `socratic-tutor` | janestreet/agent_skills / `socratic-tutor` | MIT | A | `education/tutors` | N |  |
| 310 | `karpathy-education-first` | learnprompt/andrej-karpathy-skills / `karpathy-education-first` | MIT | A | `education/instructional-design` | N |  |
| 311 | `docker-debugger` | onewave-ai/claude-skills / `docker-debugger` | MIT | A | `engineering/devops` | N |  |
| 312 | `agency-engineering-technical-writer` | webwakahub/manus-agency-skills / `agency-engineering-technical-writer` | - | - | - | - | dropped (see reviews/) |
| 313 | `not-your-babysitter` | tech-leads-club/agent-skills / `packages/skills-catalog/skills/(development)/not-your-babysitter` | CC-BY-4.0 | A | `engineering/ml-ai` | N |  |
| 314 | `readwise-cli` | iusztinpaul/ai-research-os-workshop / `plugins/ai-research-os/skills/readwise-cli` | MIT | C | `everyday/learning` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 315 | `reading-metaskill` | kangarooking/cangjie-skill / `dist/naval-almanack-pack/reading-metaskill` | MIT | A | `everyday/learning` | N |  |
| 316 | `ielts-reading` | yanzhanlin/ielts-claude-skills / `ielts-reading` | MIT | A | `education/students` | N |  |
| 317 | `reading-receipt` | kazukinagata/shinkoku / `skills/reading-receipt` | MIT | A | `finance/accounting` | Y (CHANGES.md) |  |
| 318 | `reading-withholding` | kazukinagata/shinkoku / `skills/reading-withholding` | MIT | A | `finance/tax` | Y (CHANGES.md) |  |
| 319 | `reading-deduction-cert` | kazukinagata/shinkoku / `skills/reading-deduction-cert` | MIT | A | `finance/tax` | Y (CHANGES.md) |  |
| 320 | `pr-improver` | trailofbits/skills / `plugins/code-improver/skills/pr-improver` | - | - | - | - | dropped (see reviews/) |
| 321 | `skill-improver` | trailofbits/skills / `plugins/code-improver/skills/skill-improver` | - | - | - | - | dropped (see reviews/) |
| 322 | `code-improver` | trailofbits/skills / `plugins/code-improver/skills/code-improver` | - | - | - | - | dropped (see reviews/) |
| 323 | `plan-review` | mvschwarz/openrig / `packages/daemon/specs/agents/shared/skills/pm/plan-review` | Apache-2.0 | A | `product/pm` | N | awaiting sign-off |
| 324 | `amazon-profit-analyzer` | nexscope-ai/amazon-skills / `amazon-profit-analyzer` | MIT | A | `services/retail` | Y (CHANGES.md) | awaiting sign-off |
| 325 | `amazon-shipping-calculator` | nexscope-ai/amazon-skills / `amazon-shipping-calculator` | MIT | A | `services/retail` | Y (CHANGES.md) | awaiting sign-off |
| 326 | `nw-diverge` | nwave-ai/nwave / `nWave/skills/nw-diverge` | MIT | A | `product/pm` | N | awaiting sign-off |
| 327 | `failure-recovery` | owl-listener/ai-design-skills / `claude-plugin/design-agent-orchestration/skills/failure-recovery` | MIT | A | `engineering/ml-ai` | N | awaiting sign-off |
| 328 | `agent-notes` | cherryhq/cherry-studio / `.agents/skills/agent-notes` | - | - | - | - | dropped (see reviews/) |
| 329 | `rigor-reviewer` | orchestra-research/ai-research-skills / `22-agent-native-research-artifact/rigor-reviewer` | MIT | A | `education/researchers` | N | awaiting sign-off |
| 330 | `db-load-cf` | arman-kudaibergenov/1c-ai-development-kit / `.claude/skills/db-load-cf` | - | - | - | - | dropped (see reviews/) |
| 331 | `db-load-xml` | arman-kudaibergenov/1c-ai-development-kit / `.claude/skills/db-load-xml` | - | - | - | - | dropped (see reviews/) |
| 332 | `db-load-git` | arman-kudaibergenov/1c-ai-development-kit / `.claude/skills/db-load-git` | - | - | - | - | dropped (see reviews/) |
| 333 | `site-visit-report` | alpacalabsllc/skills-for-architects / `skills/site-visit-report` | MIT | A | `built/architecture` | Y (CHANGES.md) | awaiting sign-off |
| 334 | `om-auto-sec-report` | open-mercato/skills / `skills/om-auto-sec-report` | - | - | - | - | dropped (see reviews/) |
| 335 | `cos-watch` | sno-ai/agent-skills / `skills/T-delegation-and-work-orders/cos/skills/cos-watch` | - | - | - | - | dropped (see reviews/) |
| 336 | `etsy-competitor-analysis` | nexscope-ai/ecommerce-skills / `etsy-competitor-analysis` | MIT | A | `business/small-business` | Y (CHANGES.md) | awaiting sign-off |
| 337 | `scienceworld-circuit-builder` | zjunlp/skillnet / `experiments/src/skills/scienceworld/scienceworld-circuit-builder` | MIT | A | `science-eng/electrical` | N | awaiting sign-off |
| 338 | `scienceworld-object-selector` | zjunlp/skillnet / `experiments/src/skills/scienceworld/scienceworld-object-selector` | MIT | A | `science-eng/lab` | N | awaiting sign-off |
| 339 | `scienceworld-circuit-connector` | zjunlp/skillnet / `experiments/src/skills/scienceworld/scienceworld-circuit-connector` | MIT | A | `science-eng/electrical` | N | awaiting sign-off |
| 340 | `scienceworld-conductivity-tester` | zjunlp/skillnet / `experiments/src/skills/scienceworld/scienceworld-conductivity-tester` | MIT | A | `science-eng/electrical` | N | awaiting sign-off |
| 341 | `thunderwave` | hmbown/wizards-of-the-ghosts / `generated/hermes/containment-and-intervention/thunderwave` | - | - | - | - | dropped (see reviews/) |
| 342 | `prompt-guard` | orchestra-research/ai-research-skills / `07-safety-alignment/prompt-guard` | MIT | A | `engineering/security` | N | awaiting sign-off |
| 343 | `shopify-admin-checkout-abandonment-report` | 40rty-ai/shopify-admin-skills / `skills/conversion-optimization/shopify-admin-checkout-abandonment-report` | MIT | C | `marketing/growth` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 344 | `kotlin-patterns` | softspark/ai-toolkit / `app/skills/kotlin-patterns` | Apache-2.0 | A | `engineering/backend` | N | awaiting sign-off |
| 345 | `okx-verifiable-dex-token` | internet-court/internet-court-skill / `vendored/primus/onchainos-verifiable-skills/skills/okx-verifiable-dex-token` | - | - | - | - | dropped (see reviews/) |
| 346 | `diagnose-flow` | microsoft/power-platform-skills / `plugins/power-automate/skills/diagnose-flow` | MIT | C | `business/operations` | N | sandbox + second review pending |
| 347 | `ecosystem` | glebis/claude-skills / `ecosystem` | - | - | - | - | dropped (see reviews/) |
| 348 | `env-setup-wizard` | onewave-ai/claude-skills / `env-setup-wizard` | MIT | A | `engineering/fullstack` | N | awaiting sign-off |
| 349 | `open-wrap-url` | microsoft/power-platform-skills / `plugins/mobile-apps/skills/open-wrap-url` | - | - | - | - | dropped (see reviews/) |
| 350 | `list-connections` | microsoft/power-platform-skills / `plugins/code-apps/skills/list-connections` | MIT | C | `engineering/fullstack` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 351 | `browse-flows` | microsoft/power-platform-skills / `plugins/power-automate/skills/browse-flows` | MIT | C | `business/operations` | N | sandbox + second review pending |
| 352 | `rules` | code-yeongyu/oh-my-openagent / `packages/omo-codex/plugin/components/rules/skills/rules` | - | - | - | - | dropped (see reviews/) |
| 353 | `karpathy-practice-environments` | learnprompt/andrej-karpathy-skills / `karpathy-practice-environments` | MIT | A | `engineering/ml-ai` | N | awaiting sign-off |
| 354 | `setting-up-streamlit-environment` | iusztinpaul/designing-real-world-ai-agents-workshop / `.agents/skills/developing-with-streamlit/skills/setting-up-streamlit-environment` | - | - | - | - | dropped (see reviews/) |
| 355 | `claude-md-writer` | onewave-ai/claude-skills / `claude-md-writer` | MIT | A | `engineering/code-review` | N |  |
| 356 | `codebase-documenter` | mhattingpete/claude-skills-marketplace / `productivity-skills-plugin/skills/codebase-documenter` | Apache-2.0 | A | `media/technical-writing` | N |  |
| 357 | `analyzing-projects` | cloudai-x/claude-workflow-v2 / `skills/analyzing-projects` | MIT | A | `engineering/architecture` | N |  |
| 358 | `gcp-architect` | inbharatai/claude-skills / `skills/gcp-architect` | MIT | A | `engineering/devops` | N | awaiting sign-off |
| 359 | `project-docs` | jezweb/claude-skills / `plugins/dev-tools/skills/project-docs` | MIT | A | `media/technical-writing` | N |  |
| 360 | `seo-keyword-cluster-builder` | secondsky/claude-skills / `plugins/seo-keyword-cluster-builder/skills/seo-keyword-cluster-builder` | MIT | A | `marketing/seo` | N |  |
| 361 | `backend-development` | moizibnyousaf/ai-agent-skills / `skills/backend-development` | MIT | A | `engineering/backend` | N | awaiting sign-off |
| 362 | `navigation-patterns` | owl-listener/designer-skills / `interaction-design/skills/navigation-patterns` | MIT | A | `product/design` | N |  |
| 363 | `gstack-plan` | garrytan/gstack / `qm/sandbox/skills/gstack-plan` | MIT | A | `engineering/code-review` | N |  |
| 364 | `r-package-development` | posit-dev/skills / `r-lib/r-package-development` | MIT | A | `data/scientist` | N |  |
| 365 | `ux-design-systems` | hoodini/ai-agents-skills / `skills/ux-design-systems` | - | - | - | - | dropped (see reviews/) |
| 366 | `bun-cloudflare-workers` | secondsky/claude-skills / `plugins/bun/skills/bun-cloudflare-workers` | MIT | C | `engineering/backend` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 367 | `karpathy-idea-files` | learnprompt/andrej-karpathy-skills / `karpathy-idea-files` | MIT | A | `engineering/ml-ai` | N |  |
| 368 | `grill-the-brief` | onewave-ai/claude-skills / `grill-the-brief` | MIT | A | `product/pm` | N |  |
| 369 | `sibling-sweep` | kajisho5/ffmpeg-skill / `.claude/skills/sibling-sweep` | MIT | A | `engineering/qa` | N |  |
| 370 | `mocktail` | evanca/flutter-ai-rules / `skills/mocktail` | MIT | A | `engineering/qa` | N |  |
| 371 | `15-real-estate` | akcodez/higgsfield-claude-skills / `15-real-estate` | - | - | - | - | dropped (see reviews/) |
| 372 | `mockito` | evanca/flutter-ai-rules / `skills/mockito` | MIT | A | `engineering/qa` | N |  |
| 373 | `test-strategy` | jeremybrasher/grokbot-skills / `collections/great-cto/skills/test-strategy` | - | - | - | - | dropped (see reviews/) |
| 374 | `notion-databases` | devin-axis/ipollowork / `plugins/notion/business/skills/notion-databases` | - | - | - | - | dropped (see reviews/) |
| 375 | `islamic-finance` | moshe-ship/hurmoz / `islamic-finance` | MIT | C | `finance/accounting` | N | sandbox + second review pending |
| 376 | `100x-grind` | deadinternetstudios/100x-engineer-skill / `plugins/100x/skills/100x-grind` | MIT | A | `engineering/code-review` | N |  |
| 377 | `paperclip-board` | paperclipai/paperclip / `skills/paperclip-board` | MIT | C | `business/operations` | N | sandbox + second review pending |
| 378 | `alfworld-receptacle-operator` | zjunlp/skillnet / `experiments/src/skills/alfworld/alfworld-receptacle-operator` | MIT | A | `engineering/ml-ai` | N |  |
| 379 | `cozy-wholesome-mood` | arjun988/blender-skills / `.claude/skills/cozy-wholesome-mood` | MIT | A | `design/graphic` | N |  |
| 380 | `dream-surreal-mood` | arjun988/blender-skills / `.claude/skills/dream-surreal-mood` | MIT | A | `design/graphic` | N |  |
| 381 | `dark-gritty-mood` | arjun988/blender-skills / `.claude/skills/dark-gritty-mood` | MIT | A | `design/graphic` | N |  |
| 382 | `true-strike` | hmbown/wizards-of-the-ghosts / `generated/hermes/investigation-and-preparation/true-strike` | CC0-1.0 | A | `engineering/qa` | N |  |
| 383 | `wjs-auditing-paper-trades` | jianshuo/claude-skills / `wjs-auditing-paper-trades` | MIT | A | `finance/investment-research` | Y (CHANGES.md) |  |
| 384 | `sec-edgar` | barrios88/barrios-skills / `skills/research-tools/sec-edgar` | MIT | C | `finance/investment-research` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 385 | `hyperframes-local-promo` | onewave-ai/claude-skills / `hyperframes-local-promo` | MIT | A | `design/motion` | N |  |
| 386 | `job-profitability-analyzer` | onewave-ai/claude-skills / `job-profitability-analyzer` | MIT | A | `finance/accounting` | Y (CHANGES.md) |  |
| 387 | `validate-album` | bitwize-music-studio/claude-ai-music-skills / `skills/validate-album` | CC0-1.0 | A | `design/music-audio` | N | awaiting sign-off |
| 388 | `cowork-data-room-builder` | onewave-ai/claude-skills / `cowork-data-room-builder` | MIT | A | `business/founder` | N | awaiting sign-off |
| 389 | `research-mastery` | softspark/ai-toolkit / `app/skills/research-mastery` | Apache-2.0 | A | `engineering/fullstack` | N | awaiting sign-off |
| 390 | `nw-at-completeness-check` | nwave-ai/nwave / `nWave/skills/nw-at-completeness-check` | MIT | A | `engineering/qa` | N | awaiting sign-off |
| 391 | `fact-check-workflow` | jamditis/claude-skills-journalism / `journalism-core/skills/fact-check-workflow` | MIT | A | `media/journalism` | N | awaiting sign-off |
| 392 | `researchers-journalism` | bitwize-music-studio/claude-ai-music-skills / `skills/researchers-journalism` | CC0-1.0 | A | `media/journalism` | N | awaiting sign-off |
| 393 | `meeting-transcript-actions` | jamditis/claude-skills-journalism / `journalism-core/skills/meeting-transcript-actions` | MIT | A | `media/journalism` | N | awaiting sign-off |
| 394 | `effective-agent-skills` | davidondrej/skills / `skills/effective-agent-skills` | MIT | A | `engineering/ml-ai` | N | awaiting sign-off |
| 395 | `adding-cli-command` | https-deeplearning-ai/sc-agent-skills-files / `L6/.claude/skills/adding-cli-command` | - | - | - | - | dropped (see reviews/) |
| 396 | `check-links` | wesammustafa/claude-code-quest / `solutions/i-capstone/dot-claude/skills/check-links` | PolyForm-Noncommercial-1.0.0 | B | `media/technical-writing` | N | sandbox + second review pending |
| 397 | `writing-guidelines` | rohitg00/pro-workflow / `skills/writing-guidelines` | - | - | - | - | dropped (see reviews/) |
| 398 | `defold-shaders-editing` | indiesoftby/defold-agent-config / `.agents/skills/defold-shaders-editing` | CC0-1.0 | A | `engineering/games` | N | awaiting sign-off |
| 399 | `codex` | glebis/claude-skills / `codex` | MIT | C | `engineering/code-review` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 400 | `landing-page` | emotixco/claude-skills-founder / `plugin/skills/landing-page` | MIT | A | `media/copywriting` | Y (CHANGES.md) | awaiting sign-off |
| 401 | `antislop-copywriting` | miqdadbadjuber/anti-slop / `skills/antislop-copywriting` | MIT | A | `media/copywriting` | N | awaiting sign-off |
| 402 | `landing-page-optimizer` | guia-matthieu/clawfu-skills / `skills/content/landing-page-optimizer` | MIT | A | `media/copywriting` | Y (CHANGES.md) | awaiting sign-off |
| 403 | `understand-customers` | illyism/seo-skills / `copywriting/understand-customers` | MIT | A | `media/copywriting` | N | awaiting sign-off |
| 404 | `conversion-copywriting` | guia-matthieu/clawfu-skills / `skills/content/conversion-copywriting` | MIT | A | `media/copywriting` | Y (CHANGES.md) | awaiting sign-off |
| 405 | `product-description-generator` | nexscope-ai/ecommerce-skills / `product-description-generator` | MIT | A | `media/copywriting` | Y (CHANGES.md) | awaiting sign-off |
| 406 | `ssd2_novel_phrasing` | nvidia/skillspector / `tests/fixtures/ssd/ssd2_novel_phrasing` | - | - | - | - | dropped (see reviews/) |
| 407 | `slop-outline` | dannymac180/skills / `slop-editor/skills/slop-outline` | MIT | A | `everyday/writing-help` | N | awaiting sign-off |
| 408 | `creative-writing-muse` | haowjy/creative-writing-skills / `plugin/agy/skills/creative-writing-muse` | Apache-2.0 | A | `media/creative-writing` | N | awaiting sign-off |
| 409 | `character-sim` | haowjy/creative-writing-skills / `plugin/agy/skills/character-sim` | Apache-2.0 | A | `media/creative-writing` | N | awaiting sign-off |
| 410 | `arabic-poetry` | moshe-ship/hurmoz / `arabic-poetry` | MIT | C | `media/creative-writing` | N | sandbox + second review pending |
| 411 | `creative-writing-craft` | haowjy/creative-writing-skills / `plugin/agy/skills/creative-writing-craft` | Apache-2.0 | A | `media/creative-writing` | N | awaiting sign-off |
| 412 | `translator` | alibaba/skill-up / `examples/routing-canary/translator` | - | - | - | - | dropped (see reviews/) |
| 413 | `roblox-text` | tabooharmony/roblox-brain / `skills/gameplay/roblox-text` | MIT | A | `engineering/games` | N | awaiting sign-off |
| 414 | `pm-skill-creator` | deanpeters/product-manager-skills / `plugins/pm-define/skills/pm-skill-creator` | CC-BY-NC-SA-4.0 | A | `product/pm` | N | awaiting sign-off |
| 415 | `competitor-social-research` | scrapecreators/social-media-research-skills / `skills/competitor-social-research` | MIT | C | `marketing/social` | N | sandbox + second review pending |
| 416 | `api-rate-limiting` | secondsky/claude-skills / `plugins/api-rate-limiting/skills/api-rate-limiting` | MIT | A | `engineering/backend` | N | awaiting sign-off |
| 417 | `saudi-procurement` | moshe-ship/hurmoz / `saudi-procurement` | MIT | C | `public/government` | N | sandbox + second review pending |
| 418 | `nw-distill` | nwave-ai/nwave / `nWave/skills/nw-distill` | - | - | - | - | dropped (see reviews/) |
| 419 | `nw-buddy-command-catalog` | nwave-ai/nwave / `nWave/skills/nw-buddy-command-catalog` | - | - | - | - | dropped (see reviews/) |
| 420 | `semia` | berabuddies/semia / `packages/semia-plugins/shared/skills/semia` | Apache-2.0 | A | `engineering/security` | N | awaiting sign-off |
| 421 | `access` | nanmicoder/claude-code-skills / `plugins/feishu-channel/skills/access` | - | - | - | - | dropped (see reviews/) |
| 422 | `messaging-the-human` | mvschwarz/openrig / `packages/daemon/assets/plugins/openrig-core/skills/messaging-the-human` | Apache-2.0 | C | `engineering/ml-ai` | N | sandbox + second review pending |
| 423 | `governance` | plugin87/ux-ui-agent-skills / `.claude/skills/governance` | MIT | A | `product/design` | N | awaiting sign-off |
| 424 | `employee-handbook-builder` | onewave-ai/claude-skills / `employee-handbook-builder` | MIT | A | `people/hr-ops` | N | awaiting sign-off |
| 425 | `submission-disclosures` | pedrohcgs/claude-code-my-workflow / `.agents/skills/submission-disclosures` | - | - | - | - | dropped (see reviews/) |
| 426 | `auto-review-loop` | wanshuiyin/auto-claude-code-research-in-sleep / `skills/auto-review-loop` | - | - | - | - | dropped (see reviews/) |
| 427 | `branch-pr` | gentleman-programming/gentle-ai / `internal/assets/skills/branch-pr` | - | - | - | - | dropped (see reviews/) |
| 428 | `data-management-plan` | pedrohcgs/claude-code-my-workflow / `.claude/skills/data-management-plan` | MIT | A | `education/researchers` | N | awaiting sign-off |
| 429 | `scenario-asset-analysis` | scenario-labs/skills / `skills/scenario-asset-analysis` | MIT | A | `design/graphic` | N | awaiting sign-off |
| 430 | `zergdesk-cli` | idanbeck/claude-skills / `zergdesk-cli` | - | - | - | - | dropped (see reviews/) |
| 431 | `graviola-fundraising` | heuv-technologies/graviola-skills / `plugins/graviola/skills/graviola-fundraising` | - | - | - | - | dropped (see reviews/) |
| 432 | `fundraising-and-investor-relations` | cbrock84/headcount / `plugins/executive/skills/fundraising-and-investor-relations` | MIT | A | `business/founder` | N | awaiting sign-off |
| 433 | `startup-pitch` | ferdinandobons/startup-skill / `startup-pitch` | MIT | A | `business/founder` | N | awaiting sign-off |
| 434 | `ecommerce-social-media-marketing` | nexscope-ai/ecommerce-skills / `ecommerce-social-media-marketing` | MIT | A | `marketing/social` | Y (CHANGES.md) | awaiting sign-off |
| 435 | `agency-socials` | glebis/claude-skills / `agency-socials` | MIT | C | `design/graphic` | N | sandbox + second review pending |
| 436 | `comet-classic-039-build` | rpamis/comet / `eval/local/skills/benchmarks/039-release/comet-classic-039-build` | - | - | - | - | dropped (see reviews/) |
| 437 | `local-seo` | jeremybrasher/grokbot-skills / `collections/great-cto/skills/local-seo` | - | - | - | - | dropped (see reviews/) |
| 438 | `shopify-admin-discount-roi-calculator` | 40rty-ai/shopify-admin-skills / `skills/conversion-optimization/shopify-admin-discount-roi-calculator` | MIT | C | `services/retail` | N | sandbox + second review pending |
| 439 | `saudi-food` | moshe-ship/hurmoz / `saudi-food` | MIT | C | `services/food-service` | N | sandbox + second review pending |
| 440 | `observability-integrator` | jetbrains/skills / `observability-integrator` | - | - | - | - | dropped (see reviews/) |
| 441 | `google-hotels` | taracodlabs/aiden / `skills/installed/google-hotels` | - | - | - | - | dropped (see reviews/) |
| 442 | `vertical-restaurants` | jeremybrasher/grokbot-skills / `collections/great-cto/skills/vertical-restaurants` | - | - | - | - | dropped (see reviews/) |
| 443 | `google-maps-search-api-skill` | browser-act/skills / `solutions/lead-generation/google-maps-search-api-skill` | MIT | C | `sales/sdr` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 444 | `product-launch-strategy` | nexscope-ai/ecommerce-skills / `product-launch-strategy` | MIT | A | `services/retail` | N | awaiting sign-off |
| 445 | `agency-support-support-responder` | webwakahub/manus-agency-skills / `agency-support-support-responder` | - | - | - | - | dropped (see reviews/) |
| 446 | `higgsfield-marketplace-cards` | exiao/skills / `external-services/higgsfield-marketplace-cards` | - | - | - | - | dropped (see reviews/) |
| 447 | `apple-reminders` | openminis/minisskills / `apple-reminders` | MIT | A | `everyday/organising` | N | awaiting sign-off |
| 448 | `sap-btp-cloud-identity-services` | secondsky/sap-skills / `plugins/sap-btp-cloud-identity-services/skills/sap-btp-cloud-identity-services` | GPL-3.0 | A | `engineering/security` | N | awaiting sign-off |
| 449 | `whizard-events` | kubesphere/kubesphere / `skills/whizard-events` | - | - | - | - | dropped (see reviews/) |
| 450 | `nw-ddd-event-modeling` | nwave-ai/nwave / `nWave/skills/nw-ddd-event-modeling` | MIT | A | `engineering/architecture` | N | awaiting sign-off |
| 451 | `db-run` | arman-kudaibergenov/1c-ai-development-kit / `.claude/skills/db-run` | - | - | - | - | dropped (see reviews/) |
| 452 | `om-fix` | open-mercato/skills / `skills/om-fix` | - | - | - | - | dropped (see reviews/) |
| 453 | `quark-onnx-autosearch-pro` | amd/skills / `skills/quark-onnx-autosearch-pro` | MIT | A | `engineering/ml-ai` | N | awaiting sign-off |
| 454 | `debug-helper` | inbharatai/claude-skills / `skills/debug-helper` | MIT | A | `engineering/qa` | N | awaiting sign-off |
| 455 | `root-cause-tracing` | secondsky/claude-skills / `plugins/root-cause-tracing/skills/root-cause-tracing` | MIT | A | `engineering/qa` | N |  |
| 456 | `jlcpcb` | aklofas/kicad-happy / `skills/jlcpcb` | MIT | A | `science-eng/electrical` | Y (CHANGES.md) |  |
| 457 | `pcbway` | aklofas/kicad-happy / `skills/pcbway` | MIT | A | `science-eng/electrical` | N |  |
| 458 | `git-pr-reviewer` | onewave-ai/claude-skills / `git-pr-reviewer` | MIT | A | `engineering/code-review` | N |  |
| 459 | `paper-figure` | wanshuiyin/auto-claude-code-research-in-sleep / `skills/paper-figure` | MIT | A | `education/researchers` | Y (CHANGES.md) | awaiting sign-off |
| 460 | `auto-setup` | rohitg00/pro-workflow / `skills/auto-setup` | - | - | - | - | dropped (see reviews/) |
| 461 | `woocommerce-dev-cycle` | secondsky/claude-skills / `plugins/woocommerce-dev-cycle/skills/woocommerce-dev-cycle` | MIT | A | `engineering/qa` | Y (CHANGES.md) |  |
| 462 | `documents-and-comments` | oott123/skills / `documents-and-comments` | - | - | - | - | dropped (see reviews/) |
| 463 | `shopify-admin-fulfillment-location-routing` | 40rty-ai/shopify-admin-skills / `skills/fulfillment-ops/shopify-admin-fulfillment-location-routing` | MIT | C | `services/retail` | N | sandbox + second review pending |
| 464 | `wiki-cli` | agricidaniel/claude-obsidian / `skills/wiki-cli` | MIT | A | `everyday/organising` | Y (CHANGES.md) |  |
| 465 | `05-fight-scenes` | akcodez/higgsfield-claude-skills / `05-fight-scenes` | - | - | - | - | dropped (see reviews/) |
| 466 | `deepseek-usage` | openminis/minisskills / `deepseek-usage` | MIT | C | `engineering/ml-ai` | N | sandbox + second review pending |
| 467 | `dd-cli-usage` | idanbeck/claude-skills / `dd-cli-usage` | - | - | - | - | dropped (see reviews/) |
| 468 | `scienceworld-device-activator` | zjunlp/skillnet / `experiments/src/skills/scienceworld/scienceworld-device-activator` | MIT | A | `science-eng/lab` | N |  |
| 469 | `sw-dialogue` | jtydhr88/screenwriting-skills / `plugins/screenwriting/skills/sw-dialogue` | MIT | A | `media/creative-writing` | Y (CHANGES.md) |  |
| 470 | `schedule-quantity-reconcile` | alpacalabsllc/skills-for-architects / `skills/schedule-quantity-reconcile` | MIT | A | `built/construction` | Y (CHANGES.md) |  |
| 471 | `environmental-simulation` | abhinavbwj/claude-skills-for-computational-designers / `skills/environmental-simulation` | MIT | A | `built/architecture` | N |  |
| 472 | `ml-for-aec` | abhinavbwj/claude-skills-for-computational-designers / `skills/ml-for-aec` | MIT | A | `built/architecture` | N |  |
| 473 | `bitflow-hodlmm-zest-yield-loop` | aibtcdev/skills / `bitflow-hodlmm-zest-yield-loop` | - | - | - | - | dropped (see reviews/) |
| 474 | `squid-grilling` | iusztinpaul/squid / `skills/squid-grilling` | Apache-2.0 | A | `engineering/architecture` | N |  |
| 475 | `skill-forge-review` | agricidaniel/skill-forge / `skills/skill-forge-review` | MIT | A | `engineering/code-review` | Y (CHANGES.md) |  |
| 476 | `skill-forge-build` | agricidaniel/skill-forge / `skills/skill-forge-build` | MIT | A | `engineering/ml-ai` | Y (CHANGES.md) |  |
| 477 | `brainstorm-ideas-existing` | phuryn/pm-skills / `pm-product-discovery/skills/brainstorm-ideas-existing` | MIT | A | `product/pm` | Y (CHANGES.md) |  |
| 478 | `ai-seo-report` | illyism/seo-skills / `seo/ai-seo-report` | MIT | C | `marketing/seo` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 479 | `find-docs` | mxyhi/ok-skills / `find-docs` | Apache-2.0 | A | `engineering/fullstack` | Y (CHANGES.md) | awaiting sign-off |
| 480 | `web-design-guidelines` | cloudai-x/claude-workflow-v2 / `skills/web-design-guidelines` | MIT | A | `engineering/frontend` | N |  |
| 481 | `plan-interrogate` | rohitg00/pro-workflow / `skills/plan-interrogate` | - | - | - | - | dropped (see reviews/) |
| 482 | `fable-review` | davidondrej/skills / `skills/fable-review` | MIT | C | `engineering/code-review` | N | sandbox + second review pending |
| 483 | `web-best-practices` | tech-leads-club/agent-skills / `packages/skills-catalog/skills/(quality)/web-best-practices` | MIT | A | `engineering/frontend` | Y (CHANGES.md) | awaiting sign-off |
| 484 | `gtm-strategy` | phuryn/pm-skills / `pm-go-to-market/skills/gtm-strategy` | MIT | A | `marketing/product-marketing` | Y (CHANGES.md) |  |
| 485 | `file-pr` | t3dotgg/tstack / `skills/file-pr` | MIT | A | `engineering/code-review` | N | awaiting sign-off |
| 486 | `to-prd` | yikart/aitoearn / `project/aitoearn-backend/.agents/skills/to-prd` | - | - | - | - | dropped (see reviews/) |
| 487 | `write-post` | iusztinpaul/designing-real-world-ai-agents-workshop / `.agents/skills/write-post` | - | - | - | - | dropped (see reviews/) |
| 488 | `onboarding-design` | owl-listener/designer-skills / `interaction-design/skills/onboarding-design` | MIT | A | `product/design` | N | awaiting sign-off |
| 489 | `brainstorm-ideas-new` | phuryn/pm-skills / `pm-product-discovery/skills/brainstorm-ideas-new` | MIT | A | `product/pm` | Y (CHANGES.md) |  |
| 490 | `bun-nuxt` | secondsky/claude-skills / `plugins/bun/skills/bun-nuxt` | MIT | A | `engineering/frontend` | Y (CHANGES.md) |  |
| 491 | `using-streamlit-custom-components` | iusztinpaul/designing-real-world-ai-agents-workshop / `.agents/skills/developing-with-streamlit/skills/using-streamlit-custom-components` | - | - | - | - | dropped (see reviews/) |
| 492 | `aso-audit` | exiao/skills / `app-store/aso/aso-audit` | - | - | - | - | dropped (see reviews/) |
| 493 | `caption-writer-sms` | blacktwist/social-media-skills / `skills/caption-writer-sms` | MIT | A | `marketing/social` | Y (CHANGES.md) |  |
| 494 | `shopify-admin-collection-reorganization` | 40rty-ai/shopify-admin-skills / `skills/merchandising/shopify-admin-collection-reorganization` | MIT | C | `services/retail` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 495 | `gws-setup` | jezweb/claude-skills / `plugins/integrations/skills/gws-setup` | - | - | - | - | dropped (see reviews/) |
| 496 | `paper-plan` | wanshuiyin/auto-claude-code-research-in-sleep / `skills/paper-plan` | MIT | C | `education/researchers` | Y (CHANGES.md) | sandbox + second review pending; modified (CHANGES.md) |
| 497 | `review-team` | mvschwarz/openrig / `packages/daemon/specs/agents/shared/skills/pods/review-team` | Apache-2.0 | A | `engineering/code-review` | N | awaiting sign-off |
| 498 | `blog-refresher` | illyism/seo-skills / `seo/blog-refresher` | MIT | C | `marketing/seo` | N | sandbox + second review pending |
| 499 | `writing-hive-skills` | aden-hive/hive / `core/framework/skills/_default_skills/writing-hive-skills` | Apache-2.0 | A | `engineering/ml-ai` | Y (CHANGES.md) | awaiting sign-off |
| 500 | `compliance-checker` | inbharatai/claude-skills / `skills/compliance-checker` | MIT | A | `legal/compliance` | Y (CHANGES.md) |  |

Approval: each skill needs the named human maintainer's sign-off (and for Class B/C, sandbox and an independent second review first).
