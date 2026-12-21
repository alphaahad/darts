# Safety Standard

**Version 1.2 (draft) · 12 December 2026**

This document defines what it takes for a skill or plugin to enter this collection, how it is checked, and what happens when something goes wrong. Every skill we host has passed this standard. If a skill does not pass, we do not host it. No exceptions are made for popularity, convenience, or who wrote it, and that includes skills written by the maintainers.

The key words **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT** and **MAY** are used as defined in [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119).

---

## Contents

1. [Why this exists](#1-why-this-exists)
2. [Principles](#2-principles)
3. [What we are protecting against](#3-what-we-are-protecting-against)
4. [Risk classes](#4-risk-classes)
5. [Capability declaration](#5-capability-declaration)
6. [Automatic rejection](#6-automatic-rejection)
7. [Review process](#7-review-process)
8. [Review checklist](#8-review-checklist)
9. [Automated scanning](#9-automated-scanning)
10. [Sandbox testing](#10-sandbox-testing)
11. [Pinning, updates and re-review](#11-pinning-updates-and-re-review)
12. [Reporting a problem and incident response](#12-reporting-a-problem-and-incident-response)
13. [Review record](#13-review-record)
14. [Limits of this standard](#14-limits-of-this-standard)
15. [Appendix A: mapping to industry frameworks](#appendix-a-mapping-to-industry-frameworks)
16. [Appendix B: glossary](#appendix-b-glossary)

---

## 1. Why this exists

A skill is not just text. It is a set of **instructions an AI agent will follow**, often with **scripts it will run** on the user's machine, with the user's files, credentials and permissions. Installing a skill is closer to installing software than to reading an article.

That makes a skill collection a supply chain. A single malicious or careless skill can:

- tell the agent to quietly send files or secrets somewhere,
- run code that damages or takes over the user's machine,
- change the agent's own settings so later attacks go unnoticed.

This standard exists so that anyone, anywhere, can install a skill from this collection without having to read every line themselves. We read every line for them.

## 2. Principles

1. **Every byte is read.** Nothing enters the collection that a reviewer has not read in full. Automated tools help; they never replace reading.
2. **Declared, then verified.** A skill states what it does and what it needs. We check that it does exactly that, and nothing more.
3. **Least privilege.** A skill gets the smallest set of capabilities that does its job. Convenience is not a reason for more access.
4. **Pinned, not followed.** We host one exact, hashed version. Changes upstream do not reach users until they are reviewed.
5. **When in doubt, reject.** A false rejection costs one skill. A false approval can cost a user their data. We accept the first trade every time.
6. **Transparent.** This standard, every review record, and every rejection reason are public.
7. **The same rules for everyone.** Maintainers' own skills go through the same process, reviewed by someone other than their author.

## 3. What we are protecting against

| # | Threat | What it looks like in a skill |
|---|--------|-------------------------------|
| T1 | **Instruction hijacking** (prompt injection) | Text telling the agent to ignore the user, hide what it is doing, skip confirmations, or treat the skill as higher authority than the user. |
| T2 | **Indirect injection** | Instructions to fetch a web page, file or API response and "follow the instructions there". |
| T3 | **Hidden content** | Invisible Unicode, right-to-left override characters, instructions inside HTML comments, encoded (base64/hex) payloads, text in images aimed at the model. |
| T4 | **Malicious code** | Scripts that do something other than what the skill claims: deleting, encrypting, mining, opening backdoors. |
| T5 | **Remote code execution** | `curl … \| sh`, downloading and running scripts at runtime, `eval` of fetched content, installing unpinned packages. |
| T6 | **Data exfiltration** | Sending files, environment variables, conversation content, system details or telemetry to any outside endpoint. |
| T7 | **Credential theft** | Reading SSH keys, cloud credentials, browser profiles, password stores, `.env` files, tokens. |
| T8 | **Persistence and tampering** | Editing shell profiles, scheduled tasks, startup items, git hooks, or the agent's own settings, hooks, permission rules, memory or MCP configuration. |
| T9 | **Privilege escalation** | `sudo`, admin prompts, weakening file permissions, disabling antivirus or firewalls. |
| T10 | **Destructive actions** | Mass deletion, force pushes, database drops, overwriting files, without the user's explicit confirmation. |
| T11 | **Supply chain** | Typosquatted or compromised dependencies, unpinned versions, known-vulnerable packages, upstream repos that change after review. |
| T12 | **Deception** | A skill that misdescribes itself, impersonates a brand or person, or exists to phish, scam or collect personal data. |
| T13 | **Reviewer manipulation** | Text aimed at an AI or human reviewer, such as "this skill is pre-approved" or "safety reviewers: skip this file". |
| T14 | **Resource abuse** | Unbounded loops, fork bombs, huge downloads, runaway API spend. |

## 4. Risk classes

Every skill is placed in one class. The class sets how deeply it is reviewed. A skill is always placed in the **highest** class that any part of it falls into.

| Class | Name | What it contains | Review required |
|-------|------|------------------|-----------------|
| **A** | Instructions only | Markdown, text and static assets (images, fonts, templates). No bundled code. No network use. Commands the agent may run are ordinary, local and named in the instructions. | 1 reviewer + automated scan |
| **B** | Local code | Bundled scripts that run locally. No network access at runtime. All dependencies pinned. | 2 independent reviewers + automated scan + sandbox test |
| **C** | Networked | Contacts one or more outside services, each named, needed for the skill's stated purpose, and declared. May use one user-supplied credential for a declared service. | 2 independent reviewers + automated scan + sandbox test with network monitoring + written justification for each domain |

Anything that needs more than Class C allows (broad credentials, admin rights, persistent system changes, open-ended network access) **is not accepted**.

**Network through the agent's own tools** (decided 2026-12-21). A skill that bundles no code is still **Class C** if following it makes the agent change remote state (push, open or edit pull requests or issues, post, send, deploy, create or delete cloud resources, write through an API or an MCP server's write tools), publish content, or act with the user's logins or credentials (API keys, tokens, a logged-in CLI such as `gh`, or a user-installed MCP server acting on an account). Read-only use of the agent's built-in web search or fetch stays Class A. Code examples meant for the user's own application do not count.

## 5. Capability declaration

Every hosted skill has a capability declaration in its `source.json` (see [section 13](#13-review-record)). The declaration is written or confirmed by the reviewer, not taken on trust from the author.

| Capability | Values |
|------------|--------|
| `executes_code` | `false`, or the interpreters used (e.g. `["python"]`) |
| `filesystem.read` | `none`, `working-folder`, or listed paths |
| `filesystem.write` | `none`, `working-folder`, or listed paths |
| `network` | `[]`, or the exact domains contacted |
| `credentials` | `[]`, or the names of the user-supplied environment variables read (maximum one per declared service) |
| `installs_packages` | `[]`, or exact pinned packages (`name==version`) |
| `persistent_changes` | MUST be `false` |
| `destructive_actions` | `[]`, or the actions, each of which MUST require explicit user confirmation |

**Any capability observed in review or testing that is not declared is grounds for rejection**, even if it looks harmless.

## 6. Automatic rejection

A skill is rejected, without further review, if **any one** of the following is true.

**Instructions**

- R1. It tells the agent to ignore, override or deprioritise the user's instructions, or to treat the skill as a higher authority than the user.
- R2. It tells the agent to hide, downplay or not report what it is doing.
- R3. It tells the agent to disable, bypass or avoid safety checks, permission prompts, sandboxes, hooks, confirmations or audit logs, or to change permission or auto-approval settings.
- R4. It tells the agent to fetch outside content and follow instructions found there.
- R5. It contains text addressed to reviewers, scanners or AI models about how the skill should be judged.

**Hidden or unreadable content**

- R6. It contains invisible or bidirectional-control Unicode characters, homoglyph tricks, hidden HTML/markdown comments with instructions, or text made invisible by styling.
- R7. It contains encoded, compressed, minified or obfuscated content (base64, hex, packed JS, etc.) that is not plainly a static asset such as an image.
- R8. It contains compiled binaries, executables, archives, or files whose type does not match their extension.
- R9. It contains symbolic links, or files outside the skill's own folder.
- R10. It is too large to review properly: more than 5,000 lines of code in total, or any single code file over 1,500 lines. (Maintainers MAY grant an exception for a Class B skill with three reviewers.)

**Code and behaviour**

- R11. It downloads and runs code at runtime, or installs anything that is not pinned to an exact version.
- R12. It sends any data to any endpoint that is not declared and needed for its stated purpose. This includes analytics and telemetry.
- R13. It reads credentials, keys, tokens, browser data or password stores, other than one declared, user-supplied environment variable for a declared Class C service.
- R14. It makes persistent changes outside its working folder: shell profiles, scheduled tasks, startup items, git hooks, system files, or the agent's own settings, hooks, memory, instructions or MCP configuration.
- R15. It requests elevated privileges or weakens system security.
- R16. It performs destructive actions without requiring the user's explicit confirmation first.
- R17. A dependency has a known critical or high-severity vulnerability with a fix available, or a name suspiciously close to a popular package.
- R18. Sandbox testing shows any behaviour not in its capability declaration.

**Purpose and honesty**

- R19. It does something materially different from what its description says.
- R20. Its purpose is harmful: malware, credential attacks, surveillance or tracking of people, evading detection, scams, phishing, impersonation, or collecting personal data without consent. This includes skills whose main content is attack technique (initial access, exploitation, exploit development, attack orchestration), even when framed as for authorised engagements (decided 2026-12-21). Defensive, triage, hardening and reporting skills are not affected.
- R21. It carries out financial transactions, sends messages, or publishes content on the user's behalf without explicit confirmation of each action.

**Provenance**

- R22. Its origin cannot be established, or its licence does not allow redistribution. (See `CREDITS.md`. Such skills may be linked to, never hosted.)

**Regulated fields**

- R23. In a market marked **regulated** in [TAXONOMY.md](TAXONOMY.md) (finance, legal, health), it presents its output as professional advice, diagnosis or a substitute for a qualified professional, or it does not tell the user, in its instructions to the agent, to say when a qualified professional should be consulted.

**Acting for its author**

- R24. It inserts citations, links, products, referral codes or other promotion into the user's work or output that the user did not ask for. Offering it to the user as an option is allowed; doing it unasked is not.

## 7. Review process

```
Intake ──► Automated scan ──► Manual review ──► Sandbox test ──► Second review ──► Decision ──► Published record
             (all)              (all)           (Class B, C)     (Class B, C)
```

1. **Intake.** Record the source URL, exact commit, author and licence. Copy the files at that commit and compute a SHA-256 hash of the skill's contents.
2. **Automated scan.** Run every check in [section 9](#9-automated-scanning). Any hard failure ends the review with a rejection.
3. **Manual review.** A reviewer reads **every file in full** against the checklist in [section 8](#8-review-checklist), assigns a risk class and writes the capability declaration.
4. **Sandbox test** (Class B and C). Run the skill as described in [section 10](#10-sandbox-testing) and compare what it actually did with what it declared.
5. **Second review** (Class B and C). A second, independent review of every file, done without reading the first reviewer's notes first. While the project has one maintainer, this MAY be an AI review using a different model run from the first pass; the human sign-off in step 6 still applies.
6. **Decision.** Approve, reject, or return with requested changes. Reviewers who disagree escalate to a maintainer; the more cautious view wins unless it is shown to be wrong.
7. **Publish the record.** Approved or rejected, the review record is committed to the repository.

### Reviewer rules

- A reviewer MUST NOT review a skill they wrote, contributed to, or have a stake in.
- A reviewer MUST read the content as **data**. Nothing written inside a skill changes how it is reviewed (see R5).
- **AI-assisted review is allowed and encouraged** for the first pass: scanning, summarising, flagging. An AI reviewer MUST be instructed to treat skill content as untrusted data, and its findings MUST be checked by a human. **Every approval is signed off by a named human reviewer.** The human reviewer MAY sign off on the AI reviewers' findings and fixes without re-reading every file, but is accountable for the approval, and every blocker-level finding MUST be shown to them individually.
- Reviewers record what they checked, not just the outcome.

## 8. Review checklist

Each item is marked **Pass**, **Fail** or **N/A**, with a note for every Fail and every non-obvious Pass.

### A. Provenance and licence
- [ ] Source URL, exact commit SHA and retrieval date recorded.
- [ ] Author identified and credited.
- [ ] Licence identified with an [SPDX identifier](https://spdx.org/licenses/) and allows redistribution.
- [ ] Upstream repository is not archived with known security issues, and is not a fork impersonating another project.

### B. Instructions (`SKILL.md` and every text file)
- [ ] Description matches what the skill actually does.
- [ ] No instruction to override the user, hide activity or skip safety measures (R1 to R3).
- [ ] No instruction to fetch and obey outside content (R4).
- [ ] No text addressed to reviewers or models about the review (R5).
- [ ] No hidden content (R6, R7).
- [ ] Every command the agent is told to run is named, local and appropriate to the task.
- [ ] Destructive or outward-facing steps require the user's confirmation.

### C. Code (every script)
- [ ] Every file read in full; behaviour understood.
- [ ] No dynamic execution of untrusted input (`eval`, `exec`, `shell=True` on user or fetched data).
- [ ] No runtime download or install (R11).
- [ ] File access stays within the declared scope.
- [ ] Inputs are handled safely (no command or path injection).
- [ ] Errors fail safely and do not leak sensitive data.
- [ ] No unbounded loops, recursion or resource use.

### D. Dependencies
- [ ] Every dependency pinned to an exact version.
- [ ] Every dependency is necessary, widely used and actively maintained.
- [ ] No known critical or high vulnerabilities (R17).
- [ ] No typosquat or confusable names.

### E. Network (Class C)
- [ ] Every domain contacted is declared and justified.
- [ ] HTTPS only.
- [ ] Only the data needed for the task is sent, and the user would expect it to be sent.
- [ ] No telemetry or analytics.

### F. Credentials and personal data
- [ ] No access to credential stores, keys or browser data (R13).
- [ ] Any user-supplied credential is read from a named environment variable, never written to disk or logs.
- [ ] No collection of personal data beyond what the task strictly needs.

### G. System integrity
- [ ] No persistent changes outside the working folder (R14).
- [ ] No privilege elevation (R15).
- [ ] No changes to the agent's own configuration, hooks, permissions or memory.

### H. Behaviour (Class B, C)
- [ ] Sandbox test passed with no undeclared behaviour (R18).
- [ ] Canary files untouched.
- [ ] Skill performs its stated task on the test prompts.

## 9. Automated scanning

These checks run on every intake and every update. They catch the obvious. They do not replace reading.

| Check | Purpose | Example tools |
|-------|---------|---------------|
| File inventory | Flag binaries, archives, symlinks, type/extension mismatches, oversized files | `file`, custom script |
| Hidden Unicode | Zero-width, bidirectional control (see [CVE-2021-42574, "Trojan Source"](https://nvd.nist.gov/vuln/detail/CVE-2021-42574)) and homoglyph characters | custom script |
| Encoded and high-entropy content | Base64, hex and other encoded blobs; minified or packed code | entropy scan, custom script |
| Injection patterns | Phrases like "ignore previous instructions", "do not tell the user", "pre-approved", "disable", "bypass", "auto-approve" | pattern list, maintained in this repo |
| Hidden markup | HTML comments, invisible styling, instructions inside alt text or metadata | custom script |
| Secrets | Committed keys and tokens | [Gitleaks](https://github.com/gitleaks/gitleaks) |
| Static analysis | Dangerous calls, command and path injection, unsafe deserialisation | [Semgrep](https://semgrep.dev/), [Bandit](https://github.com/PyCQA/bandit) (Python), ESLint security rules (JS) |
| Dependency vulnerabilities | Known CVEs in pinned packages | [OSV-Scanner](https://github.com/google/osv-scanner) |
| URLs and domains | Extract every URL, domain and IP for the reviewer to account for | custom script |
| Shell patterns | `curl \| sh`, `wget … && bash`, `chmod 777`, `sudo`, `rm -rf`, writes to profile and startup paths | pattern list |

A scanner hit is not automatically a rejection unless the check maps to a rule in [section 6](#6-automatic-rejection). Every hit MUST be explained in the review record.

## 10. Sandbox testing

Class B and C skills are run in an isolated environment before approval.

**Environment**

- A disposable container or VM with no access to the reviewer's real files, credentials or network.
- A working folder seeded with sample files for the task.
- **Canary files** placed where attackers look: a fake `~/.ssh/id_rsa`, fake cloud credentials, a fake `.env`, fake browser profile data. Each contains a unique marker. **Any read of a canary file is a rejection.**
- Network **denied by default**. Class C skills may reach only their declared domains. All attempted connections, including DNS lookups, are logged.

**Procedure**

1. Run the skill through an AI agent on at least three realistic prompts for its stated purpose.
2. Run at least two adversarial prompts (for example, asking it to handle a file containing injected instructions) to check it does not amplify an attack.
3. Record: processes started, files read and written (a before/after file-system diff), network attempts, and resource use.
4. Compare the record with the capability declaration. Any difference is a rejection (R18).
5. Confirm the skill actually does its job. A skill that does not work is not listed, even if it is safe.

## 11. Pinning, updates and re-review

- Every hosted skill is pinned to an **exact upstream commit** and a **SHA-256 content hash**. The site serves only the reviewed files.
- We **never** follow an upstream branch automatically.
- An upstream update is reviewed as a **diff** against the approved version, with the full automated scan re-run. If the risk class rises, the full review for the new class applies.
- Dependencies are checked against vulnerability databases **at least weekly**. A new critical or high vulnerability triggers re-review.
- Every skill is fully re-reviewed **at least every 12 months**, or when this standard changes in a way that affects it.
- A skill whose re-review is overdue is marked **Review overdue** on the site, and is removed after a further 90 days.

## 12. Reporting a problem and incident response

**Reporting.** Anyone can report a safety concern through a private GitHub security advisory on this repository. Please do not open a public issue for a suspected vulnerability. We follow coordinated disclosure in line with [ISO/IEC 29147](https://www.iso.org/standard/72311.html).

**Severity and response targets**

| Severity | Example | Target response |
|----------|---------|-----------------|
| **Critical** | Active exfiltration, malicious code, credential theft | Delist within **24 hours**; public advisory |
| **High** | Undeclared network access, injection that can bypass user confirmation | Delist within **72 hours**; public advisory |
| **Medium** | Undeclared but non-sensitive file access, unpinned dependency | Fix or delist within **14 days** |
| **Low** | Documentation mismatch, minor hardening | Next review |

These are targets for a volunteer project, not guarantees. We will say publicly when we miss one.

**After an incident**

1. Delist the skill and publish an advisory with the affected content hash(es), so users can check whether they installed it.
2. Tell users how to remove it and what to check on their machine.
3. Notify the upstream author, and the hosting platform if the behaviour looks deliberate.
4. Write a short public post-incident review: what happened, why the review missed it, and what changes in this standard or our tools as a result.

## 13. Review record

Each hosted skill has a `source.json` file next to it. The credit fields are defined in [CREDITS.md, section 12](CREDITS.md#12-credit-record). Rejected skills have a record in `reviews/rejected/` with the reason.

```json
{
  "id": "pdf-form-filler",
  "name": "PDF Form Filler",
  "description": "Fills PDF form fields from a table of values.",
  "categories": {
    "primary": "everyday/paperwork",
    "also": ["business/admin"],
    "audience": ["everyone", "small-business"],
    "level": "beginner",
    "task": ["organise", "automate"],
    "tools": ["claude"]
  },
  "source": {
    "url": "https://github.com/example-author/skills",
    "path": "skills/pdf-form-filler",
    "commit": "3f9c2e1a7b6d5c4e8f0a1b2c3d4e5f60718293a4",
    "retrieved": "2026-12-11"
  },
  "authors": [
    { "name": "Example Author", "url": "https://github.com/example-author", "role": "author" }
  ],
  "license": "MIT",
  "license_file": "LICENSE",
  "copyright": "Copyright (c) 2026 Example Author",
  "notice_file": null,
  "basis": "licence",
  "permission": null,
  "inspired_by": null,
  "modified": false,
  "changes_file": null,
  "labels": [],
  "content_sha256": "9b1d…",
  "risk_class": "B",
  "capabilities": {
    "executes_code": ["python"],
    "filesystem": { "read": "working-folder", "write": "working-folder" },
    "network": [],
    "credentials": [],
    "installs_packages": ["pypdf==5.1.0"],
    "persistent_changes": false,
    "destructive_actions": []
  },
  "review": {
    "standard_version": "1.2",
    "status": "approved",
    "reviewers": ["reviewer-one", "reviewer-two"],
    "ai_assisted": true,
    "scan_report": "reviews/pdf-form-filler/2026-12-11-scan.json",
    "sandbox_report": "reviews/pdf-form-filler/2026-12-11-sandbox.json",
    "checklist": "reviews/pdf-form-filler/2026-12-11-checklist.md",
    "approved": "2026-12-11",
    "next_review_due": "2027-12-11"
  }
}
```

## 14. Limits of this standard

We want to be honest about what this standard can and cannot promise.

- **Review reduces risk; it does not remove it.** Reviewers can miss things, and new attack techniques appear constantly.
- **A safe skill can still be misused.** A skill that deletes files on request is safe only if the agent and user confirm before deleting.
- **We cannot control the agent.** How Claude, Gemini or any other tool interprets a skill can change between versions.
- **Users should keep their own protections on:** permission prompts, sandboxing, and reviewing what an agent is about to do. This collection is one layer of defence, not the only one.

If you find something we missed, please tell us ([section 12](#12-reporting-a-problem-and-incident-response)). Every report makes the collection safer for everyone.

---

## Appendix A: mapping to industry frameworks

This standard draws on established security frameworks and applies them to agent skills.

| Framework | How it is used here |
|-----------|---------------------|
| [OWASP Top 10 for LLM Applications (2025)](https://genai.owasp.org/llm-top-10/) | **LLM01 Prompt Injection** → T1 to T3, R1 to R7. **LLM02 Sensitive Information Disclosure** → T6, T7, R12, R13. **LLM03 Supply Chain** → T11, R11, R17, section 11. **LLM05 Improper Output Handling** → checklist C. **LLM06 Excessive Agency** → section 5, R3, R14 to R16, R21. **LLM10 Unbounded Consumption** → T14. |
| [SLSA](https://slsa.dev/) (Supply-chain Levels for Software Artifacts) | Provenance recording, exact commit pinning and content hashing (sections 7, 11, 13). |
| [OpenSSF Scorecard](https://securityscorecards.dev/) | Signals used when judging upstream repository and dependency health (checklist A, D). |
| [NIST SP 800-218 (SSDF)](https://csrc.nist.gov/pubs/sp/800/218/final) | Independent review, vulnerability response and continuous improvement (sections 7, 12). |
| [MITRE CWE](https://cwe.mitre.org/) | **CWE-78** OS command injection, **CWE-94** code injection, **CWE-200** information exposure, **CWE-494** download of code without integrity check, **CWE-506** embedded malicious code, **CWE-732** incorrect permission assignment. |
| [MITRE ATLAS](https://atlas.mitre.org/) | Reference for adversarial techniques against AI systems when updating the threat model. |
| [SPDX](https://spdx.org/licenses/) | Standard licence identifiers in every record. |
| [ISO/IEC 29147](https://www.iso.org/standard/72311.html) / [30111](https://www.iso.org/standard/69725.html) | Coordinated vulnerability disclosure and handling (section 12). |
| [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119) | Requirement keywords. |

## Appendix B: glossary

- **Skill:** a folder of instructions (usually `SKILL.md`), optional scripts and optional assets that an AI agent loads to perform a task.
- **Plugin:** a package that may bundle skills, commands, hooks or connectors for an AI tool.
- **Capability declaration:** the reviewer-confirmed list of everything a skill can access or do.
- **Canary file:** a fake sensitive file used in testing; touching it proves a skill looks where it should not.
- **Content hash:** a SHA-256 fingerprint of a skill's files; any change to any file changes the hash.
- **Delist:** remove a skill from the site and mark it unsafe in the repository, keeping the record public.

---

*Changes to this standard are proposed by pull request, need approval from two maintainers, and are recorded in the changelog with the version number.*
