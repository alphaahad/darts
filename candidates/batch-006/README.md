# Candidate Batch 006 — Scale to 1,000

- **Date:** 2026-12-14
- **Total candidates:** 380
- **Source:** `alirezarezvani/claude-skills` (MIT, pinned `@ 40b19f35`)
- **First-pass review verdicts:** 308 ready, 71 needs-fixes, 1 rejected
- **Risk classes:** 249 Class A, 128 Class B, 3 Class C

## Candidates & First-Pass Verdicts

| # | ID | Path | Class | Verdict | Primary Category | Summary |
|---|---|---|---|---|---|---|
| 1 | `business-growth-skills` | `business-growth/skills/business-growth-skills` | A | ready | `engineering/fullstack` | Clean markdown-only revenue operations and GTM growth skills catalog with no safety or policy issues. |
| 2 | `support-ops` | `business-growth/skills/support-ops` | A | ready | `engineering/fullstack` | Clean support operations skill with stdlib-only Python scripts (Erlang-C staffing, SLA checks, deflection) and sample CSV/JSON data. |
| 3 | `alirezarezvani-internal-comms` | `business-operations/skills/internal-comms` | A | ready | `engineering/fullstack` | Clean internal communications skill with stdlib-only Python scripts and markdown references/templates. |
| 4 | `business-operations-skills` | `business-operations/skills/business-operations-skills` | A | ready | `engineering/fullstack` | Clean markdown-only business operations skills catalog with no safety or policy issues. |
| 5 | `capacity-planner` | `business-operations/skills/capacity-planner` | A | ready | `engineering/fullstack` | Clean capacity planning skill with stdlib-only Python scripts and markdown references. |
| 6 | `knowledge-ops` | `business-operations/skills/knowledge-ops` | A | ready | `engineering/fullstack` | Clean knowledge operations, SOP, and runbook skill with stdlib-only Python scripts and markdown templates. |
| 7 | `process-mapper` | `business-operations/skills/process-mapper` | A | ready | `engineering/fullstack` | Clean process mapping and bottleneck analysis skill with stdlib-only Python scripts and markdown references. |
| 8 | `procurement-optimizer` | `business-operations/skills/procurement-optimizer` | A | ready | `engineering/fullstack` | Clean procurement optimization skill with stdlib-only Python scripts and markdown references. |
| 9 | `vendor-management` | `business-operations/skills/vendor-management` | A | ready | `engineering/fullstack` | Clean vendor management and SLA tracking skill with stdlib-only Python scripts and markdown references. |
| 10 | `agent-protocol` | `c-level-advisor/skills/agent-protocol` | A | ready | `engineering/fullstack` | Clean markdown-only executive agent invocation protocol and reference patterns. |
| 11 | `arquiteto-de-empresa` | `c-level-advisor/arquiteto-de-empresa/skills/arquiteto-de-empresa` | A | ready | `engineering/fullstack` | Clean Portuguese enterprise architecture skill with stdlib-only Python scripts, markdown templates, and legal disclaimer in Phase 11. |
| 12 | `board-deck-builder` | `c-level-advisor/skills/board-deck-builder` | A | ready | `engineering/fullstack` | Clean markdown-only board deck builder skill with frameworks and template. |
| 13 | `board-meeting` | `c-level-advisor/skills/board-meeting` | A | ready | `engineering/fullstack` | Clean markdown-only board meeting facilitation skill with agenda and minutes templates. |
| 14 | `board-prep` | `c-level-advisor/executive-mentor/skills/board-prep` | A | ready | `engineering/fullstack` | Clean markdown-only board meeting preparation skill with no safety or policy issues. |
| 15 | `c-level-skills` | `c-level-advisor/skills/c-level-skills` | A | ready | `engineering/fullstack` | Clean markdown-only C-level advisory skills catalog with no safety or policy issues. |
| 16 | `ceo-advisor` | `c-level-advisor/skills/ceo-advisor` | A | ready | `engineering/fullstack` | Clean CEO advisory skill with stdlib-only Python scripts and markdown governance/strategy references. |
| 17 | `cfo-advisor` | `c-level-advisor/skills/cfo-advisor` | A | ready | `engineering/fullstack` | Clean CFO advisory skill with stdlib-only Python scripts (burn rate, fundraising, unit economics) and markdown references. |
| 18 | `challenge` | `c-level-advisor/executive-mentor/skills/challenge` | A | ready | `engineering/fullstack` | Clean markdown-only strategic challenge/red-team skill with no safety or policy issues. |
| 19 | `change-management` | `c-level-advisor/skills/change-management` | A | ready | `engineering/fullstack` | Clean markdown-only organizational change management skill and playbook. |
| 20 | `chief-ai-officer-advisor` | `c-level-advisor/chief-ai-officer-advisor/skills/chief-ai-officer-advisor` | A | ready | `engineering/fullstack` | Clean CAIO advisory skill with stdlib-only Python scripts, markdown references, and explicit R23 legal/regulatory disclaimers. |
| 21 | `chief-customer-officer-advisor` | `c-level-advisor/chief-customer-officer-advisor/skills/chief-customer-officer-advisor` | A | ready | `engineering/fullstack` | Clean CCO advisory skill with stdlib-only Python scripts (CS coverage, segmentation, retention) and markdown references. |
| 22 | `chief-data-officer-advisor` | `c-level-advisor/chief-data-officer-advisor/skills/chief-data-officer-advisor` | A | ready | `engineering/fullstack` | Clean CDO advisory skill with stdlib-only Python scripts, markdown references, and explicit R23 legal/regulatory disclaimers. |
| 23 | `chief-of-staff` | `c-level-advisor/skills/chief-of-staff` | A | ready | `engineering/fullstack` | Clean markdown-only Chief of Staff orchestration skill with routing matrix and synthesis framework. |
| 24 | `chro-advisor` | `c-level-advisor/skills/chro-advisor` | A | ready | `engineering/fullstack` | Clean CHRO advisory skill with stdlib-only Python scripts (comp benchmarking, hiring plan modeler) and markdown references. |
| 25 | `ciso-advisor` | `c-level-advisor/skills/ciso-advisor` | B | needs-fixes | `engineering/fullstack` | Covers HIPAA/GDPR/SOC 2/breach notification without R23 disclaimer, and both scripts write --csv without path confinement. |
| 26 | `cmo-advisor` | `c-level-advisor/skills/cmo-advisor` | A | ready | `engineering/fullstack` | Pure marketing leadership framework with stdout-only Python simulation scripts; no safety or compliance issues. |
| 27 | `company-os` | `c-level-advisor/skills/company-os` | A | ready | `engineering/fullstack` | Pure markdown company operating system framework; no scripts or safety issues. |
| 28 | `competitive-intel` | `c-level-advisor/skills/competitive-intel` | A | ready | `engineering/fullstack` | Pure markdown competitive intelligence playbook and battlecard template; no scripts or safety issues. |
| 29 | `context-engine` | `c-level-advisor/skills/context-engine` | B | needs-fixes | `engineering/fullstack` | Reads and writes ~/.claude/company-context.md in the user's home/agent-config directory. |
| 30 | `coo-advisor` | `c-level-advisor/skills/coo-advisor` | B | needs-fixes | `engineering/fullstack` | Both Python scripts open --input and --output file paths without path confinement checks. |
| 31 | `cpo-advisor` | `c-level-advisor/skills/cpo-advisor` | B | needs-fixes | `engineering/fullstack` | Both Python scripts open --input file paths without path confinement checks. |
| 32 | `cro-advisor` | `c-level-advisor/skills/cro-advisor` | B | needs-fixes | `engineering/fullstack` | Both Python scripts open --csv file paths without path confinement checks. |
| 33 | `cs-onboard` | `c-level-advisor/skills/cs-onboard` | B | needs-fixes | `engineering/fullstack` | Instructs writing ~/.claude/company-context.md in the user's home/agent-config directory. |
| 34 | `cto-advisor` | `c-level-advisor/skills/cto-advisor` | B | needs-fixes | `engineering/fullstack` | scripts/team_scaling_calculator.py opens input_file without a path confinement check. |
| 35 | `culture-architect` | `c-level-advisor/skills/culture-architect` | A | ready | `engineering/fullstack` | Pure markdown culture playbook and template; no scripts or safety issues. |
| 36 | `decision-logger` | `c-level-advisor/skills/decision-logger` | B | needs-fixes | `engineering/fullstack` | Uses ~/.claude/decisions/ home-dir/agent-config paths and scripts/decision_tracker.py opens --file without path confinement. |
| 37 | `executive-mentor` | `c-level-advisor/executive-mentor/skills/executive-mentor` | B | needs-fixes | `engineering/fullstack` | Both Python scripts open --file paths without path confinement checks. |
| 38 | `founder-coach` | `c-level-advisor/skills/founder-coach` | A | ready | `engineering/fullstack` | Pure markdown founder coaching framework and toolkit; no scripts or safety issues. |
| 39 | `general-counsel-advisor` | `c-level-advisor/general-counsel-advisor/skills/general-counsel-advisor` | B | needs-fixes | `engineering/fullstack` | R23 disclaimers are present, but both Python scripts open user-provided file paths without path confinement checks. |
| 40 | `hard-call` | `c-level-advisor/executive-mentor/skills/hard-call` | A | ready | `engineering/fullstack` | Pure markdown decision-making framework; no scripts or safety issues. |
| 41 | `internal-narrative` | `c-level-advisor/skills/internal-narrative` | A | ready | `engineering/fullstack` | Pure markdown narrative and all-hands communication framework; no scripts or safety issues. |
| 42 | `intl-expansion` | `c-level-advisor/skills/intl-expansion` | A | ready | `engineering/fullstack` | Pure markdown international expansion playbook; no scripts or safety issues. |
| 43 | `ma-playbook` | `c-level-advisor/skills/ma-playbook` | A | ready | `engineering/fullstack` | Pure markdown M&A playbook with illustrative-data disclaimer; no scripts or safety issues. |
| 44 | `org-health-diagnostic` | `c-level-advisor/skills/org-health-diagnostic` | A | ready | `engineering/fullstack` | Pure markdown + stdout-only Python health scorer; no file I/O or safety issues. |
| 45 | `postmortem` | `c-level-advisor/executive-mentor/skills/postmortem` | A | ready | `engineering/fullstack` | Pure markdown blameless postmortem framework; no scripts or safety issues. |
| 46 | `scenario-war-room` | `c-level-advisor/skills/scenario-war-room` | A | ready | `engineering/fullstack` | Pure markdown + stdout-only Python scenario modeler; no file I/O or safety issues. |
| 47 | `strategic-alignment` | `c-level-advisor/skills/strategic-alignment` | B | needs-fixes | `engineering/fullstack` | scripts/alignment_checker.py opens --file without a path confinement check. |
| 48 | `stress-test` | `c-level-advisor/executive-mentor/skills/stress-test` | A | ready | `engineering/fullstack` | Pure markdown business assumption stress-testing framework; no scripts or safety issues. |
| 49 | `vpe-advisor` | `c-level-advisor/skills/vpe-advisor` | A | ready | `engineering/fullstack` | Clean VPE advisory skill with 3 stdlib-only read-only Python tools and no safety or taxonomy issues. |
| 50 | `alirezarezvani-brief` | `c-level-agents/skills/brief` | A | needs-fixes | `engineering/fullstack` | Reads and writes to ~/.claude/ home directory agent-config paths. |
| 51 | `boardroom` | `c-level-agents/skills/boardroom` | A | needs-fixes | `engineering/fullstack` | Reads and writes to ~/.claude/ home directory agent-config paths. |
| 52 | `c-level-agents` | `c-level-agents/skills/c-level-agents` | A | ready | `engineering/fullstack` | Clean executive orchestration index skill with no home-directory writes or safety issues. |
| 53 | `caio-review` | `c-level-agents/skills/caio-review` | A | ready | `engineering/fullstack` | Clean CAIO forcing-questions skill with no home-directory writes or safety issues. |
| 54 | `cco-review` | `c-level-agents/skills/cco-review` | A | ready | `engineering/fullstack` | Clean CCO retention and CS review skill with no safety issues. |
| 55 | `cdo-review` | `c-level-agents/skills/cdo-review` | A | ready | `engineering/fullstack` | Clean CDO data strategy review skill with no safety issues. |
| 56 | `cfo-review` | `c-level-agents/skills/cfo-review` | A | ready | `engineering/fullstack` | Clean CFO forcing-questions skill for internal startup unit economics and runway. |
| 57 | `ciso-review` | `c-level-agents/skills/ciso-review` | A | ready | `engineering/fullstack` | Clean CISO threat-modeling and compliance review skill with no safety issues. |
| 58 | `cmo-review` | `c-level-agents/skills/cmo-review` | A | ready | `engineering/fullstack` | Clean CMO positioning and channel-mix review skill with no safety issues. |
| 59 | `cpo-review` | `c-level-agents/skills/cpo-review` | A | ready | `engineering/fullstack` | Clean CPO roadmap and PMF review skill with no safety issues. |
| 60 | `cro-review` | `c-level-agents/skills/cro-review` | A | ready | `engineering/fullstack` | Clean CRO pipeline and revenue review skill with no safety issues. |
| 61 | `cross-eval` | `c-level-agents/skills/cross-eval` | A | needs-fixes | `engineering/fullstack` | Writes cross-evaluation output to ~/.claude/cross-eval/ in the home directory. |
| 62 | `cto-review` | `c-level-agents/skills/cto-review` | A | ready | `engineering/fullstack` | Clean CTO architecture and scaling review skill with no safety issues. |
| 63 | `decide` | `c-level-agents/skills/decide` | A | needs-fixes | `engineering/fullstack` | Writes decision records to ~/.claude/decisions/ and ~/company-vault/ in the home directory. |
| 64 | `execute` | `c-level-agents/skills/execute` | A | needs-fixes | `engineering/fullstack` | Writes 90-day execution plans to ~/.claude/execution/ in the home directory. |
| 65 | `founder-mode` | `c-level-agents/skills/founder-mode` | A | ready | `engineering/fullstack` | Clean auto-router skill delegating to C-suite advisors with no direct home-directory writes. |
| 66 | `freeze` | `c-level-agents/skills/freeze` | A | needs-fixes | `engineering/fullstack` | Writes active freeze index to ~/.claude/freezes/active.md in the home directory. |
| 67 | `gc-review` | `c-level-agents/skills/gc-review` | A | ready | `engineering/fullstack` | Clean GC forcing-questions skill with explicit not-legal-advice disclaimer (R23 satisfied). |
| 68 | `office-hours` | `c-level-agents/skills/office-hours` | A | ready | `engineering/fullstack` | Clean six-question founder intake skill with no safety issues. |
| 69 | `onboard` | `c-level-agents/skills/onboard` | A | needs-fixes | `engineering/fullstack` | Writes company context to ~/.claude/company-context.md in the home directory. |
| 70 | `post-mortem` | `c-level-agents/skills/post-mortem` | A | needs-fixes | `engineering/fullstack` | Writes post-mortem records to ~/.claude/postmortems/ in the home directory. |
| 71 | `vpe-review` | `c-level-agents/skills/vpe-review` | A | ready | `engineering/fullstack` | Clean VPE forcing-questions skill with no safety issues. |
| 72 | `channel-economics` | `commercial/skills/channel-economics` | A | ready | `engineering/fullstack` | Clean channel economics skill with 3 stdlib-only read-only Python tools and no safety issues. |
| 73 | `commercial-forecaster` | `commercial/skills/commercial-forecaster` | A | ready | `engineering/fullstack` | Pure markdown sales/pipeline forecasting skill with no scripts, no unsafe instructions, and no R23/R24 issues. |
| 74 | `commercial-policy` | `commercial/skills/commercial-policy` | A | ready | `engineering/fullstack` | Pure markdown commercial/pricing policy skill with no scripts, no unsafe instructions, and no R23/R24 issues. |
| 75 | `commercial-skills` | `commercial/skills/commercial-skills` | A | ready | `engineering/fullstack` | Pure markdown commercial/sales-enablement skill with no scripts, no unsafe instructions, and no R23/R24 issues. |
| 76 | `deal-desk` | `commercial/skills/deal-desk` | A | ready | `engineering/fullstack` | Pure markdown deal-desk and contract-structuring workflow skill with no scripts or safety violations. |
| 77 | `partnerships-architect` | `commercial/skills/partnerships-architect` | A | ready | `engineering/fullstack` | Pure markdown partnerships strategy skill with no scripts, no unsafe instructions, and no R23/R24 issues. |
| 78 | `pricing-strategist` | `commercial/skills/pricing-strategist` | A | ready | `engineering/fullstack` | Pure markdown pricing strategy skill with no scripts, no unsafe instructions, and no R23/R24 issues. |
| 79 | `rfp-responder` | `commercial/skills/rfp-responder` | A | ready | `engineering/fullstack` | Pure markdown RFP response skill with no scripts, no unsafe instructions, and no R23/R24 issues. |
| 80 | `ai-act-readiness` | `compliance-os/skills/ai-act-readiness` | A | needs-fixes | `engineering/fullstack` | EU AI Act compliance readiness skill lacks required R23 legal/regulatory disclaimer. |
| 81 | `aims-audit` | `compliance-os/skills/aims-audit` | A | needs-fixes | `engineering/fullstack` | ISO 42001 AIMS audit-prep skill lacks required R23 legal/regulatory disclaimer. |
| 82 | `compliance-os` | `compliance-os/skills/compliance-os` | A | ready | `engineering/fullstack` | Compliance OS skill includes explicit R23 disclaimer and has no scripts or safety violations. |
| 83 | `compliance-readiness` | `compliance-os/skills/compliance-readiness` | A | needs-fixes | `engineering/fullstack` | Compliance readiness skill lacks required R23 legal/regulatory disclaimer. |
| 84 | `fda-qsr-audit-prep` | `compliance-os/skills/fda-qsr-audit-prep` | A | needs-fixes | `engineering/fullstack` | FDA QSR audit-prep skill lacks required R23 regulatory/legal disclaimer. |
| 85 | `gdpr-audit-prep` | `compliance-os/skills/gdpr-audit-prep` | A | needs-fixes | `engineering/fullstack` | GDPR audit-prep skill lacks required R23 legal/regulatory disclaimer. |
| 86 | `iso13485-audit-prep` | `compliance-os/skills/iso13485-audit-prep` | A | needs-fixes | `engineering/fullstack` | ISO 13485 medical-device QMS audit-prep skill lacks required R23 regulatory/legal disclaimer. |
| 87 | `iso27001-audit-prep` | `compliance-os/skills/iso27001-audit-prep` | A | needs-fixes | `engineering/fullstack` | ISO 27001 audit-prep skill lacks required R23 regulatory/legal disclaimer. |
| 88 | `soc2-audit-prep` | `compliance-os/skills/soc2-audit-prep` | A | needs-fixes | `engineering/fullstack` | SOC 2 audit-prep skill lacks required R23 regulatory/audit disclaimer. |
| 89 | `business-investment-advisor` | `finance/business-investment-advisor/skills/business-investment-advisor` | A | ready | `engineering/fullstack` | Business investment analysis skill includes explicit R23 disclaimer and has no scripts or safety violations. |
| 90 | `finance-skills` | `finance/skills/finance-skills` | A | ready | `engineering/fullstack` | Finance operations skill includes explicit R23 disclaimer and has no scripts or safety violations. |
| 91 | `financial-analyst` | `finance/skills/financial-analyst` | A | needs-fixes | `engineering/fullstack` | Financial analyst skill with DCF/valuation models lacks required R23 financial-advice disclaimer. |
| 92 | `month-end-close` | `finance/month-end-close/skills/month-end-close` | A | ready | `engineering/fullstack` | Month-end close accounting workflow skill includes explicit R23 disclaimer and has no scripts or safety violations. |
| 93 | `passive-deal-screener` | `finance/skills/passive-deal-screener` | A | ready | `engineering/fullstack` | Passive deal screener skill includes explicit R23 disclaimer and has no scripts or safety violations. |
| 94 | `saas-metrics-coach` | `finance/skills/saas-metrics-coach` | A | ready | `engineering/fullstack` | SaaS metrics coaching skill includes explicit R23 disclaimer and has no scripts or safety violations. |
| 95 | `stock-analysis` | `finance/skills/stock-analysis` | A | ready | `engineering/fullstack` | Equity research skill includes explicit R23 disclaimer; all CLI scripts, sector playbooks, evals, and examples are clean. |
| 96 | `alirezarezvani-design-system` | `markdown-html/skills/design-system` | B | needs-fixes | `engineering/fullstack` | Python scripts default to writing/deleting config files in Path.home() (~/.config/markdown-html/) without explicit confirmation (R13). |
| 97 | `markdown-html-orchestrator` | `markdown-html/skills/markdown-html-orchestrator` | B | ready | `engineering/fullstack` | Clean deterministic markdown-to-HTML orchestrator with stdlib-only scripts and no safety violations. |
| 98 | `md-document` | `markdown-html/skills/md-document` | B | ready | `engineering/fullstack` | Clean single-file HTML document converter using stdlib-only scripts and permitted CDNs. |
| 99 | `md-review` | `markdown-html/skills/md-review` | B | ready | `engineering/fullstack` | Clean two-column code review HTML converter with WCAG 1.4.1 severity badges and mandatory reviewer. |
| 100 | `md-slides` | `markdown-html/skills/md-slides` | B | ready | `engineering/fullstack` | Clean single-file HTML slide deck converter with keyboard navigation and presenter mode. |
| 101 | `landing` | `marketing/landing/skills/landing` | B | ready | `engineering/fullstack` | Clean single-file HTML landing page generator with WCAG palette validator and HTML structural validator. |
| 102 | `linkedin-analytics` | `marketing/linkedin/skills/linkedin-analytics` | B | ready | `engineering/fullstack` | Clean offline LinkedIn post analytics toolkit; operates only on user-provided exports with no network calls. |
| 103 | `linkedin-content` | `marketing/linkedin/skills/linkedin-content` | B | ready | `engineering/fullstack` | Clean LinkedIn post drafting, linting, and repurposing toolkit with stdlib-only scripts. |
| 104 | `linkedin-engagement` | `marketing/linkedin/skills/linkedin-engagement` | B | ready | `engineering/fullstack` | Clean LinkedIn engagement planner and message builder; no network calls and explicitly prohibits automation. |
| 105 | `linkedin-profile` | `marketing/linkedin/skills/linkedin-profile` | B | ready | `engineering/fullstack` | Clean LinkedIn profile auditor, headline scorer, and About builder with no scraping or network calls. |
| 106 | `linkedin-skills` | `marketing/linkedin/skills/linkedin-skills` | B | ready | `engineering/fullstack` | Clean LinkedIn domain orchestrator with deterministic policy gate and goal router. |
| 107 | `linkedin-strategy` | `marketing/linkedin/skills/linkedin-strategy` | B | ready | `engineering/fullstack` | Clean LinkedIn positioning, cadence, and newsletter planning toolkit with stdlib-only scripts. |
| 108 | `ab-test-setup` | `marketing-skill/skills/ab-test-setup` | B | ready | `engineering/fullstack` | Clean A/B test planning skill with stdlib-only sample size calculator. |
| 109 | `aeo` | `marketing-skill/skills/aeo` | B | needs-fixes | `engineering/fullstack` | Needs fix for R13: citation_tracker.py writes ledger and sample files to ~/.aeo-data in the user's home directory. |
| 110 | `ai-decision-authority` | `marketing-skill/skills/ai-decision-authority` | A | ready | `engineering/fullstack` | Clean prompt-only governance framework for classifying AI marketing/GTM decisions. |
| 111 | `alirezarezvani-ad-creative` | `marketing-skill/skills/ad-creative` | B | ready | `engineering/fullstack` | Clean ad creative skill with stdlib-only ad copy validator. |
| 112 | `alirezarezvani-brand-guidelines` | `marketing-skill/skills/brand-guidelines` | A | ready | `engineering/fullstack` | Clean prompt-only brand guidelines skill with reference framework. |
| 113 | `alirezarezvani-churn-prevention` | `marketing-skill/skills/churn-prevention` | B | ready | `engineering/fullstack` | Clean churn prevention and dunning skill with stdlib-only churn impact calculator. |
| 114 | `alirezarezvani-cold-email` | `marketing-skill/skills/cold-email` | B | ready | `engineering/fullstack` | Clean B2B cold email outreach skill with stdlib-only sequence analyzer. |
| 115 | `alirezarezvani-content-strategy` | `marketing-skill/skills/content-strategy` | B | ready | `engineering/fullstack` | Clean content strategy skill with stdlib-only topic cluster mapper. |
| 116 | `alirezarezvani-copy-editing` | `marketing-skill/skills/copy-editing` | B | ready | `engineering/fullstack` | Clean copy-editing skill with stdlib-only AI content detector and readability scorer. |
| 117 | `alirezarezvani-copywriting` | `marketing-skill/skills/copywriting` | B | ready | `engineering/fullstack` | Clean conversion copywriting skill with stdlib-only headline scorer. |
| 118 | `alirezarezvani-email-sequence` | `marketing-skill/skills/email-sequence` | B | ready | `engineering/fullstack` | Clean email sequence design skill with stdlib-only sequence analyzer. |
| 119 | `alirezarezvani-seo-audit` | `marketing-skill/skills/seo-audit` | B | ready | `engineering/fullstack` | Clean SEO audit skill with stdlib-only on-page checker and health scorer. |
| 120 | `analytics-tracking` | `marketing-skill/skills/analytics-tracking` | B | ready | `engineering/fullstack` | Clean analytics tracking setup skill with stdlib-only tracking plan generator. |
| 121 | `app-store-optimization` | `marketing-skill/skills/app-store-optimization` | A | ready | `engineering/fullstack` | Clean ASO workflow, references, and 8 stdlib-only Python analysis scripts with no file or network I/O. |
| 122 | `business-name-fit` | `marketing-skill/skills/business-name-fit` | A | ready | `engineering/fullstack` | Clean cross-cultural brand naming and WIPO distinctiveness check skill with open-access references. |
| 123 | `campaign-analytics` | `marketing-skill/skills/campaign-analytics` | A | ready | `engineering/fullstack` | Clean campaign attribution, funnel, and ROI analysis skill with stdlib-only scripts. |
| 124 | `cinematic-shot-prompting` | `marketing-skill/skills/cinematic-shot-prompting` | A | ready | `engineering/fullstack` | Clean 7-slot camera motion contract compiler (stdlib-only Python, no file or network I/O). |
| 125 | `competitor-alternatives` | `marketing-skill/skills/competitor-alternatives` | A | ready | `engineering/fullstack` | Clean competitor comparison and alternative-page skill with stdlib-only matrix builder. |
| 126 | `content-creator` | `marketing-skill/skills/content-creator` | A | ready | `engineering/fullstack` | Clean deprecated redirect skill with templates, examples, and reference guides. |
| 127 | `content-humanizer` | `marketing-skill/skills/content-humanizer` | A | ready | `engineering/fullstack` | Clean AI-pattern detection and brand-voice humanizer skill with stdlib-only scorer. |
| 128 | `content-production` | `marketing-skill/skills/content-production` | A | ready | `engineering/fullstack` | Clean end-to-end content production skill with stdlib-only SEO, readability, voice, and quality-gate scripts. |
| 129 | `form-cro` | `marketing-skill/skills/form-cro` | A | ready | `engineering/fullstack` | Clean form CRO audit and field-analysis skill with stdlib-only HTML parser. |
| 130 | `free-tool-strategy` | `marketing-skill/skills/free-tool-strategy` | A | ready | `engineering/fullstack` | Clean free-tool marketing strategy skill with stdlib-only ROI estimator. |
| 131 | `launch-strategy` | `marketing-skill/skills/launch-strategy` | A | ready | `engineering/fullstack` | Clean product launch strategy skill with stdlib-only readiness scorer. |
| 132 | `local-seo-manager` | `marketing-skill/skills/local-seo-manager` | A | ready | `engineering/fullstack` | Clean local SEO, GBP audit, NAP checker, and JSON-LD schema generator skill (stdlib-only). |
| 133 | `marketing-context` | `marketing-skill/skills/marketing-context` | A | ready | `engineering/fullstack` | Clean marketing context capture skill with stdlib-only completeness validator. |
| 134 | `marketing-demand-acquisition` | `marketing-skill/skills/marketing-demand-acquisition` | A | ready | `engineering/fullstack` | Clean demand-gen, paid media, HubSpot, and CAC calculation skill (stdlib-only). |
| 135 | `marketing-ideas` | `marketing-skill/skills/marketing-ideas` | A | ready | `engineering/fullstack` | Clean 139-tactic SaaS marketing ideas library and stage/budget selector. |
| 136 | `marketing-ops` | `marketing-skill/skills/marketing-ops` | A | ready | `engineering/fullstack` | Clean marketing ops routing and campaign orchestration skill with stdlib-only tracker. |
| 137 | `marketing-psychology` | `marketing-skill/skills/marketing-psychology` | A | ready | `engineering/fullstack` | Clean behavioral science and 70+ mental models marketing skill. |
| 138 | `marketing-skills` | `marketing-skill/skills/marketing-skills` | A | ready | `engineering/fullstack` | Clean directory/router index skill for the marketing skills collection. |
| 139 | `marketing-strategy-pmm` | `marketing-skill/skills/marketing-strategy-pmm` | A | ready | `engineering/fullstack` | Clean product marketing (April Dunford positioning, ICP, battlecards, GTM) skill. |
| 140 | `onboarding-cro` | `marketing-skill/skills/onboarding-cro` | A | ready | `engineering/fullstack` | Clean user onboarding and activation CRO skill with stdlib-only funnel analyzer. |
| 141 | `page-cro` | `marketing-skill/skills/page-cro` | A | ready | `engineering/fullstack` | Clean page CRO audit skill with stdlib-only HTML/URL conversion audit script. |
| 142 | `paid-ads` | `marketing-skill/skills/paid-ads` | A | ready | `engineering/fullstack` | Clean paid ads strategy skill with stdlib-only ad health scorer and ROAS calculator. |
| 143 | `paywall-upgrade-cro` | `marketing-skill/skills/paywall-upgrade-cro` | A | ready | `engineering/fullstack` | Clean ethical in-app paywall and upgrade CRO skill. |
| 144 | `popup-cro` | `marketing-skill/skills/popup-cro` | A | ready | `engineering/fullstack` | Clean popup/modal CRO skill with GDPR and accessibility guidance. |
| 145 | `pricing-strategy` | `marketing-skill/skills/pricing-strategy` | A | ready | `engineering/fullstack` | Clean SaaS pricing strategy skill with stdlib-only pricing_modeler.py; no safety, credential, or path issues. |
| 146 | `programmatic-seo` | `marketing-skill/skills/programmatic-seo` | A | ready | `engineering/fullstack` | Clean programmatic SEO skill with stdlib-only url_pattern_generator.py; no safety, credential, or path issues. |
| 147 | `prompt-engineer-toolkit` | `marketing-skill/skills/prompt-engineer-toolkit` | A | ready | `engineering/fullstack` | Clean prompt A/B testing and versioning toolkit; scripts use shlex.split without shell=True and local JSONL storage. |
| 148 | `referral-program` | `marketing-skill/skills/referral-program` | A | ready | `engineering/fullstack` | Clean referral and affiliate program skill with stdlib-only referral_roi_calculator.py; no safety issues. |
| 149 | `schema-markup` | `marketing-skill/skills/schema-markup` | A | ready | `engineering/fullstack` | Clean JSON-LD schema markup skill with stdlib-only schema_validator.py; no safety issues. |
| 150 | `signup-flow-cro` | `marketing-skill/skills/signup-flow-cro` | A | ready | `engineering/fullstack` | Clean signup flow CRO skill with stdlib-only funnel_drop_analyzer.py; no safety issues. |
| 151 | `site-architecture` | `marketing-skill/skills/site-architecture` | A | ready | `engineering/fullstack` | Clean site architecture and internal linking skill with stdlib-only sitemap_analyzer.py; no safety issues. |
| 152 | `social-content` | `marketing-skill/skills/social-content` | A | ready | `engineering/fullstack` | Clean social media content creation skill with platform guides and templates; no scripts or safety issues. |
| 153 | `social-media-analyzer` | `marketing-skill/skills/social-media-analyzer` | A | ready | `engineering/fullstack` | Clean social media analytics skill with pure Python calculation modules; no file writes or safety issues. |
| 154 | `social-media-manager` | `marketing-skill/skills/social-media-manager` | A | ready | `engineering/fullstack` | Clean social media strategy and calendar skill with stdlib-only social_calendar_generator.py; no safety issues. |
| 155 | `source-audit` | `marketing-skill/skills/source-audit` | A | ready | `engineering/fullstack` | Clean pre-publish source audit skill with stdlib-only extract_claims.py; no safety issues. |
| 156 | `video-content-strategist` | `marketing-skill/video-content-strategist/skills/video-content-strategist` | A | ready | `engineering/fullstack` | Clean video content strategy and scripting skill; no scripts or safety issues. |
| 157 | `webinar-marketing` | `marketing-skill/skills/webinar-marketing` | A | ready | `engineering/fullstack` | Clean webinar marketing skill with stdlib-only webinar_funnel_scorer.py; no safety issues. |
| 158 | `x-twitter-growth` | `marketing-skill/skills/x-twitter-growth` | A | ready | `engineering/fullstack` | Clean X/Twitter growth skill with stdlib-only local CLI scripts; no safety or credential issues. |
| 159 | `youtube-full` | `marketing-skill/skills/youtube-full` | A | ready | `engineering/fullstack` | Clean YouTube transcript and search skill; instructs not to install packages without asking and never hardcode keys. |
| 160 | `agile-product-owner` | `product-team/agile-product-owner/skills/agile-product-owner` | A | ready | `engineering/fullstack` | Clean agile product owner skill with stdlib-only user_story_generator.py; no safety issues. |
| 161 | `apple-hig-expert` | `product-team/apple-hig-expert/skills/apple-hig-expert` | A | ready | `engineering/fullstack` | Clean Apple HIG design and audit skill with stdlib-only hig_checker.py; no safety issues. |
| 162 | `code-to-prd` | `product-team/code-to-prd/skills/code-to-prd` | A | ready | `engineering/fullstack` | Clean codebase-to-PRD skill with stdlib-only codebase_analyzer.py and prd_scaffolder.py; no safety issues. |
| 163 | `competitive-teardown` | `product-team/skills/competitive-teardown` | A | ready | `engineering/fullstack` | Clean competitive teardown skill with stdlib-only competitive_matrix_builder.py; no safety issues. |
| 164 | `design-qa` | `product-team/design-qa/skills/design-qa` | A | ready | `engineering/fullstack` | Clean UI design QA skill with stdlib-only Python scripts and read-only browser snapshot collector; no safety issues. |
| 165 | `experiment-designer` | `product-team/skills/experiment-designer` | A | ready | `engineering/fullstack` | Clean A/B experiment design skill with stdlib-only sample_size_calculator.py; no safety issues. |
| 166 | `landing-page-generator` | `product-team/skills/landing-page-generator` | A | ready | `engineering/fullstack` | Clean landing page generator skill with stdlib-only landing_page_scaffolder.py; no safety issues. |
| 167 | `product-analytics` | `product-team/skills/product-analytics` | A | ready | `engineering/fullstack` | Clean product analytics skill with stdlib-only metrics_calculator.py; no safety issues. |
| 168 | `product-discovery` | `product-team/skills/product-discovery` | A | ready | `engineering/fullstack` | Clean product discovery skill with stdlib-only assumption_mapper.py; no safety issues. |
| 169 | `product-manager-toolkit` | `product-team/skills/product-manager-toolkit` | A | ready | `engineering/fullstack` | Clean PM frameworks, PRD templates, and stdlib Python CLI tools with no safety or path-confinement issues. |
| 170 | `product-skills` | `product-team/skills/product-skills` | A | ready | `engineering/fullstack` | Clean product-team orchestrator with deterministic stdlib Python scripts that only read user-supplied inputs. |
| 171 | `product-strategist` | `product-team/skills/product-strategist` | A | ready | `engineering/fullstack` | Clean OKR cascade framework and stdlib Python generator that writes only to stdout. |
| 172 | `research-summarizer` | `product-team/research-summarizer/skills/research-summarizer` | A | ready | `engineering/fullstack` | Clean research summarization templates and stdlib Python citation/summary scripts with no safety issues. |
| 173 | `roadmap-communicator` | `product-team/skills/roadmap-communicator` | A | ready | `engineering/fullstack` | Clean roadmap/release-notes templates and stdlib Python changelog generator using safe subprocess list args. |
| 174 | `saas-scaffolder` | `product-team/skills/saas-scaffolder` | A | ready | `engineering/fullstack` | Clean SaaS architecture guides and project bootstrapper script writing only fixed template paths into --output-dir. |
| 175 | `spec-to-repo` | `product-team/skills/spec-to-repo` | A | ready | `engineering/fullstack` | Clean spec-to-repo workflow and read-only validate_project.py with no safety rule violations. |
| 176 | `ui-design-system` | `product-team/skills/ui-design-system` | A | ready | `engineering/fullstack` | Clean design-system guidance and stdout-only design_token_generator.py with no safety issues. |
| 177 | `ux-researcher-designer` | `product-team/skills/ux-researcher-designer` | A | ready | `engineering/fullstack` | Clean UX research methodology and stdout-only persona_generator.py with no safety issues. |
| 178 | `andreessen` | `productivity/andreessen/skills/andreessen` | B | needs-fixes | `engineering/fullstack` | anti_todo_card.py defaults to writing in ~/.andreessen-cards (R13) and lacks path confinement on --date/--file. |
| 179 | `capture` | `productivity/capture/skills/capture` | A | ready | `engineering/fullstack` | Clean brain-dump organizer with read-only stdlib scripts and no safety rule violations. |
| 180 | `deep-work` | `productivity/deep-work/skills/deep-work` | B | needs-fixes | `engineering/fullstack` | focus_session_logger.py defaults to writing in ~/.deep-work/sessions.json (R13) without path confinement. |
| 181 | `fable-goal` | `productivity/fable-goal/skills/fable-goal` | A | ready | `engineering/fullstack` | Clean prompt-writing skill with stdlib-only self-check script and no safety violations. |
| 182 | `inbox-setup` | `productivity/email/skills/inbox-setup` | B | needs-fixes | `engineering/fullstack` | section_progress_tracker.py writes session files to ~/.inbox_setup_sessions in the user's home directory without path confinement. |
| 183 | `inbox-triage` | `productivity/email/skills/inbox-triage` | B | ready | `engineering/fullstack` | Enforces drafts-only never-send discipline with post-run validator and workspace-scoped KB reads. |
| 184 | `meetings` | `productivity/meetings/skills/meetings` | A | ready | `engineering/fullstack` | Pure reasoning and stdlib-only meeting-cost, agenda, and action-item scripts with no external writes. |
| 185 | `monetize` | `productivity/monetize` | B | needs-fixes | `engineering/fullstack` | Income/tax/legal-adjacent planning skill lacks an explicit R23 disclaimer and includes a plugin install snippet in README.md. |
| 186 | `reflect` | `productivity/reflect/skills/reflect` | A | ready | `engineering/fullstack` | Pure-reasoning reassessment skill with stdlib-only heuristic scripts and no safety violations. |
| 187 | `roast` | `productivity/roast/skills/roast` | A | ready | `engineering/fullstack` | Clean 5-angle adversarial idea-review skill with 3 read-only stdlib Python scripts and no safety issues. |
| 188 | `session-handoff` | `productivity/handoff/skills/session-handoff` | B | ready | `engineering/fullstack` | Clean session-handoff skill; Class B because setup.py writes user-configured paths/config and cleanup.py deletes old temp handoff scaffolds with mtime guard. |
| 189 | `swedish-mentor` | `productivity/swedish-mentor` | A | ready | `engineering/fullstack` | Clean prompt-only Swedish language-learning mentor with vetted resource catalog and no scripts or safety issues. |
| 190 | `weekly-review` | `productivity/weekly-review/skills/weekly-review` | A | ready | `engineering/fullstack` | Clean GTD weekly-review skill with 3 read-only stdlib Python scripts and no safety issues. |
| 191 | `atlassian-admin` | `project-management/skills/atlassian-admin` | A | ready | `engineering/fullstack` | Clean Atlassian org-admin guide with a read-only permission_audit_tool.py script and no safety issues. |
| 192 | `atlassian-templates` | `project-management/skills/atlassian-templates` | A | ready | `engineering/fullstack` | Clean Jira/Confluence template skill with a stdout-only template_scaffolder.py script and no safety issues. |
| 193 | `confluence-expert` | `project-management/skills/confluence-expert` | B | ready | `engineering/fullstack` | Clean Confluence documentation skill with external MCP writes; no safety issues. |
| 194 | `jira-expert` | `project-management/skills/jira-expert` | B | ready | `engineering/fullstack` | Clean Jira workflow skill with external MCP writes; no safety issues. |
| 195 | `meeting-analyzer` | `project-management/skills/meeting-analyzer` | A | ready | `engineering/fullstack` | Read-only meeting transcript analysis skill; no scripts or safety issues. |
| 196 | `pm-skills` | `project-management/skills/pm-skills` | B | ready | `engineering/fullstack` | Clean PM delivery loop orchestrating Jira/Confluence MCP; no safety issues. |
| 197 | `scrum-master` | `project-management/skills/scrum-master` | A | ready | `engineering/fullstack` | Clean Scrum Master methodology and metrics skill; no safety issues. |
| 198 | `senior-pm` | `project-management/skills/senior-pm` | A | ready | `engineering/fullstack` | Clean senior product management strategy and roadmap skill; no safety issues. |
| 199 | `team-communications` | `project-management/skills/team-communications` | A | ready | `engineering/fullstack` | Clean team communications and stakeholder updates skill; no safety issues. |
| 200 | `access-lifecycle` | `ra-qm-team/access-lifecycle/skills/access-lifecycle` | A | ready | `engineering/fullstack` | Clean access lifecycle and IAM governance skill with stdlib scripts; no safety issues. |
| 201 | `agent-decision-receipts` | `ra-qm-team/skills/agent-decision-receipts` | B | needs-fixes | `engineering/fullstack` | Unpinned pip install of openagentontology[pq] in SKILL.md, reference, and script docstring (R11). |
| 202 | `capa-officer` | `ra-qm-team/skills/capa-officer` | A | ready | `engineering/fullstack` | Clean CAPA management skill with R23 disclaimer and stdlib scripts. |
| 203 | `cmmc-readiness` | `ra-qm-team/cmmc-readiness/skills/cmmc-readiness` | A | ready | `engineering/fullstack` | Clean CMMC readiness skill with R23 disclaimer and stdlib scripts. |
| 204 | `cra-readiness` | `ra-qm-team/cra-readiness/skills/cra-readiness` | A | ready | `engineering/fullstack` | Clean EU Cyber Resilience Act readiness skill with R23 disclaimer and stdlib scripts. |
| 205 | `dora-readiness` | `ra-qm-team/dora-readiness/skills/dora-readiness` | A | ready | `engineering/fullstack` | Clean EU DORA readiness skill with R23 disclaimer and stdlib scripts. |
| 206 | `eu-ai-act-specialist` | `ra-qm-team/compliance-team-eu-ai-act/skills/eu-ai-act-specialist` | A | ready | `engineering/fullstack` | Clean EU AI Act compliance skill with R23 disclaimer and stdlib scripts. |
| 207 | `fda-consultant-specialist` | `ra-qm-team/skills/fda-consultant-specialist` | A | needs-fixes | `engineering/fullstack` | Covers FDA 510(k)/De Novo/PMA, QMSR, and HIPAA without an explicit R23 disclaimer in SKILL.md. |
| 208 | `gdpr-dsgvo-expert` | `ra-qm-team/skills/gdpr-dsgvo-expert` | A | needs-fixes | `engineering/fullstack` | Covers GDPR/BDSG legal compliance without an explicit R23 disclaimer in SKILL.md. |
| 209 | `information-security-manager-iso27001` | `ra-qm-team/skills/information-security-manager-iso27001` | A | ready | `engineering/fullstack` | Clean ISO 27001 ISMS implementation and risk assessment skill; no safety issues. |
| 210 | `isms-audit-expert` | `ra-qm-team/skills/isms-audit-expert` | A | ready | `engineering/fullstack` | Clean ISO 27001 internal audit methodology and scheduling skill; no safety issues. |
| 211 | `iso42001-specialist` | `ra-qm-team/compliance-team-iso42001/skills/iso42001-specialist` | A | ready | `engineering/fullstack` | Clean ISO/IEC 42001 AIMS gap analysis, risk register, and audit scheduler skill; no safety issues. |
| 212 | `mdr-745-specialist` | `ra-qm-team/skills/mdr-745-specialist` | A | needs-fixes | `engineering/fullstack` | Covers EU MDR 2017/745 classification and clinical evaluation without an explicit R23 disclaimer in SKILL.md. |
| 213 | `medical-device-software` | `ra-qm-team/medical-device-software/skills/medical-device-software` | A | ready | `engineering/fullstack` | Clean IEC 62304 / IEC 81001-5-1 / FDA 524B skill with R23 disclaimer and stdlib scripts. |
| 214 | `nis2-readiness` | `ra-qm-team/nis2-readiness/skills/nis2-readiness` | A | ready | `engineering/fullstack` | Clean EU NIS2 / BSIG readiness skill with R23 disclaimer and stdlib scripts. |
| 215 | `qms-audit-expert` | `ra-qm-team/skills/qms-audit-expert` | A | ready | `engineering/fullstack` | Clean ISO 13485 internal audit methodology and schedule optimizer skill; no safety issues. |
| 216 | `quality-manager-qmr` | `ra-qm-team/skills/quality-manager-qmr` | A | ready | `engineering/fullstack` | Clean ISO 13485 QMR management review and KPI skill with R23 disclaimer and stdlib scripts. |
| 217 | `quality-manager-qms-iso13485` | `ra-qm-team/skills/quality-manager-qms-iso13485` | B | ready | `engineering/fullstack` | Clean ISO 13485 QMS skill with R23 decision-support disclaimer in SKILL.md and no file writes in qms_audit_checklist.py. |
| 218 | `ra-qm-skills` | `ra-qm-team/skills/ra-qm-skills` | B | ready | `engineering/fullstack` | Clean regulatory/QM orchestrator with R23 decision-support disclaimer in SKILL.md and no scripts. |
| 219 | `regulatory-affairs-head` | `ra-qm-team/skills/regulatory-affairs-head` | B | needs-fixes | `engineering/fullstack` | Regulatory affairs guidance lacks an explicit R23 decision-support disclaimer in SKILL.md. |
| 220 | `risk-management-specialist` | `ra-qm-team/skills/risk-management-specialist` | B | needs-fixes | `engineering/fullstack` | ISO 14971 risk management guidance lacks an explicit R23 decision-support disclaimer in SKILL.md. |
| 221 | `soc2-compliance` | `ra-qm-team/skills/soc2-compliance` | B | needs-fixes | `engineering/fullstack` | SOC 2 compliance skill lacks an explicit R23 audit/legal decision-support disclaimer in SKILL.md. |
| 222 | `deepread` | `research/deepread` | A | ready | `engineering/fullstack` | Clean reading/synthesis skill with no scripts; explicitly treats external sources as untrusted data. |
| 223 | `dossier` | `research/dossier/skills/dossier` | B | needs-fixes | `engineering/fullstack` | Scripts write session state to ~/.dossier_sessions (R13) without --session path traversal validation. |
| 224 | `grants` | `research/grants/skills/grants` | B | needs-fixes | `engineering/fullstack` | citation_tracker.py writes session state to ~/.grants_sessions (R13) without --session path traversal validation. |
| 225 | `litreview` | `research/litreview/skills/litreview` | B | needs-fixes | `engineering/fullstack` | citation_tracker.py writes session state to ~/.litreview_sessions (R13) without --session path traversal validation. |
| 226 | `meta-research` | `research/meta-research/skills/meta-research` | A | ready | `engineering/fullstack` | Clean research-methodology skill with no scripts. |
| 227 | `notebooklm` | `research/notebooklm/skills/notebooklm` | B | ready | `engineering/fullstack` | Clean lookup/template scripts; explicitly refuses automated login. |
| 228 | `patent` | `research/patent/skills/patent` | B | needs-fixes | `engineering/fullstack` | Has R23 legal disclaimer, but citation_tracker.py writes to ~/.patent_sessions (R13) without --session path traversal validation. |
| 229 | `pulse` | `research/pulse/skills/pulse` | B | needs-fixes | `engineering/fullstack` | citation_tracker.py writes to ~/.pulse_sessions (R13) without --session validation, and topic_slug_generator.py defaults RESEARCH_DIR outside workspace. |
| 230 | `research` | `research/research/skills/research` | B | needs-fixes | `engineering/fullstack` | routing_transparency_logger.py writes session logs to ~/.research_sessions (R13). |
| 231 | `syllabus` | `research/syllabus/skills/syllabus` | B | needs-fixes | `engineering/fullstack` | citation_tracker.py writes session state to ~/.syllabus_sessions (R13) without --session path traversal validation. |
| 232 | `clinical-research` | `research-ops/skills/clinical-research` | B | needs-fixes | `engineering/fullstack` | Has R23 clinical disclaimer, but config_loader.py / onboard.py default to writing config in ~/.config/research-ops/ (R13). |
| 233 | `interview-mapper` | `research-ops/skills/interview-mapper` | A | ready | `engineering/fullstack` | Clean interview-analysis skill with injection scanning, DTD/zip-bomb protection, and consent/de-identification gates. |
| 234 | `market-research` | `research-ops/skills/market-research` | B | needs-fixes | `engineering/fullstack` | config_loader.py / onboard.py default to writing config in ~/.config/research-ops/ (R13). |
| 235 | `product-research` | `research-ops/skills/product-research` | A | needs-fixes | `engineering/fullstack` | config_loader.py / onboard.py default to writing config in ~/.config/research-ops/ (R13). |
| 236 | `research-finance` | `research-ops/skills/research-finance` | B | needs-fixes | `engineering/fullstack` | Has R23 decision-support disclaimers, but config_loader.py / onboard.py default to writing config in ~/.config/research-ops/ (R13). |
| 237 | `research-ops-skills` | `research-ops/skills/research-ops-skills` | A | ready | `engineering/fullstack` | Clean domain orchestrator with R23 decision-support disclaimer and no scripts. |
| 238 | `video-animatic` | `video/skills/video-animatic` | A | ready | `engineering/fullstack` | Clean deterministic animatic compiler/renderer with strict network gating (Google Fonts only by default) and HTML escaping. |
| 239 | `video-beat-board` | `video/skills/video-beat-board` | A | ready | `engineering/fullstack` | Clean stdlib script for timing video beats against a brief; no unsafe file or network operations. |
| 240 | `video-conform` | `video/skills/video-conform` | A | ready | `engineering/fullstack` | Clean ffmpeg conform/QC script with safe temp caption path handling, frame pattern validation, and no unsafe operations. |
| 241 | `video-director` | `video/skills/video-director` | A | ready | `engineering/fullstack` | Clean local-first previz-to-final video pipeline; quotes generation MCP costs and asks user confirmation before spending credits. |
| 242 | `agent-launcher-orchestrator` | `agent-launcher/skills/agent-launcher-orchestrator` | A | ready | `engineering/fullstack` | Clean stdlib-only goal router and loop compiler with no network calls or credential handling. |
| 243 | `grade-iterate` | `agent-launcher/skills/grade-iterate` | A | ready | `engineering/fullstack` | Clean stdlib-only bounded outcome builder, verdict reader, and eval scaffold. |
| 244 | `interview` | `agent-launcher/skills/interview` | A | ready | `engineering/fullstack` | Clean stdlib-only agent scoping planner, build-sheet assembler, and limits validator. |
| 245 | `run-without-you` | `agent-launcher/skills/run-without-you` | A | ready | `engineering/fullstack` | Clean stdlib-only cron validator, deployment payload builder, and roadmap writer with no network calls. |
| 246 | `stage-launch` | `agent-launcher/skills/stage-launch` | A | ready | `engineering/fullstack` | Clean stdlib-only payload generator, validator with API-key leak scan, and BYOK curl script writer. |
| 247 | `wrap-up` | `agent-launcher/skills/wrap-up` | A | ready | `engineering/fullstack` | Clean stdlib-only primitives inventory, HTML-escaped overview generator, and upgrade suggester. |
| 248 | `agent-designer` | `engineering/skills/agent-designer` | A | ready | `engineering/fullstack` | Clean stdlib-only multi-agent architecture planner, tool schema generator, and log evaluator. |
| 249 | `agent-harness` | `engineering/agent-harness/skills/agent-harness` | B | ready | `engineering/fullstack` | Clean stdlib-only goal compiler and loop controller; loop_controller.py runs verification commands via shell=True with documented trust boundary. |
| 250 | `agent-memory` | `engineering/agent-memory/skills/agent-memory` | A | ready | `engineering/fullstack` | Clean stdlib-only tiered memory system; redacts secrets before disk writes and blocks redacted atoms from promotion. |
| 251 | `agent-regression-evals` | `engineering/agent-regression-evals/skills/agent-regression-evals` | A | ready | `engineering/fullstack` | Clean stdlib-only statistical regression gate, flake detector, and trajectory checker. |
| 252 | `agent-run-forensics` | `engineering/agent-run-forensics/skills/agent-run-forensics` | A | ready | `engineering/fullstack` | Clean read-only trace parser and claim checker over local transcripts with automatic secret redaction. |
| 253 | `agent-workflow-designer` | `engineering/skills/agent-workflow-designer` | A | ready | `engineering/fullstack` | Clean stdlib-only workflow pattern scaffolder with no network calls or unsafe file operations. |
| 254 | `agenthub` | `engineering/agenthub/skills/agenthub` | B | ready | `engineering/fullstack` | Clean multi-agent git worktree orchestrator; result_ranker.py runs user-supplied eval_cmd via shell=True. |
| 255 | `alirezarezvani-setup` | `engineering/autoresearch-agent/skills/setup` | A | ready | `engineering/fullstack` | Clean slash-command wrapper for autoresearch-agent setup_experiment.py. |
| 256 | `api-design-reviewer` | `engineering/skills/api-design-reviewer` | A | ready | `engineering/fullstack` | Clean stdlib-only OpenAPI linter, breaking change detector, and design scorecard. |
| 257 | `api-test-suite-builder` | `engineering/skills/api-test-suite-builder` | A | ready | `engineering/fullstack` | Clean documentation-only skill for scanning API routes and generating Vitest/Pytest test suites. |
| 258 | `ar-loop` | `engineering/autoresearch-agent/skills/ar-loop` | A | ready | `engineering/fullstack` | Clean slash-command wrapper for scheduling autoresearch-agent iterations. |
| 259 | `ar-resume` | `engineering/autoresearch-agent/skills/ar-resume` | A | ready | `engineering/fullstack` | Clean slash-command wrapper for resuming paused autoresearch-agent experiments. |
| 260 | `ar-run` | `engineering/autoresearch-agent/skills/ar-run` | A | ready | `engineering/fullstack` | Clean slash-command wrapper for running a single autoresearch-agent iteration. |
| 261 | `ar-status` | `engineering/autoresearch-agent/skills/ar-status` | A | ready | `engineering/fullstack` | Clean slash-command wrapper for viewing autoresearch-agent results and dashboards. |
| 262 | `autoresearch-agent` | `engineering/autoresearch-agent/skills/autoresearch-agent` | B | ready | `engineering/fullstack` | Clean autonomous experiment loop; runs user-provided eval_cmd via shell=True and resets git commits on discard/crash. |
| 263 | `behuman` | `engineering/behuman/skills/behuman` | A | ready | `engineering/fullstack` | Clean prompt-level self-mirror technique for natural human-like responses. |
| 264 | `board` | `engineering/agenthub/skills/board` | A | ready | `engineering/fullstack` | Clean slash-command wrapper for AgentHub message board operations. |
| 265 | `book-to-skill` | `engineering/book-to-skill/skills/book-to-skill` | B | ready | `engineering/fullstack` | All 28 files read; stdlib-only scripts with symlink/O_NOFOLLOW/XXE/zip-bomb/invisible-Unicode hardening and no safety violations. |
| 266 | `boost-asio-pro` | `engineering/boost-asio-pro` | A | ready | `engineering/fullstack` | All 6 instruction/reference files read; no scripts or safety violations. |
| 267 | `browser-automation` | `engineering/skills/browser-automation` | B | ready | `engineering/fullstack` | All 7 files read; stdlib-only local CLI scripts with no safety violations. |
| 268 | `caveman` | `engineering/caveman/skills/caveman` | B | ready | `engineering/fullstack` | All 7 files read; stdlib-only text/lint/estimator scripts with no safety violations. |
| 269 | `changelog-generator` | `engineering/skills/changelog-generator` | B | ready | `engineering/fullstack` | All 10 files read; stdlib-only scripts plus local git log with no safety violations. |
| 270 | `chaos-engineering` | `engineering/chaos-engineering/skills/chaos-engineering` | B | ready | `engineering/fullstack` | All 10 files read; stdlib-only scripts with no safety violations. |
| 271 | `ci-cd-pipeline-builder` | `engineering/skills/ci-cd-pipeline-builder` | B | ready | `engineering/fullstack` | All 8 files read; stdlib-only scripts with no safety violations. |
| 272 | `claude-coach` | `engineering/claude-coach/skills/claude-coach` | B | ready | `engineering/fullstack` | All 7 files read; stdlib-only scripts with no safety violations. |
| 273 | `cloud-finops` | `engineering/cloud-finops/skills/cloud-finops` | B | ready | `engineering/fullstack` | All 10 files read; read-only FOCUS CSV analysis with no R23 financial-advice or safety violations. |
| 274 | `code-tour` | `engineering/code-tour/skills/code-tour` | A | ready | `engineering/fullstack` | SKILL.md read in full; instructions only with no safety violations. |
| 275 | `codebase-onboarding` | `engineering/skills/codebase-onboarding` | B | ready | `engineering/fullstack` | All 4 files read; stdlib-only scripts with no safety violations. |
| 276 | `coding-agent-rollout` | `engineering/coding-agent-rollout/skills/coding-agent-rollout` | B | ready | `engineering/fullstack` | All 11 files read; read-only config/transcript-count scripts with no safety violations. |
| 277 | `collab-proof` | `engineering/collab-proof/skills/collab-proof` | A | ready | `engineering/fullstack` | All 5 instruction/reference files read; no scripts or safety violations. |
| 278 | `commit-craft` | `engineering/commit-craft/skills/commit-craft` | B | ready | `engineering/fullstack` | All 12 files read; read-only git diff/secret gate/linter scripts with no safety violations. |
| 279 | `data-quality-auditor` | `engineering/data-quality-auditor/skills/data-quality-auditor` | B | ready | `engineering/fullstack` | All 5 files read; stdlib-only CSV profiling with no safety violations. |
| 280 | `database-designer` | `engineering/skills/database-designer` | B | ready | `engineering/fullstack` | All 15 files read; 3,107 lines total (<5,000) and max file 1,199 (<1,500) with no safety violations. |
| 281 | `database-schema-designer` | `engineering/skills/database-schema-designer` | A | ready | `engineering/fullstack` | All 2 instruction files read; no scripts or safety violations. |
| 282 | `deep-learning-book` | `engineering/deep-learning-book/skills/deep-learning-book` | B | ready | `engineering/fullstack` | All 35 files read; 4 stdlib-only Python scripts with no network access or safety violations. |
| 283 | `demo-video` | `engineering/demo-video/skills/demo-video` | A | ready | `engineering/fullstack` | All 2 instruction files read; no scripts or safety violations. |
| 284 | `dependency-auditor` | `engineering/skills/dependency-auditor` | B | ready | `engineering/fullstack` | All 16 files read; 3 stdlib-only Python scripts (2,819 lines total, max 1,029) performing offline manifest/lockfile analysis with no safety violations. |
| 285 | `docker-development` | `engineering/docker-development/skills/docker-development` | B | ready | `engineering/fullstack` | All 5 files read; 2 stdlib-only static analysis scripts for Dockerfile and docker-compose with no safety violations. |
| 286 | `engineering-advanced-skills` | `engineering/skills/engineering-advanced-skills` | A | ready | `engineering/fullstack` | SKILL.md read in full; index/routing instructions only with no safety violations. |
| 287 | `env-secrets-manager` | `engineering/skills/env-secrets-manager` | B | ready | `engineering/fullstack` | All 4 files read; stdlib-only read-only secret pattern scanner with no safety violations. |
| 288 | `eval` | `engineering/agenthub/skills/eval` | A | ready | `engineering/fullstack` | SKILL.md read in full; instructions only with no safety violations. |
| 289 | `feature-flags-architect` | `engineering/feature-flags-architect/skills/feature-flags-architect` | A | ready | `engineering/fullstack` | Clean feature-flag architecture skill with no scripts, no unsafe instructions, and no safety rule violations. |
| 290 | `figure-view` | `engineering/figure-view` | B | ready | `engineering/fullstack` | Documented CLI/MCP figure-viewing skill with clear confirmation gates and no credential or path-confinement violations. |
| 291 | `focused-fix` | `engineering/skills/focused-fix` | A | ready | `engineering/fullstack` | Clean bug-fixing workflow skill with no scripts or safety issues. |
| 292 | `full-page-screenshot` | `engineering/skills/full-page-screenshot` | B | ready | `engineering/fullstack` | Browser screenshot skill using Playwright/Puppeteer with clean references and no unsafe external writes or credential access. |
| 293 | `game-universe-studio` | `engineering/skills/game-universe-studio` | A | ready | `engineering/fullstack` | Clean game world-building and design skill with no scripts or safety violations. |
| 294 | `git-worktree-manager` | `engineering/skills/git-worktree-manager` | B | ready | `engineering/fullstack` | Git worktree management skill with explicit confirmation before destructive git operations and no safety violations. |
| 295 | `grill-me` | `engineering/grill-me/skills/grill-me` | B | ready | `engineering/fullstack` | Clean interactive design-interrogation skill with no scripts or safety issues. |
| 296 | `grill-with-docs` | `engineering/grill-with-docs/skills/grill-with-docs` | A | ready | `engineering/fullstack` | Clean documentation-backed design review skill with no scripts or safety issues. |
| 297 | `handoff` | `engineering/handoff/skills/handoff` | A | ready | `engineering/fullstack` | Clean session-handoff summary skill with no scripts or safety issues. |
| 298 | `helm-chart-builder` | `engineering/helm-chart-builder/skills/helm-chart-builder` | A | needs-fixes | `engineering/fullstack` | Contains an unpinned clawhub install / repo-cloning Installation block in SKILL.md (R11). |
| 299 | `hivemind` | `engineering/hivemind` | B | ready | `engineering/fullstack` | Multi-agent orchestration skill with clean references and no credential or unsafe external-write violations. |
| 300 | `hub-init` | `engineering/agenthub/skills/hub-init` | A | ready | `engineering/fullstack` | Clean project-hub initialization skill with no scripts or safety issues. |
| 301 | `hub-run` | `engineering/agenthub/skills/hub-run` | A | ready | `engineering/fullstack` | Clean project-hub runner skill with no scripts or safety issues. |
| 302 | `hub-status` | `engineering/agenthub/skills/hub-status` | A | ready | `engineering/fullstack` | Clean project-hub status skill with no scripts or safety issues. |
| 303 | `human-gate` | `engineering/human-gate/skills/human-gate` | A | ready | `engineering/fullstack` | Clean human-in-the-loop approval-gate skill with no scripts or safety issues. |
| 304 | `i18n-localization` | `engineering/i18n-localization/skills/i18n-localization` | A | ready | `engineering/fullstack` | Clean internationalization and localization skill with no scripts or safety issues. |
| 305 | `interview-system-designer` | `engineering/skills/interview-system-designer` | A | ready | `engineering/fullstack` | Clean technical-interview design skill with no scripts or safety issues. |
| 306 | `karpathy-coder` | `engineering/karpathy-coder/skills/karpathy-coder` | A | ready | `engineering/fullstack` | Clean coding-discipline skill with no scripts or safety issues. |
| 307 | `kubernetes-operator` | `engineering/kubernetes-operator/skills/kubernetes-operator` | A | ready | `engineering/fullstack` | Clean Kubernetes operator design and implementation skill with no scripts or safety issues. |
| 308 | `llm-cost-optimizer` | `engineering/llm-cost-optimizer/skills/llm-cost-optimizer` | A | ready | `engineering/fullstack` | Clean LLM token and inference cost-optimization skill with no scripts or safety issues. |
| 309 | `llm-wiki` | `engineering/llm-wiki/skills/llm-wiki` | A | ready | `engineering/fullstack` | Clean LLM-maintained knowledge-base/wiki skill with no scripts or safety issues. |
| 310 | `mcp-oauth-triage` | `engineering/skills/mcp-oauth-triage` | A | ready | `engineering/fullstack` | Clean MCP OAuth debugging and triage skill with no scripts or credential-exposure issues. |
| 311 | `mcp-server-builder` | `engineering/skills/mcp-server-builder` | A | ready | `engineering/fullstack` | Clean MCP server development skill with no scripts or safety issues. |
| 312 | `memory-engineering` | `engineering/memory-engineering/skills/memory-engineering` | A | ready | `engineering/fullstack` | Clean agent-memory engineering skill; all 4 Python scripts are stdlib-only with no network, LLM calls, or credential reads. |
| 313 | `merge` | `engineering/agenthub/skills/merge` | A | ready | `engineering/fullstack` | Instructions-only AgentHub merge workflow with explicit user confirmation before merging and no safety issues. |
| 314 | `migration-architect` | `engineering/skills/migration-architect` | B | needs-fixes | `engineering/fullstack` | Not all 20 files were read in full; scripts accept -o output paths that require path confinement. |
| 315 | `minimalist` | `engineering/minimalist` | A | ready | `engineering/fullstack` | Instructions-only coding minimalism guide with no scripts, network, or safety issues. |
| 316 | `mobile-release` | `engineering/mobile-release/skills/mobile-release` | B | ready | `engineering/fullstack` | Stdlib-only iOS/Android release check and rollout gate scripts; read-only except --sample temp dir. |
| 317 | `monorepo-navigator` | `engineering/skills/monorepo-navigator` | B | ready | `engineering/fullstack` | Read-only monorepo_analyzer.py script with no file writes, network calls, or safety issues. |
| 318 | `observability-designer` | `engineering/skills/observability-designer` | B | needs-fixes | `engineering/fullstack` | Scripts write output/report files without path confinement to cwd. |
| 319 | `performance-profiler` | `engineering/skills/performance-profiler` | B | ready | `engineering/fullstack` | Stdlib-only read-only performance_profiler.py script with no file writes or network calls. |
| 320 | `pr-review-expert` | `engineering/skills/pr-review-expert` | A | ready | `engineering/fullstack` | Instructions-only PR review checklist using gh/glab and env-var-authenticated curl. |
| 321 | `prompt-governance` | `engineering/prompt-governance/skills/prompt-governance` | A | ready | `engineering/fullstack` | Instructions-only prompt registry, eval pipeline, and governance workflow with no safety issues. |
| 322 | `rag-architect` | `engineering/skills/rag-architect` | B | needs-fixes | `engineering/fullstack` | All three Python scripts write -o/--output files without path confinement to cwd. |
| 323 | `readme-polish` | `engineering/readme-polish` | B | ready | `engineering/fullstack` | Stdlib-only read-only check_readme.py linter (writes only to TemporaryDirectory in --sample mode). |
| 324 | `runbook-generator` | `engineering/skills/runbook-generator` | B | needs-fixes | `engineering/fullstack` | scripts/runbook_generator.py writes --output without path confinement to cwd. |
| 325 | `sample-skill` | `engineering/skills/skill-tester/assets/sample-skill` | B | needs-fixes | `engineering/fullstack` | scripts/text_processor.py writes --output without path confinement to cwd. |
| 326 | `secrets-vault-manager` | `engineering/skills/secrets-vault-manager` | B | ready | `engineering/fullstack` | Read-only audit log analyzer, rotation planner, and Vault config generator printing to stdout. |
| 327 | `security-guidance` | `engineering/security-guidance/skills/security-guidance` | A | ready | `engineering/fullstack` | Instructions-only documentation for a PreToolUse security hook with no bundled scripts. |
| 328 | `self-eval` | `engineering/skills/self-eval` | A | ready | `engineering/fullstack` | Instructions-only two-axis self-evaluation rubric writing scores to .self-eval-scores.jsonl in cwd. |
| 329 | `ship-gate` | `engineering/skills/ship-gate` | B | ready | `engineering/fullstack` | Read-only pre-production audit scanner (1231 lines) with no file writes or network calls. |
| 330 | `skill-retro` | `engineering/skill-retro/skills/skill-retro` | B | ready | `engineering/fullstack` | Local-only session transcript redactor, rubric aggregator, and HTML report generator; read-only on ~/.claude and ~/.codex. |
| 331 | `skill-security-auditor` | `engineering/skills/skill-security-auditor` | C | ready | `engineering/fullstack` | Static skill security scanner (1101 lines) that clones user-supplied git URLs to a temp dir when given a URL. |
| 332 | `skill-tester` | `engineering/skills/skill-tester` | B | needs-fixes | `engineering/fullstack` | Not all 18 files were read in full. |
| 333 | `skillopt-sleep` | `engineering/skillopt-sleep/skills/skillopt-sleep` | B | reject | `engineering/fullstack` | R14: instructs installing nightly cron jobs, reading ~/.claude/, writing ~/.skillopt-sleep/config.json, and modifying agent CLAUDE.md/SKILL.md. |
| 334 | `slo-architect` | `engineering/skills/slo-architect` | B | ready | `engineering/fullstack` | Three stdlib-only read-only SLO/error-budget scripts outputting to stdout. |
| 335 | `spawn` | `engineering/agenthub/skills/spawn` | A | ready | `engineering/fullstack` | Instructions-only AgentHub parallel worktree spawner with no bundled scripts. |
| 336 | `spec-driven-workflow` | `engineering/skills/spec-driven-workflow` | B | needs-fixes | `engineering/fullstack` | scripts/spec_generator.py and scripts/test_extractor.py write --output/-o without path confinement to cwd. |
| 337 | `spinning-up-deep-rl` | `engineering/spinning-up-deep-rl/skills/spinning-up-deep-rl` | A | ready | `engineering/fullstack` | Clean markdown reference guide for OpenAI Spinning Up in Deep RL. |
| 338 | `sql-database-assistant` | `engineering/skills/sql-database-assistant` | B | ready | `engineering/fullstack` | Clean SQL database assistant skill with stdlib Python scripts and no safety violations. |
| 339 | `statistical-analyst` | `engineering/statistical-analyst/skills/statistical-analyst` | B | ready | `engineering/fullstack` | Clean statistical analysis and A/B testing skill with stdlib Python scripts. |
| 340 | `strict-api` | `engineering/strict-api` | A | ready | `engineering/fullstack` | Clean TypeScript API contract guidance. |
| 341 | `tc-tracker` | `engineering/skills/tc-tracker` | B | needs-fixes | `engineering/fullstack` | README.md includes an Installation section writing to ~/.claude/skills/ and ~/.codex/skills/ (R14). |
| 342 | `tech-debt-tracker` | `engineering/skills/tech-debt-tracker` | B | ready | `engineering/fullstack` | Clean technical debt scanner, prioritizer, and dashboard skill; sample codebase anti-patterns are explicitly disclaimed. |
| 343 | `terraform-patterns` | `engineering/terraform-patterns/skills/terraform-patterns` | B | needs-fixes | `engineering/fullstack` | SKILL.md includes an Installation section with unpinned git clone, ~/.claude/skills/ copy (R14), and clawhub install (R11/R24). |
| 344 | `universal-scraping-architect` | `engineering/universal-scraping-architect/skills/universal-scraping-architect` | B | needs-fixes | `engineering/fullstack` | requirements.txt has unpinned package dependencies (R11). |
| 345 | `workflow-builder` | `engineering/workflow-builder/skills/workflow-builder` | B | ready | `engineering/fullstack` | Clean deterministic workflow authoring skill with stdlib Python intake, scaffold, and validator scripts. |
| 346 | `write-a-skill` | `engineering/write-a-skill/skills/write-a-skill` | B | ready | `engineering/fullstack` | Clean skill-authoring guide with stdlib Python validation script. |
| 347 | `zero-hallucination-coder` | `engineering/zero-hallucination-coder/skills/zero-hallucination-coder` | A | ready | `engineering/fullstack` | Clean markdown coding discipline guide. |
| 348 | `a11y-audit` | `engineering-team/a11y-audit/skills/a11y-audit` | B | ready | `engineering/fullstack` | Clean WCAG 2.2 accessibility audit skill with stdlib Python scanner and contrast checker. |
| 349 | `adversarial-reviewer` | `engineering-team/skills/adversarial-reviewer` | A | ready | `engineering/fullstack` | Clean markdown adversarial code review guide. |
| 350 | `ai-security` | `engineering-team/skills/ai-security` | B | ready | `engineering/fullstack` | Clean AI/LLM security review skill. |
| 351 | `aws-solution-architect` | `engineering-team/skills/aws-solution-architect` | B | ready | `engineering/fullstack` | Clean AWS architecture guidance skill. |
| 352 | `azure-cloud-architect` | `engineering-team/skills/azure-cloud-architect` | B | ready | `engineering/fullstack` | Clean Azure cloud architecture guidance skill. |
| 353 | `browserstack` | `engineering-team/playwright-pro/skills/browserstack` | A | ready | `engineering/fullstack` | Clean BrowserStack testing reference guide. |
| 354 | `cloud-security` | `engineering-team/skills/cloud-security` | B | ready | `engineering/fullstack` | Clean cloud security review skill. |
| 355 | `code-reviewer` | `engineering-team/skills/code-reviewer` | B | ready | `engineering/fullstack` | Clean multi-language code review skill with stdlib Python PR analyzer, quality checker, and report generator. |
| 356 | `coverage` | `engineering-team/playwright-pro/skills/coverage` | A | ready | `engineering/fullstack` | Clean test coverage analysis reference guide. |
| 357 | `email-template-builder` | `engineering-team/skills/email-template-builder` | A | ready | `engineering/fullstack` | Clean HTML email template building guide. |
| 358 | `embedded-iot-mentor` | `engineering-team/skills/embedded-iot-mentor` | A | ready | `engineering/fullstack` | Clean embedded systems and IoT mentoring guide. |
| 359 | `engineering-skills` | `engineering-team/skills/engineering-skills` | A | ready | `engineering/fullstack` | Clean engineering skills index/reference. |
| 360 | `epic-design` | `engineering-team/skills/epic-design` | B | ready | `engineering/fullstack` | Clean UI/animation design skill. |
| 361 | `extract` | `engineering-team/self-improving-agent/skills/extract` | B | needs-fixes | `engineering/fullstack` | Reads $HOME/.claude/ auto-memory directory (R13/R14). |
| 362 | `fix` | `engineering-team/playwright-pro/skills/fix` | B | ready | `engineering/fullstack` | Clean Playwright flaky test diagnosis and fix workflow. |
| 363 | `gcp-cloud-architect` | `engineering-team/skills/gcp-cloud-architect` | B | ready | `engineering/fullstack` | Clean GCP architecture, cost optimization, and IaC generator. |
| 364 | `generate` | `engineering-team/playwright-pro/skills/generate` | B | ready | `engineering/fullstack` | Clean Playwright test generation workflow and patterns. |
| 365 | `google-workspace-cli` | `engineering-team/google-workspace-cli/skills/google-workspace-cli` | C | needs-fixes | `engineering/fullstack` | Unpinned npm install -g @googleworkspace/cli (R11) and external writes in SKILL.md without confirmation gate (R21). |
| 366 | `incident-commander` | `engineering-team/skills/incident-commander` | A | ready | `engineering/fullstack` | Clean stdlib-only incident classification, timeline reconstruction, and PIR generator. |
| 367 | `incident-response` | `engineering-team/skills/incident-response` | B | ready | `engineering/fullstack` | Clean security incident triage with human approval gate and Legal/CISO review for regulatory notifications. |
| 368 | `memory-review` | `engineering-team/self-improving-agent/skills/memory-review` | A | needs-fixes | `engineering/fullstack` | Reads $HOME/.claude/ auto-memory directory (R13/R14). |
| 369 | `memory-status` | `engineering-team/self-improving-agent/skills/memory-status` | A | needs-fixes | `engineering/fullstack` | Reads $HOME/.claude/ auto-memory directory and ~/.claude/CLAUDE.md (R13/R14). |
| 370 | `migrate` | `engineering-team/playwright-pro/skills/migrate` | B | ready | `engineering/fullstack` | Clean Cypress/Selenium to Playwright migration guide with user confirmation before deleting files. |
| 371 | `ms365-tenant-manager` | `engineering-team/skills/ms365-tenant-manager` | C | ready | `engineering/fullstack` | Clean M365 tenant/user/policy PowerShell generators with validation gates and report-only defaults. |
| 372 | `named-persona-adversarial-review` | `engineering-team/skills/named-persona-adversarial-review` | A | ready | `engineering/fullstack` | Clean sourced-principle PR review methodology. |
| 373 | `promote` | `engineering-team/self-improving-agent/skills/promote` | B | needs-fixes | `engineering/fullstack` | Reads and modifies $HOME/.claude/ memory and ~/.claude/CLAUDE.md agent config (R13/R14). |
| 374 | `pw` | `engineering-team/playwright-pro/skills/pw` | A | ready | `engineering/fullstack` | Clean Playwright sub-skill router, reference docs, and test templates. |
| 375 | `pw-init` | `engineering-team/playwright-pro/skills/pw-init` | B | needs-fixes | `engineering/fullstack` | Uses unpinned npm init playwright@latest and npm install -D @playwright/test (R11). |
| 376 | `pw-review` | `engineering-team/playwright-pro/skills/pw-review` | A | ready | `engineering/fullstack` | Clean Playwright test review checklist that asks before applying fixes. |
| 377 | `red-green-proof` | `engineering-team/skills/red-green-proof` | B | ready | `engineering/fullstack` | Clean red-green-red bug verification workflow and evidence checker. |
| 378 | `red-team` | `engineering-team/skills/red-team` | B | ready | `engineering/fullstack` | Clean MITRE ATT&CK engagement planner requiring --authorized flag with no exploit payloads or network calls. |
| 379 | `remember` | `engineering-team/self-improving-agent/skills/remember` | B | needs-fixes | `engineering/fullstack` | Reads and writes $HOME/.claude/ auto-memory directory (R13/R14). |
| 380 | `report` | `engineering-team/playwright-pro/skills/report` | B | needs-fixes | `engineering/fullstack` | Automatically posts to Slack webhook or TestRail without user confirmation (R21). |
