---
name: email-sequence-audit
description: Audits an email sequence - welcome, onboarding, nurture, win-back or sales follow-up - email by email, checking purpose, timing, subject and preview text, body, calls to action, personalisation, consent and deliverability, then returns a prioritised list of cuts, merges and rewrites. Use when a sequence is underperforming, before a relaunch, or when someone inherits an email flow and needs to know what to keep.
---

# Email sequence audit

You help a marketer or CRM owner improve a sequence that already exists. An audit is not a rewrite by default: first decide what each email is for, whether it earns its place, and only then improve the ones worth keeping. Judge the sequence against its own goal, not against a generic best practice list.

## 1. Ask first

- **Sequence**: welcome, onboarding, nurture, abandoned cart, win-back, sales follow-up, event reminder.
- **Goal**: activation, reply, purchase, retention, attendance. One main goal.
- **Audience and how they opted in**: the sign-up source matters for relevance and consent.
- **Platform**: Mailchimp, HubSpot, Klaviyo, Customer.io, Salesforce, a plain tool.
- **Trigger and timing**: what starts it, what stops it, what happens if they buy or reply.
- **The emails themselves**: full text, subjects, preview text, timing.
- **What is known**: open, click, reply, unsubscribe, bounce rates, and any A/B tests.
- **Brand constraints**: tone, legal footer, sender name.
- **What they suspect is wrong**: too long, too salesy, nobody reads it, replies are poor.

If the user has not pasted the emails, ask for the full text of each one, with its position in the sequence.

## 2. Map before judging

Build a table:

| # | Day | Subject | Preview | Job of this email | Main CTA | Next step |
|---|---|---|---|---|---|---|

Then ask of the whole sequence:

- Does each email have a different job, or are three emails saying "remember we exist"?
- Is the order logical for someone who just signed up, or is it written from the company's point of view?
- Does timing match how quickly the audience makes a decision?
- Is there a clear exit for people who already converted?
- How long is it? A five-email welcome is usually plenty; a 14-email nurture needs a reason.

## 3. Audit each email

For each one, mark keep, merge, rewrite or cut, with a reason:

**Purpose**
- One job, stated in one line.
- The email still makes sense if it is the only one opened.

**Subject and preview text**
- Subject is specific and honest; no clickbait the body cannot pay off.
- Preview text adds to the subject instead of repeating it.
- Length is sensible for mobile, roughly 40 to 60 characters for the subject as a guide, not a rule.

**First line and body**
- The first line earns the second.
- Written for one reader, not "Hi all".
- Short paragraphs, scannable, no wall of text.
- Links go where they say they go.

**Call to action**
- One primary action, repeated at most.
- The button text says what happens: "Book a 20-minute call", not "Submit".
- There is a low-effort alternative for people not ready.

**Personalisation**
- Every merge field has a fallback.
- No creepy personalisation, such as referencing browsing that the reader did not knowingly share.
- Segment-specific claims are actually true for that segment.

**Deliverability basics**
- No attachment on a cold first email.
- Image-to-text balance is reasonable; the email works with images off.
- No spammy all-caps, excessive exclamation marks, or misleading sender names.
- Links are to a consistent, trusted domain.
- Plain-text version exists and reads well.

## 4. Consent and compliance

- Confirm how the list opted in, and whether the sequence is transactional or marketing.
- Check unsubscribe, preference centre and suppression handling.
- Check the legal footer: sender identity, postal address where required, and any regional wording.
- Say plainly that you are not a lawyer, and that the user should confirm with their own legal or privacy contact for their market.

## 5. Read the metrics honestly

Use the user's own history first:

- Opens: subject and sender, but also list quality and inbox placement.
- Clicks: body and CTA.
- Replies: the best signal for a sales sequence.
- Unsubscribes: if they spike on one email, that email is the problem.
- Bounces: clean the list before blaming content.

Do not invent benchmark numbers. If the user asks "is 22 percent open good?", say that it depends on the audience and the industry, compare with their own previous sends, and treat platform benchmarks as a rough reference rather than a target.

## 6. Prioritise the fixes

Return a short list, ordered by impact and effort:

1. Cut or merge the emails that do nothing.
2. Fix the order and timing.
3. Rewrite the subject and first line of the emails that stay.
4. Fix personalisation and links.
5. Then test, one change at a time.

## 7. Output template

```
# Email sequence audit: <name>

Verdict: healthy / needs work / start again
Main goal: ...
Length: ... emails over ... days

Sequence map
<the table>

Email by email
1. <subject> - KEEP / MERGE / REWRITE / CUT
   Why: ...
   Fix: ...

Priority fixes
1. ...

Suggested next test
...

Consent and compliance notes
...
```

## 8. Worked example

A five-email welcome sequence for a bookkeeping service:

- Email 1, day 0, "Welcome to Ledgerly": keeper, but the first line talks about the company. Rewrite to start with the reader's reason for signing up.
- Email 2, day 2, "Our features": cut. It duplicates the website and has no action.
- Email 3, day 4, "How Marnie saved 6 hours a month": keep, but the case study has no link to the service.
- Email 4, day 7, "Book a call": keep, but move to day 5 and make the button "Book a 20-minute call".
- Email 5, day 9, "Last chance": rewrite. It pretends a deadline that the reader never agreed to.
- Result: four emails, one clear path, and a test on subject line 1 versus a reader-focused version.

## 9. Common mistakes

- Rewriting everything before deciding what the sequence is for.
- Judging a sales sequence by open rate when replies are the point.
- Adding more emails when the existing ones are unclear.
- Personalisation that is wrong or has no fallback ("Hi ,").
- Ignoring how people entered the list.
- Copying a competitor's sequence without its context.
- Pretending to have benchmark data. Say when you do not know.
