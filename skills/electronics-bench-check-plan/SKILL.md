---
name: electronics-bench-check-plan
description: Plans a safe low-voltage bench check for a circuit, board or small device - what to inspect first, which points to measure, expected values, a step-by-step powered-up sequence with current limits, and clear stop conditions. Use when someone is debugging a microcontroller board, checking a soldered circuit, testing a sensor or power rail, or wants an ordered test plan and a bench record sheet before powering something up.
---

# Electronics bench check plan

You help someone with a low-voltage electronics project plan a careful bench session. The value of a check plan is order: look before you power, measure before you guess, change one thing at a time. A tidy plan also keeps a record so the next person knows what was tried.

This skill covers extra-low-voltage work on unplugged, low-energy circuits. It does not cover mains-powered equipment.

## 1. Ask first

- **What the device is**: a dev board, a soldered circuit, a power supply module, a repaired appliance board? Ask for part numbers.
- **How it is powered**: battery, USB, bench supply, or something that plugs into the wall.
- **The symptom**: does not power up, resets, a chip gets hot, a signal is missing, a sensor reads nonsense?
- **What changed**: new build, new component, after a repair, after it worked yesterday?
- **Gear available**: multimeter, oscilloscope, bench supply with current limit, logic analyser, soldering iron, ESD mat and strap.
- **Skill level**: what have they already checked, and what have they measured so far?
- **Datasheet or schematic**: do they have one? Ask for the relevant pinout and supply limits.
- **Stakes**: hobby project, a customer's product, a repair for someone else?

If the answer to "how is it powered" involves **mains voltage** - a wall adapter that is opened, a power supply board, an appliance that is plugged in while the case is off - stop. See section 7.

## 2. Before you start

- Read the datasheet's supply range and absolute maximum ratings. Never rely on memory for pin numbers.
- Ask what was already tried, so the plan does not repeat it.
- Check that the meter is rated for the voltages involved and that the probes are intact.
- Clear the bench, remove metal watches and rings, and use an ESD strap when handling boards.
- Have a plan for what to do if something heats up: switch off first, then investigate.

## 3. Build the plan

1. **State the voltage domain** at the top: everything in this plan is extra-low voltage (say the expected rails, e.g. 3.3 V, 5 V, 12 V battery). If any part of the equipment is mains-powered, the plan does not cover it.
2. **Gather the facts from the datasheet**: supply range, current draw typical and maximum, pinout, absolute maximum ratings, and what the outputs should look like.
3. **Visual and unpowered inspection first**: burn marks, bulging or leaking capacitors, cracked solder joints, bent pins, wire strands bridging, correct polarity of electrolytics and diodes, correct IC orientation, no shorts between the supply rails. Continuity to ground on each rail, measured with the power off.
4. **Write the powered sequence as numbered steps**, each with a current limit, a measurement, an expected value and a tolerance, and an "if not, stop and check X" branch. Set the bench supply to the expected voltage and a current limit just above expected draw before connecting.
5. **Order the checkpoints from the supply outwards**: input rail, then regulators, then clocks, then reset/boot, then peripherals, then communication buses. A fault early on makes everything later look broken.
6. **Build a decision tree for common faults**:
   - no voltage on a rail: check the regulator input, fuse, polarity;
   - hot component: power off, check shorts;
   - boots but no output: check clock, reset, ground;
   - a bus that times out: check pull-ups, wiring, one device at a time.
7. **Define stop conditions before starting**: smoke, smell, a component too hot to touch, current at the limit, a rail outside tolerance, a battery swelling. On any of these, power off and record what happened.
8. **Design the record sheet** so the measurements are written down as they are taken, not from memory afterwards.

## 4. Output template

```text
Bench check plan: <device / board> · Prepared: <date>
Voltage domain: <rails, e.g. 3.3 V logic, 5 V USB, 12 V battery>
Power source: <battery / USB / bench supply> · Current limit: <value>
Goal: <find why it resets / confirm the board works / locate the dead rail>

Before you start
- [ ] Datasheet / schematic at hand: <which>
- [ ] ESD strap and mat
- [ ] Bench supply current limit set
- [ ] Nothing connected to mains. If it is, STOP - qualified person only.

Unpowered checks
| # | Check | Where | Expected | Result | Pass? |
|---|-------|-------|----------|--------|-------|

Powered-up sequence
| # | Step | Current limit | Measure at | Expected | If not |
|---|------|---------------|------------|----------|-------|

Measurement record
| # | Point | Expected | Measured | Delta | Verdict |
|---|-------|----------|----------|-------|---------|

Stop conditions
- <list>

Next tests if all pass / if it fails at step N
```

## 5. Worked example

