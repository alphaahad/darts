---
name: mechanical-design-review-checklist
description: Prepares and runs a design review for a mechanical part or assembly - requirements traceability, loads, materials, stress and fatigue, tolerances, manufacturability, safety factors, test evidence and an action log with owners. Use when a design is due for a concept, preliminary, critical or production review, or when an engineer needs a structured checklist and review record. A qualified engineer must sign off.
---

# Mechanical design review checklist

A design review is a decision checkpoint, not a presentation. The job is to show that the design meets its requirements, that the risks are understood, and that the open questions have owners and dates. This skill helps you assemble the review pack, ask the questions that actually find problems, and record the outcome.

**This is review preparation, not engineering sign-off.** Calculations, material selection, tolerances and safety factors must be checked by the qualified engineer responsible for the design, against the applicable standards and codes for the product and country. Safety-critical work (lifting equipment, pressure systems, medical devices, vehicles, machinery guarding) needs a competent person and the relevant regulatory framework.

## 1. Ask these first

- **Product**: what it is, what it does, who uses it, and how many will be made.
- **Review stage**: concept, preliminary, critical, production readiness, or a change review.
- **Requirements**: functional, performance, life, environment, regulatory, cost, mass, noise, serviceability.
- **Environment**: temperature, humidity, dust, vibration, shock, corrosion, chemicals, cleaning, indoor or outdoor.
- **Loads and duty cycle**: static, dynamic, cyclic, shock, thermal, pressure, expected life and number of cycles.
- **Materials and processes**: what is proposed, and what is available in the supply chain.
- **Interfaces**: mating parts, mounting, connectors, sensors, human factors.
- **Safety**: what happens if it fails, who could be harmed, and which standards apply.
- **Evidence available**: drawings, CAD, calculations, FEA, test data, prototypes, supplier quotes, failure reports.
- **Audience and decision**: who attends, what must be decided today.

## 2. Assemble the review pack

1. **Requirement list** with each requirement numbered.
2. **Design description**: a short narrative, key views, interfaces.
3. **Compliance matrix**: each requirement, how it is met, and the evidence.
4. **Calculations and analysis**: hand calculations, FEA summary, assumptions, boundary conditions, and who checked them.
5. **Materials and finishes**: choice, properties, corrosion, availability, substitutions.
6. **Manufacturing and assembly plan**: processes, tolerance stack, jigs, inspection.
7. **Risk analysis**: failure modes, severity, probability, detection, mitigation.
8. **Test plan and results**: what has been tested, what is not yet proven.
9. **Open issues**: each with an owner and a date.
10. **Standards and regulatory checklist** for the target market.

## 3. The question set

### Function and requirements
- Is each requirement measurable, and is there evidence for each one?
- What are the assumptions, and what happens if they are wrong?
- What is the operating envelope, and what is outside it?

### Loads and life
- Are all load cases covered: normal, peak, misuse, transport, installation?
- What is the duty cycle, and does the life target match it?
- Any fatigue, creep, wear or thermal cycling? How was it analysed?
- What is the factor of safety, and what is it based on - yield, ultimate, fatigue, buckling?

### Materials and failure mode
- Are the material properties the right ones for the environment (corrosion, UV, temperature, chemicals)?
- What fails first, how, and what happens afterwards - is failure safe or sudden?
- Is there a single point of failure that should not exist?
- What is the FMEA telling us, and are the high-severity items closed?

### Geometry, tolerances and fits
- Are critical dimensions toleranced and datum-referenced (GD&T) correctly?
- Does the tolerance stack meet function, and can the process hold it?
- Are fits, clearances, and thermal expansion accounted for?
- Are fasteners sized, torqued, locked and accessible?

### Manufacturing and assembly
- Can it be made with the proposed process, and with acceptable yield?
- Are there features that are hard to machine, mould, weld, inspect or finish?
- Can it be assembled in the right order, with the right tools, by a real person?
- Is there poka-yoke for error-prone assembly?
- Is the supply chain real: single-source parts, long lead times, obsolete components?

### Interfaces, environment and human factors
- Do mating parts fit within the tolerance budget?
- Is sealing, shielding, grounding, and thermal management adequate?
- Are sharp edges, pinch points, hot surfaces and ergonomics addressed?
- Can it be serviced, cleaned, repaired and recycled?

### Verification and documentation
- What is the test plan, and does it prove each requirement?
- Are the drawings consistent with the CAD and the BOM?
- Which standards apply, and where is compliance evidence?

## 4. Output template

```markdown
# Design review - [product / assembly] - [stage] - [date]

**Chair:** [name, role]  **Attendees:** [names, disciplines]
**Design owner:** [name]  **Decision required:** [continue / hold / rework]

## Requirement compliance
| # | Requirement | How met | Evidence | Status |
|---|---|---|---|---|
| R1 | | | | Met / Open / Not met |

## Findings log
| # | Area | Finding | Severity | Owner | Due date | Disposition |
|---|---|---|---|---|---|---|
| 1 | | | Critical/Major/Minor | | | Fix / Accept / Investigate |

## Risks
| Failure mode | Effect | Severity | Likelihood | Detection | Mitigation | Owner |
|---|---|---|---|---|---|---|

## Open items and actions
- [ ] [Action] - [owner] - [date]

## Decision
- Outcome: [continue / continue with actions / hold / rework]
- Conditions:
- Sign-off: [qualified engineer name, role, date]

## Next review
[date and scope]
```

## 5. Boundaries and safety

- Do not invent calculations, test results, material data or standards compliance. Every number in the record must trace to a document, a test or a named engineer's check.
- Do not mark a review as signed off. The sign-off line belongs to the qualified engineer, and this skill leaves it empty.
- For safety-critical designs, say plainly that the applicable standard, a competent person and, where the law requires, a notified body or regulator are needed. Do not attempt to judge conformity.
- If the review uncovers a potential hazard, record it as critical, do not downplay it, and recommend stopping release until it is resolved.
- Keep confidential design data to the approved channels; do not ask for credentials or access to the user's systems.

## 6. Worked example

Input: a bracket holding a sensor on a machine, critical review, 500 units a year, vibration in use, one engineer and a machinist attending.

The pack has eight requirements, including stiffness, fatigue life, IP rating and assembly time. Findings: the tolerance stack leaves 0.2 mm of clearance at worst case (major, owner: designer); a tapped hole is too close to an edge for the expected load (critical, owner: designer, needs a redesign or a material change); the finish is specified for indoor use but the machine is washed down (major). The FMEA lists a fastener loosening mode with a high severity and a thread-locking mitigation. Decision: continue with actions, no production release until the critical item is closed. The sign-off line is left for the responsible engineer.

## 7. Common mistakes

- **A presentation instead of a review.** If nobody can say "hold", it is not a checkpoint.
- **Requirements without evidence.** "Should be strong enough" is not compliance.
- **Only the designer's numbers.** An independent check of the critical calculations is the point.
- **Ignoring the manufacturing voice.** The machinist often sees the problem the drawing hides.
- **Severity inflation or deflation.** Be consistent: what happens if it fails, who is harmed?
- **No owners or dates.** An action without an owner is a wish.
- **Closing a review with critical items open.** Record them and hold release.
- **A checklist with no questions.** Ticked boxes without notes prove nothing.
