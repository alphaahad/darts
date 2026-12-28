# Contributing to Darts

Thank you for helping. There are four ways to contribute.

## 1. Suggest a skill

Open an issue with the **Suggest a skill** form. Include the link and, if you know it, the licence. You don't need to review it yourself.

Before suggesting, a quick check saves everyone time:

- Does the skill's folder or repository have a licence? Without one, we can only link to it (see [CREDITS.md, section 2](CREDITS.md#2-can-we-host-it-licence-decisions)).
- Does it obviously break a rule in [SAFETY.md, section 6](SAFETY.md#6-automatic-rejection)? For example, it installs from `curl … | sh` or reads your browser's saved logins.

## 2. Add a reviewed skill (pull request)

1. Create `skills/<skill-id>/` with the skill's files **exactly as found at one commit**. Use a short, lowercase, hyphenated id.
2. Copy the original `LICENSE` (and `NOTICE`, if any) **verbatim**.
3. Fill in `source.json` from [templates/source.json](templates/source.json). It must match [schema/source.schema.json](schema/source.schema.json).
4. Complete [templates/review-checklist.md](templates/review-checklist.md) and save it in `reviews/<skill-id>/`.
5. If you changed anything (including converting it for another tool), add `CHANGES.md` from [templates/CHANGES.md](templates/CHANGES.md) and mark each changed file.
6. Open a pull request. **You cannot be the approving reviewer of a skill you submitted or wrote.**
   An automated read-only triage bot (`.github/workflows/pr-skill-triage.yml` + `scripts/pr_triage.py`) posts an advisory checklist comment checking schema validity, content hashes, `scan_skill.py`, risk class, licence files, `CHANGES.md`, `R23` wording, source concentration, and DCO sign-off. It never executes PR code and never approves skills.

## 3. Review skills

Reviewers read every file against [SAFETY.md](SAFETY.md) and [CREDITS.md](CREDITS.md). AI tools may help with a first pass, but a named person signs off. Comment on open pull requests, or ask in an issue to become a reviewer.

## 4. Improve the standards

Changes to SAFETY.md or CREDITS.md are proposed by pull request, explained in the description, and need approval from two maintainers. Each accepted change bumps the version and is recorded in [CHANGELOG.md](CHANGELOG.md).

## Sign-off (DCO)

Every commit must be signed off under the [Developer Certificate of Origin](https://developercertificate.org/), confirming you have the right to submit it:

```
git commit -s -m "Add pdf-form-filler skill"
```

This adds a line like `Signed-off-by: Your Name <you@example.com>` to the commit.

## Ground rules

- Follow the [Code of Conduct](CODE_OF_CONDUCT.md). Report unacceptable behavior to ahadnadeem16@gmail.com.
- Be kind and assume good faith, especially with skill authors.
- Never contact an author on Darts's behalf more than twice, and never pressure them (see [CREDITS.md, section 7](CREDITS.md#7-asking-an-author-for-permission)).
- Report safety problems privately (see [SECURITY.md](SECURITY.md)), not in public issues.
- **Keep README.md and FLOW.md current in the same commit as the change.** The
  README status block is generated (`python scripts/check_readme.py --write`) and
  the journey diagram is generated (`python scripts/build_flow.py`). CI fails when
  either is stale or a README link is broken, so there is no silent drift: update
  them whenever counts, paths or decisions change.
