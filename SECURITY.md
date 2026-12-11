# Reporting a security problem

If you think a skill listed in Skilling is unsafe (it sends data somewhere, reads credentials, runs unexpected code, contains hidden instructions, or anything else in [SAFETY.md, section 3](SAFETY.md#3-what-we-are-protecting-against)), please tell us privately.

**How to report:** use GitHub's private vulnerability reporting on this repository (**Security** tab → **Report a vulnerability**).

Please do **not** open a public issue, so users aren't put at risk before the skill is delisted.

## What to include

- The skill's id (its folder name in `skills/`) and, if you can, its `content_sha256` from `source.json`.
- What you saw, and how to reproduce it.
- Whether you think it's deliberate or a mistake.

## What happens next

We aim to respond according to [SAFETY.md, section 12](SAFETY.md#12-reporting-a-problem-and-incident-response):

| Severity | Target |
|---|---|
| Critical (active data theft, malicious code) | Delisted within 24 hours |
| High | Delisted within 72 hours |
| Medium | Fixed or delisted within 14 days |
| Low | Next review |

These are targets for a volunteer project. We'll credit you in the advisory unless you'd rather stay anonymous.

## Problems with Skilling itself

Problems with this repository's own code or website follow the same route.
