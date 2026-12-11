# Taxonomy: markets, roles and audiences

**Version 1.0 · 2026-12-11** · 19 markets · 135 roles

> Generated from [`taxonomy/taxonomy.json`](taxonomy/taxonomy.json) by `scripts/build_taxonomy.py`. Edit the JSON, not this file.

Skilling is for everyone: every job, every field, and everyday life. Every skill is filed under
**one primary role** (written `market/role`, for example `product/pm`) and may list more.
Facets then say who it is for, how much they need to know, and what it does.

Markets marked **regulated** (finance, legal, health) carry an extra rule: skills there must say they
inform or assist, and must not present themselves as professional advice ([SAFETY.md R23](SAFETY.md#6-automatic-rejection)).

## Markets

| Market | Roles | For |
|---|---|---|
| [Everyday Life](#everyday) | 15 | For anyone, at home and in daily life. No technical knowledge needed. |
| [Software Engineering](#engineering) | 15 | Building, testing and running software. |
| [Product](#product) | 6 | Deciding what to build, for whom, and why. |
| [Data & Analytics](#data) | 5 | Turning data into answers. |
| [Design & Creative](#design) | 7 | Visual, audio and creative work. |
| [Marketing & Communications](#marketing) | 9 | Reaching and persuading people. |
| [Sales & Customers](#sales) | 6 | Winning and keeping customers. |
| [Business & Operations](#business) | 8 | Running and growing organisations. |
| [Finance & Accounting](#finance) | 6 | Money in organisations. Skills here inform; they do not give regulated financial advice. · **regulated** |
| [People & HR](#people) | 5 | Hiring, growing and supporting people. |
| [Legal & Compliance](#legal) | 6 | Law, regulation and risk. Skills here assist; they are not legal advice. · **regulated** |
| [Healthcare & Life Sciences](#health) | 7 | Care, health administration and research. Skills here support professionals and inform patients; they never replace a clinician. · **regulated** |
| [Education & Research](#education) | 7 | Teaching, studying and research. |
| [Science & Engineering (Non-Software)](#science-eng) | 6 | Physical sciences and traditional engineering. |
| [Built Environment & Trades](#built) | 5 | Buildings, property and skilled trades. |
| [Writing, Media & Publishing](#media) | 7 | Words, stories and journalism. |
| [Public Sector & Nonprofit](#public) | 5 | Government, policy and social impact. |
| [Hospitality, Retail & Services](#services) | 5 | Serving customers in person and online. |
| [Manufacturing, Logistics & Energy](#industry) | 5 | Making and moving physical things. |

<a id="everyday"></a>
## Everyday Life

For anyone, at home and in daily life. No technical knowledge needed.

| Role | Id | Example skills |
|---|---|---|
| Writing & Messages | `everyday/writing-help` | polite email or letter, complaint letter, rewrite in plain English |
| Personal Money & Budgeting | `everyday/money` | monthly budget, bill tracker, compare phone plans |
| Home & Household | `everyday/home` | cleaning schedule, moving checklist, repair troubleshooting |
| Cooking & Nutrition | `everyday/food` | meal plan from what's in the fridge, scale a recipe, grocery list |
| Fitness & Wellbeing | `everyday/health-fitness` | beginner workout plan, sleep routine, habit tracker |
| Travel & Trips | `everyday/travel` | itinerary planner, packing list, visa document checklist |
| Learning & Self-Study | `everyday/learning` | explain like I'm new, flashcards from notes, language practice |
| Jobs & Career | `everyday/career` | CV review, cover letter, interview practice |
| Productivity & Organising | `everyday/organising` | weekly planner, to-do triage, declutter digital files |
| Parenting & Family | `everyday/family` | kids' activity ideas, family calendar, bedtime story |
| Shopping & Consumer | `everyday/shopping` | compare products, return and refund letter, spot a scam |
| Forms & Paperwork | `everyday/paperwork` | fill in a government form, understand a letter, deadline tracker |
| Tech Help & Digital Life | `everyday/digital-help` | set up a new phone, organise photos, password hygiene |
| Hobbies & Crafts | `everyday/hobbies` | garden planner, knitting pattern helper, book club questions |
| Events & Celebrations | `everyday/events` | party planner, wedding checklist, speech writer |

<a id="engineering"></a>
## Software Engineering

Building, testing and running software.

| Role | Id | Example skills |
|---|---|---|
| Backend Engineer | `engineering/backend` | API design, database migrations, performance profiling |
| Frontend Engineer | `engineering/frontend` | component design, accessibility audit, web performance |
| Full-Stack Engineer | `engineering/fullstack` | scaffold an app, end-to-end feature, auth setup |
| Mobile Engineer | `engineering/mobile` | iOS/Android UI, app store release, offline sync |
| Forward Deployed Engineer | `engineering/fde` | customer integration, data onboarding, solution prototype |
| QA & Test Engineer | `engineering/qa` | test plan, end-to-end tests, bug report triage |
| DevOps, SRE & Platform | `engineering/devops` | CI pipeline, infrastructure as code, incident runbook |
| Data Engineer | `engineering/data-eng` | ETL pipeline, SQL optimisation, data quality checks |
| ML & AI Engineer | `engineering/ml-ai` | model evaluation, prompt engineering, build an agent or MCP server |
| Security Engineer | `engineering/security` | code security review, threat model, dependency audit |
| Embedded & Hardware | `engineering/embedded` | firmware review, datasheet summary, PCB checklist |
| Game Developer | `engineering/games` | game design doc, shader help, level design |
| Software Architect | `engineering/architecture` | architecture decision record, system design review, diagram as code |
| Engineering Manager | `engineering/eng-management` | 1:1 notes, sprint planning, postmortem |
| Code Review & Quality | `engineering/code-review` | review a pull request, refactor safely, write docs from code |

<a id="product"></a>
## Product

Deciding what to build, for whom, and why.

| Role | Id | Example skills |
|---|---|---|
| Product Manager | `product/pm` | PRD, prioritisation (RICE), user stories |
| Product Analyst | `product/analyst` | funnel analysis, A/B test readout, metric definitions |
| Product Designer (UX/UI) | `product/design` | design critique, user flow, design system |
| UX Researcher | `product/research` | interview guide, synthesise interviews, usability test plan |
| Program & Technical Program Manager | `product/program` | launch plan, RAID log, status report |
| Product Operations | `product/ops` | release notes, feedback triage, roadmap comms |

<a id="data"></a>
## Data & Analytics

Turning data into answers.

| Role | Id | Example skills |
|---|---|---|
| Data Analyst | `data/analyst` | clean a spreadsheet, pivot and chart, SQL query help |
| BI & Dashboards | `data/bi` | dashboard design, KPI definitions, report automation |
| Data Scientist | `data/scientist` | exploratory analysis, forecasting, feature engineering |
| Statistician | `data/statistics` | choose a test, power analysis, check assumptions |
| Spreadsheet Power User | `data/spreadsheets` | Excel formulas, Google Sheets automation, financial model tidy-up |

<a id="design"></a>
## Design & Creative

Visual, audio and creative work.

| Role | Id | Example skills |
|---|---|---|
| Graphic Designer | `design/graphic` | poster layout, colour palette, typography pairing |
| Brand Designer | `design/brand` | brand guidelines, logo brief, tone of voice |
| Motion & Animation | `design/motion` | animation timing, storyboard, explainer video script |
| Illustrator & Artist | `design/illustration` | art prompt, style reference, portfolio write-up |
| Photography & Video | `design/photo-video` | shot list, edit checklist, YouTube script |
| Music & Audio | `design/music-audio` | songwriting help, podcast show notes, mix checklist |
| Presentations & Decks | `design/presentations` | slide deck, speaker notes, pitch deck |

<a id="marketing"></a>
## Marketing & Communications

Reaching and persuading people.

| Role | Id | Example skills |
|---|---|---|
| Content Marketing | `marketing/content` | blog post, content calendar, repurpose a video |
| SEO & Search | `marketing/seo` | keyword research, on-page audit, meta descriptions |
| Social Media | `marketing/social` | post ideas, caption writer, community replies |
| Paid & Performance | `marketing/performance` | ad copy variants, campaign report, budget pacing |
| Growth | `marketing/growth` | experiment backlog, onboarding emails, referral programme |
| Product Marketing | `marketing/product-marketing` | positioning, launch messaging, competitor battlecard |
| Email & CRM | `marketing/email-crm` | newsletter, lifecycle sequence, segmentation |
| PR & Communications | `marketing/pr-comms` | press release, crisis statement, internal announcement |
| Brand Marketing | `marketing/brand` | campaign concept, brand audit, tagline options |

<a id="sales"></a>
## Sales & Customers

Winning and keeping customers.

| Role | Id | Example skills |
|---|---|---|
| Sales Development (SDR/BDR) | `sales/sdr` | prospect research, cold email, call opener |
| Account Executive | `sales/ae` | discovery questions, proposal, objection handling |
| Sales & Revenue Operations | `sales/revops` | pipeline report, CRM hygiene, forecast review |
| Customer Success | `sales/success` | QBR deck, health score, renewal plan |
| Customer Support | `sales/support` | reply drafting, help-centre article, ticket triage |
| Partnerships & BD | `sales/partnerships` | partner pitch, co-marketing plan, deal memo |

<a id="business"></a>
## Business & Operations

Running and growing organisations.

| Role | Id | Example skills |
|---|---|---|
| Founder & Entrepreneur | `business/founder` | business plan, investor update, pitch narrative |
| Small Business Owner | `business/small-business` | invoice, price list, local marketing |
| Strategy & Consulting | `business/strategy` | market sizing, SWOT, executive summary |
| Operations | `business/operations` | SOP writer, process map, vendor comparison |
| Project Manager | `business/project-management` | project plan, Gantt from tasks, meeting minutes |
| Business Analyst | `business/business-analyst` | requirements doc, process gap analysis, use cases |
| Procurement & Supply Chain | `business/procurement` | RFP, supplier scorecard, inventory plan |
| Executive & Office Admin | `business/admin` | calendar triage, travel booking brief, meeting agenda |

<a id="finance"></a>
## Finance & Accounting

Money in organisations. Skills here inform; they do not give regulated financial advice.

| Role | Id | Example skills |
|---|---|---|
| Accounting & Bookkeeping | `finance/accounting` | reconcile transactions, categorise expenses, month-end checklist |
| FP&A | `finance/fpa` | budget vs actual, three-statement model, variance commentary |
| Tax | `finance/tax` | tax document checklist, explain a tax notice, GST/VAT reconciliation |
| Audit & Controls | `finance/audit` | control test plan, sampling, audit memo |
| Investment Research | `finance/investment-research` | read an annual report, comparable companies, earnings call summary |
| Insurance | `finance/insurance` | policy comparison, claim letter, coverage summary |

<a id="people"></a>
## People & HR

Hiring, growing and supporting people.

| Role | Id | Example skills |
|---|---|---|
| Recruiting & Talent | `people/recruiting` | job description, interview scorecard, candidate outreach |
| HR Operations | `people/hr-ops` | policy draft, onboarding plan, leave tracker |
| Learning & Development | `people/learning-dev` | training plan, workshop outline, skills matrix |
| Compensation & Benefits | `people/compensation` | pay band review, benefits summary, offer letter |
| People Managers | `people/managers` | performance review, feedback script, team charter |

<a id="legal"></a>
## Legal & Compliance

Law, regulation and risk. Skills here assist; they are not legal advice.

| Role | Id | Example skills |
|---|---|---|
| Contracts | `legal/contracts` | contract review checklist, NDA summary, clause comparison |
| Compliance & Regulatory | `legal/compliance` | control mapping, policy gap check, regulatory change summary |
| Privacy & Data Protection | `legal/privacy` | privacy notice, DPIA, data map |
| Intellectual Property | `legal/ip` | licence identification, trademark search brief, prior art notes |
| Litigation & Disputes | `legal/litigation` | case chronology, document review, brief outline |
| Everyday Legal Questions | `legal/everyday-legal` | tenant rights explainer, small claims letter, read the fine print |

<a id="health"></a>
## Healthcare & Life Sciences

Care, health administration and research. Skills here support professionals and inform patients; they never replace a clinician.

| Role | Id | Example skills |
|---|---|---|
| Doctors & Clinicians | `health/clinicians` | clinical note structure, guideline summary, patient handout in plain language |
| Nursing & Allied Health | `health/nursing` | shift handover, care plan template, medication schedule |
| Pharmacy | `health/pharmacy` | drug information summary, patient counselling sheet, inventory check |
| Mental Health Practitioners | `health/mental-health` | session notes, psychoeducation handout, resource list |
| Healthcare Administration | `health/health-admin` | medical coding help, appointment letters, claims follow-up |
| Life Sciences & Biotech | `health/life-sciences` | protocol write-up, literature review, sequence analysis |
| Patients & Caregivers | `health/patients` | prepare for an appointment, understand a test result, caregiver schedule |

<a id="education"></a>
## Education & Research

Teaching, studying and research.

| Role | Id | Example skills |
|---|---|---|
| Teachers (School) | `education/teachers` | lesson plan, differentiated worksheet, marking rubric |
| Lecturers & Higher Education | `education/higher-ed` | syllabus, exam questions, feedback on essays |
| Students | `education/students` | study plan, essay structure, exam revision |
| Researchers & Academics | `education/researchers` | literature review, paper summary, citation formatting |
| Instructional Designers | `education/instructional-design` | course outline, learning objectives, quiz builder |
| Tutors & Coaches | `education/tutors` | practice problems, progress report, session plan |
| Librarians & Archivists | `education/librarians` | catalogue record, reading list, research guide |

<a id="science-eng"></a>
## Science & Engineering (Non-Software)

Physical sciences and traditional engineering.

| Role | Id | Example skills |
|---|---|---|
| Mechanical Engineering | `science-eng/mechanical` | design calculation check, BOM review, failure analysis |
| Civil & Structural | `science-eng/civil` | load calculation notes, site report, spec review |
| Electrical Engineering | `science-eng/electrical` | circuit analysis, datasheet comparison, wiring checklist |
| Chemistry & Chemical Engineering | `science-eng/chemical` | lab notebook, unit conversion, safety data sheet summary |
| Lab Scientists | `science-eng/lab` | experiment plan, results write-up, plot data |
| Environment & Sustainability | `science-eng/environment` | carbon footprint estimate, ESG report, impact assessment |

<a id="built"></a>
## Built Environment & Trades

Buildings, property and skilled trades.

| Role | Id | Example skills |
|---|---|---|
| Architects | `built/architecture` | design brief, planning application notes, spec writing |
| Construction | `built/construction` | site safety checklist, quote, schedule of works |
| Real Estate | `built/real-estate` | listing description, property comparison, tenant screening checklist |
| Interior Design | `built/interior` | mood board brief, room layout, materials list |
| Skilled Trades | `built/trades` | job quote, invoice, materials estimate |

<a id="media"></a>
## Writing, Media & Publishing

Words, stories and journalism.

| Role | Id | Example skills |
|---|---|---|
| Journalists | `media/journalism` | fact-check checklist, interview prep, story structure |
| Editors & Proofreaders | `media/editing` | style guide check, line edit, consistency check |
| Copywriters | `media/copywriting` | headline options, landing page copy, product descriptions |
| Technical Writers | `media/technical-writing` | user guide, API docs, release notes |
| Creative Writers | `media/creative-writing` | story outline, character sheet, poetry feedback |
| Translation & Localisation | `media/translation` | translate with glossary, localisation QA, tone adaptation |
| Creators & Influencers | `media/creators` | video script, newsletter, sponsorship pitch |

<a id="public"></a>
## Public Sector & Nonprofit

Government, policy and social impact.

| Role | Id | Example skills |
|---|---|---|
| Government & Civil Service | `public/government` | briefing note, public consultation summary, plain-language notice |
| Policy Analysts | `public/policy` | policy brief, impact analysis, stakeholder map |
| Nonprofit & NGO | `public/nonprofit` | programme report, volunteer plan, theory of change |
| Fundraising & Grants | `public/fundraising` | grant proposal, donor email, impact report |
| Community & Civic | `public/community` | meeting notice, petition, local event plan |

<a id="services"></a>
## Hospitality, Retail & Services

Serving customers in person and online.

| Role | Id | Example skills |
|---|---|---|
| Restaurants & Food Service | `services/food-service` | menu writing, food cost calculator, staff rota |
| Hotels & Tourism | `services/hospitality` | guest reply, itinerary for guests, review responses |
| Retail & E-commerce | `services/retail` | product listing, inventory reorder, store promotions |
| Beauty, Fitness & Personal Services | `services/personal-services` | booking reminders, class plan, client intake form |
| Event Professionals | `services/events-pro` | run sheet, vendor brief, budget tracker |

<a id="industry"></a>
## Manufacturing, Logistics & Energy

Making and moving physical things.

| Role | Id | Example skills |
|---|---|---|
| Manufacturing | `industry/manufacturing` | work instruction, OEE report, root cause (5 whys) |
| Quality Assurance (Industrial) | `industry/quality` | inspection checklist, CAPA, ISO audit prep |
| Logistics & Transport | `industry/logistics` | route plan, shipping documents, carrier comparison |
| Energy & Utilities | `industry/energy` | energy usage report, maintenance schedule, tariff comparison |
| Agriculture & Farming | `industry/agriculture` | crop calendar, farm records, yield estimate |

## Facets

### `audience`

Who the skill is written for. A skill may list several.

| Value | Meaning |
|---|---|
| `everyone` | Anyone, no special knowledge |
| `professional` | People who do this work |
| `specialist` | Experts in the field |
| `students` | Learners at school, college or university |
| `parents` | Parents and carers |
| `seniors` | Older adults; plain language, larger steps |
| `small-business` | Owners and staff of small businesses |
| `freelancers` | Self-employed and freelancers |
| `accessibility` | Designed for people with disabilities or assistive tech |
| `non-native` | People working in a second language |

### `level`

How much the user needs to know already.

| Value | Meaning |
|---|---|
| `beginner` | No experience needed |
| `intermediate` | Some familiarity |
| `advanced` | Experienced users |

### `task`

What the skill mainly does.

| Value | Meaning |
|---|---|
| `write` | Drafts or rewrites text |
| `analyse` | Examines data or documents and reports |
| `build` | Creates software, files or artefacts |
| `plan` | Produces plans, schedules or checklists |
| `learn` | Teaches or explains |
| `create` | Produces creative or visual work |
| `check` | Reviews against rules or quality standards |
| `organise` | Sorts, tidies or tracks information |
| `automate` | Runs repeatable workflows |

### `tools`

Agent tools the skill has been checked with.

| Value | Meaning |
|---|---|
| `claude` | Claude (apps and Claude Code) |
| `gemini` | Gemini (CLI and apps) |
| `codex` | OpenAI Codex |
| `other` | Other agents using the open SKILL.md format |

## Adding to the taxonomy

Missing a field or role? Open a pull request editing `taxonomy/taxonomy.json`, then run
`python scripts/build_taxonomy.py`. Ids are lowercase and hyphenated, and never change once a skill uses them.
