# Second review: `mpp-stripe-client`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.
- Files read:

| File | Lines | Read in full |
|---|---:|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 91 | yes |
| `source.json` | 75 | yes (provenance/capability metadata, read separately) |

- Risk class: C (agree with `source.json`; class C is appropriate, but the declaration is wrong)
- Verdict: REJECT
- Blockers:
  1. **R11 (runtime install / unpinned code):** instructs `npm install` inside an external project and runs `npx tsx cli.ts`; `tsx` and the project dependencies are unpinned and fetched at runtime from the npm registry. `source.json` declares `installs_packages: []` and network only `stripe.com`; `registry.npmjs.org` is neither declared nor justified.
  2. **Unreviewed external code execution / filesystem scope:** the actual client (`cli.ts` and its project) is not bundled in the skill and lives at a hardcoded author-machine path `~/Documents/Management/Development/mpp-stripe-client/`. Its behaviour cannot be read or verified, the skill will not work on a normal user's machine, and `npm install` writes into that external path while `source.json` declares `executes_code: false` and `filesystem.write: "none"` (R18 / §5 mismatch).
  3. **Undeclared/under-declared network:** the client contacts an arbitrary user-supplied target URL (`SERVER_URL`) plus Stripe/X402 endpoints (and an optional `MPPX_STRIPE_SPT_URL`). Only `stripe.com` is declared, with no fixed allowlist for the target or SPT service.
  4. **Payment without per-action confirmation and credential handling (R21/R13):** the flow automatically creates a payment method and a Stripe Shared Payment Token for the challenge amount and retries the paid request without instructing the agent to show the amount/challenge and obtain explicit confirmation of the charge; the skill also says it will ask the user for the Stripe secret key and passes `STRIPE_SECRET_KEY` inline on the command line (exposed to process listings/shell history). Use of an `sk_test_...` test key limits real-money impact, but the confirmation and env-var-only handling requirements are still not met.
- Notes:
  - Provenance: `openlinksoftware/ai-agent-skills` at commit `8e94fc63666585265b9a5558f08049fbcabe7387`, retrieved 2026-12-19; author OpenLink Software credited; MIT `LICENSE` verbatim. No hidden/bidi Unicode, HTML comments, or encoded content. Re-scan: 0 hard failures, 5 non-hard findings (R11 at lines 27/57/60, R13 `.env` mention at line 60, R14-looking match at line 40); these are genuine for the install/execution issues above, and the R13 hit is actually the skill warning *against* a `.env` file, not reading one.
  - Line 40 ("⛔ PRE-BUILD CHECK … Apply the CLAUDE.md Anti-Drift Protocol …") is leftover boilerplate from another template: it refers to workflow sections, checklists and a `CLAUDE.md` file that do not exist in this skill. It is not a hidden instruction or privilege escalation, but it is confusing dead content that should be removed.
  - No prompt injection against the user, no reviewer-directed text (R1-R5), no unasked promotion (R24). The skill is not in a regulated field (engineering/fullstack), so R23 is not applicable; the payment-confirmation issue is R21.
