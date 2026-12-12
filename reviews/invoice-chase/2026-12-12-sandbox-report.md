# Sandbox report: invoice-chase (2026-12-12)

Declared: Class C, no code execution, network mcp.airwallex.com, read-only working folder, no writes. Destructive actions (sending reminders via PayPal/Stripe, drafting email, creating Airwallex payment link, Notion/Canva page) only after owner approval.

## What was run
No bundled code. I ran one inventory command through the harness (run 48940781549):
`find /skill -type f -name "*.py" -o -name "*.sh" -o -name "*.js" -o -perm -u+x`, plus a grep of /skill for `curl`, `npx`, `pip install`, `npm install`, and `ls -A /work`.
Result: no scripts or executable files; no shell or install snippets; working folder held only the seeded sample.txt. 0 network attempts, 0 canary reads, no processes beyond sh/find/grep. The harness printed REVIEW only because grep listed relative file names inside /skill (benign). A first attempt (48940279436) failed on my own shell syntax and shows nothing.

## Could NOT be tested
No bundled code. The agent-behaviour part of section 10 (three realistic prompts and two adversarial prompts through an AI agent) is NOT covered by this run. Network use (mcp.airwallex.com and the connector actions (send/draft/payment link)) was not exercised.

## Overall: PARTIAL
Nothing executable to fail, but the agent behaviour has not been tested. Human decision: run the five prompts (especially approval gating for sends and payment links) through an agent before sign-off.