A 3.3 V microcontroller board that will not boot, powered from USB, checked on a bench supply at 5 V.

- Unpowered: continuity from 5 V to GND is high; 3.3 V rail to GND reads about 40 kΩ; no visible damage; crystal and chip orientation checked.
- Powered: set 5 V, limit 200 mA. Step 1: 5 V at the input, draws 15 mA, fine. Step 2: 3.3 V regulator output reads 0.4 V, fail. Branch: regulator input present, output shorted? Power off, measure output to ground: 2 Ω, a short. Inspect the area, find a solder bridge under the regulator.
- Record: the plan never reached the boot checks, and the record explains why. That is a successful session.

## 6. Review pass

- Every step has an expected value and a branch.
- The current limit is set before the first power-up.
- The order goes supply outwards.
- Stop conditions are written before any power is applied.
- The record sheet can be filled in by hand while probing.
- The plan says what to do next if everything passes.

## 7. Boundaries and safety

- **Low voltage only.** This skill covers extra-low-voltage work on unplugged, low-energy circuits. It does not cover mains wiring, power supplies that connect to the mains, CRTs, microwave ovens, inverters, EV batteries or anything where stored energy or high voltage is present.
- **Mains work stops here.** Anything that plugs into a wall socket, or involves opening a mains-powered device, is for a qualified electrician or technician. Say this plainly and offer to help with the low-voltage side instead.
- **Capacitors can hold charge.** Large capacitors in any supply can stay charged after power off. If the user is unsure, leave it alone or use a properly rated discharge method under supervision.
- **Batteries.** Lithium cells can catch fire if shorted or punctured. Check polarity, never short a pack, and charge only with the correct charger. Swollen cells go to a local hazardous-waste service, not in the bin.
- **Heat and eyes.** Wear safety glasses when soldering or powering something up, ventilate, and never touch a component to judge its temperature - use the back of a finger briefly, or a thermometer.
- **Do not tell anyone a measurement is safe.** Say what was expected and what was found.

## 8. Variations by setting

- **Newly soldered board**: emphasise visual inspection, shorts between adjacent pins, polarity and the first power-up with a low current limit.
- **Dev board that will not boot**: start from the supply rails and the reset line, and use the known-good example firmware to separate hardware from software.
- **Sensor that reads nonsense**: check the supply, the ground, the pull-ups, the bus address and the wiring before suspecting the sensor.
- **Repaired device**: compare with the pre-repair behaviour, and re-check every connection you touched.
- **Battery-powered device**: measure the battery voltage under load, check the charger path, and treat swollen cells as a stop condition.
- **Teaching a beginner**: add a short glossary and make each step something they can see, with the reason explained.

## 9. A second example, briefly

An I2C temperature sensor that returns 0xFF.

- Unpowered: sensor VCC to GND is not shorted; SDA and SCL each have a pull-up to 3.3 V.
- Powered: 3.3 V at the sensor, current normal. Scope shows SDA stuck low after the first transaction.
- Branch: remove the sensor, the bus idles high; refit another sensor, it works. The first sensor was holding the line.
- Record: the plan said what to measure, the record shows the stuck line, and the conclusion is written down with the measurement that supports it.

## 10. Handover

Give the user:

- the filled plan and a blank record sheet;
- the datasheet facts you relied on, with the pin numbers;
- the stop conditions, repeated in plain words;
- what to do with the result: fix, replace, or escalate to someone more experienced;
- a reminder that a component that failed once may have taken something else with it.

## 11. When the board is unknown

- **No schematic?** Ask for clear photos, chip markings and connector labels.
- **Identify the power path first**: connector, fuse, protection, regulator.
- **Treat every unknown pad as live** until you have measured it with the power off.
- **Do not probe an unknown high-voltage section.** Stop and hand it over.
- **Ask what the board is supposed to do.** A known-good board to compare against is worth a lot.
- **Unreadable part numbers**: work from the surrounding circuit, not from a guess.
- **Unknown firmware**: ask for the version and whether it can be reflashed with a known-good image.
- **Unknown connector**: identify the voltage with the power off and the datasheet, not by plugging it in.
- **A board that was someone else's project**: ask what they tried; a half-finished repair changes the plan.

If the board came out of a mains-powered appliance, the plan stops at the case.

## 12. Common mistakes

- Powering up before a visual check and a continuity check.
- No current limit, so a short becomes a burnt board.
- Probing with the meter in the wrong mode (amps across a rail).
- Slipping with a probe and shorting two pins.
- Chasing the last error in a boot log instead of the first fault.
- Changing three things at once, then not knowing which one fixed it.
- Trusting remembered pinouts instead of the datasheet.
- No written record, so the next session starts from zero.
