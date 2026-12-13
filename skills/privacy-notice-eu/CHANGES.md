# Changes from the original

**Skill:** `privacy-notice-eu`
**Original:** https://github.com/LegalQuants/lq-skills/tree/884cf402949981ca2a4afb8ff88f19337005eecf/skills/privacy-notice-eu
**Original licence:** Apache-2.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `references/EU_COMMON.md` | Reversed the multi-market age rule (use each user's national threshold, or the highest, never the lowest); fixed the German age citation (GDPR Art. 8(1) default, not TDDDG); corrected the nationality example | Wrong legal rule and an invented citation (R19) | Not yet |
| 2026-12-12 | `references/DE.md` | Corrected the Saarland authority (UDZ Saarland); fixed the German age citation; tagged § 26 BDSG as contested; softened the "2 clicks" and Planet49 attributions; flagged the traffic-data retention rule as unenforceable; corrected the authority count | Factual errors and contested law presented as settled | Not yet |
| 2026-12-12 | `references/NOTICE_TYPES.md`, `SKILL.md`, `evals/evals.json` | Tagged § 26 BDSG as contested (with Art. 6(1)(b)/(c) GDPR fallback); softened the "2 clicks" checklist item; updated eval 2 and added a notice key | Contested law shown as settled (CJEU C-34/21) | Not yet |
| 2026-12-12 | `references/FR.md` | Cookie consent proof limitation period 5 years, not 6 | Art. 2224 Code civil sets 5 years | Not yet |
| 2026-12-12 | `references/OTHER_EU.md` | Replaced the stale DPDI Bill reference with the Data (Use and Access) Act 2025; aligned the other-Member-State rule with SKILL.md (stop and tell the user) | Stale law; internal contradiction | Not yet |
| 2026-12-12 | `references/templates.md` | Said no package is installed by this skill; told the agent to restore umlauts and accents in German and French text | Pinning/R11 clarity; unprofessional output | Not yet |
| 2026-12-12 | `README.md` | Removed the author's promotional link to their other skills | R24 | Not yet |
| 2026-12-12 | `SKILL.md` | Replaced the docx-js instruction; removed the line telling clients the controller is formalizing a DPA; DPIA mention only if actually completed; AI Act Art. 50 wording and date corrected | Contradiction with templates.md and undeclared npm package; avoids publishing unverified admissions or false statements (R19) | Not yet |
| 2026-12-12 | `references/EU_COMMON.md` | AI Act Art. 50 date corrected; Slovenia age row set to 15 (flagged verify); Bulgaria and Cyprus (14) added | Wrong date; age rule uses the highest threshold so rows matter (R19) | Not yet |
| 2026-12-12 | `evals/evals.json` | Eval 1 expects consent (Art. 6(1)(a) with ePrivacy) for analytics cookies | Eval contradicted the skill's own consent rule | Not yet |
| 2026-12-12 | `references/DE.md` | "Google Analytics 4 with IP anonymization" -> "GA4 (no IP logging by default)" | IP anonymization is a Universal Analytics setting | Not yet |
| 2026-12-13 | `references/EU_COMMON.md` | Verified Bulgaria (14, Art. 25c PDPA), Cyprus (14, Art. 8(1) Law 125(I)/2018), and Slovenia (15, Art. 9 ZVOP-2) and removed verify flags | Confirmed against national GDPR implementation acts | Not yet |
