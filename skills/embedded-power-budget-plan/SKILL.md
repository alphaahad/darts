---
name: embedded-power-budget-plan
description: Builds a power budget for a battery or adapter-powered embedded device - load inventory, sleep currents, regulator losses and battery-life estimates. Use when someone needs to know whether a battery will last, which regulator to use, or why a design runs flat overnight.
---

# Embedded Power Budget Plan

## Purpose

A power budget is arithmetic before it is electronics. List every load,
how much current it draws in each state, and how long it spends in that
state; add regulator losses; compare the result with the energy actually
available. Done on paper, it prevents the two classic failures: a device
that dies in hours instead of months, and a regulator that overheats
because nobody added up the current. Estimates are only as good as
their assumptions, so this method makes assumptions explicit and
measurable on the bench.

## Questions to ask first

- **Power source:** battery type and nominal voltage (for example two
  AA cells, a single lithium cell, a 9 V block), or a mains adapter
  with stated voltage and current rating? Rechargeable or primary?
- **Loads:** microcontroller board, sensors, display, radio, motors,
  LEDs, relays - exact parts where known, and which are always on.
- **Duty cycle:** how often does the device wake, sense, transmit,
  drive an output? Seconds awake per minute or hour, roughly?
- **Sleep ambition:** must it sleep for months, or is a night/week of
  runtime enough? Any always-on indicator or regulator quiescent draw?
- **Rails needed:** 5 V, 3.3 V, motor voltage - and which regulator or
  converter turns the source into each rail?
- **Environment:** temperature range (battery capacity falls in the
  cold), enclosure limits on heat, and expected service access.
- **Measurements available:** multimeter, bench supply with current
  readout, or a shunt/analyser for sleep currents in microamps?
- **Runtime target** the user actually needs, and what happens when
  the battery runs low - must it warn, save state, or just stop?

## Step-by-step workflow

### 1. Inventory loads by state

- For each part, record current in each relevant state: active,
  idle, sleep/standby, and off-but-connected. Use datasheet typical
  values and note worst-case figures separately where given.
- Include the quiet consumers people forget: regulator quiescent
  current, board power LED, USB-serial chip, pull-ups, sensor standby
  currents, and any "off" transistor leakage.
- Note peaks: radio transmit bursts, motor start, display refresh,
  SD-card writes. Peaks size the regulator and battery internal
  resistance even if they barely affect average energy.

### 2. Build a duty-cycle table

- For a representative period (one hour or one day), split time into
  states: seconds in sleep, seconds sampling, seconds transmitting,
  seconds driving loads.
- Compute average current: sum over states of (current in state x
  fraction of time in state). Keep units in milliamps or microamps
  consistently, and show the arithmetic so it can be checked.
- Do the same for energy where voltage changes over battery life:
  average current at the battery terminals is what empties it.

### 3. Account for conversion losses

- A linear regulator wastes the voltage difference as heat:
  power lost is roughly (input voltage - output voltage) x current.
  Check that heat can escape the enclosure, especially in a sealed box.
- A switching converter is more efficient but not perfect; use its
  datasheet efficiency at the actual load current, not the headline
  peak figure, and add its quiescent draw when load is tiny.
- Convert load current at each rail back to current at the battery:
  battery current is roughly (rail power / efficiency) / battery voltage.
  Average battery voltage over discharge, not just nominal fresh voltage.

### 4. Estimate usable battery energy honestly

- Take rated capacity (milliamp-hours) and apply derating factors the
  user can defend: discharge rate, temperature, ageing, and the
  converter cut-off voltage that ends useful life before the cell is
  truly empty.
- A common sensible approach: plan on 70-85% of rated capacity for a
  first estimate, and say which factor dominates the loss.
- Runtime estimate = usable capacity / average battery current.
  Present a range (optimistic datasheet-based and cautious derated),
  not a single falsely precise number.
- For rechargeable cells, note charge time and self-discharge between
  charges, and that capacity fades with cycles.

### 5. Size peaks, wiring and protection

- Check the regulator and battery can deliver peak bursts without
  voltage sag causing resets: compare peak current with ratings and
  consider bulk capacitance near pulsing loads.
- Check wire and track resistance at the longest runs for voltage drop
  at peak current, and fuse or protection where short circuits would
  otherwise overheat wiring or a lithium cell.
- For battery packs, confirm the protection board or specified holder
  matches the cell type; never charge primary cells, never mix worn
  and new cells in one pack without understanding the consequence.

### 6. Measure, then revise the budget

- Measure at the battery terminals: sleep current (needs a meter or
  method that resolves microamps), active average, and peaks.
- Replace datasheet-typical figures with measured ones in the table,
  and recompute runtime. Note which assumption changed the answer most.
- If sleep current dominates, the fixes are usually: a lower-quiescent
  regulator, removing an always-on LED or chip, or powering sensors
  only during measurement - in that order of effort.
- Re-check regulator temperature after an hour at worst-case load in
  its final enclosure position.

## Output format

```text
Source: <battery/adapter, nominal V, rated capacity, usable estimate>
Rails: <rail voltages and converters used, efficiency assumed>
Load table
  | Part        | Active mA | Sleep uA | Duty      | Avg contribution |
  | MCU board   | ...       | ...      | wakes 1 s/min | ...           |
Average current at battery: <X> mA (arithmetic shown)
Runtime estimate: <cautious> to <optimistic> <hours/days>, because <factors>
Peaks check: <largest burst, regulator/battery headroom>
Heat check: <worst regulator loss, enclosure note>
Measured vs assumed: <sleep current measured..., revision made>
Open risks: <cold capacity, ageing, cut-off, peak sag>
```

## Safety and boundaries

- **Low-voltage bench safety:** this plan covers low-voltage battery
  and adapter systems. Measure currents with the device powered off
  while changing meter ranges or connections.
- **Mains electricity:** designing or opening a mains power supply,
  or running a device from mains without a properly rated, enclosed,
  approved adapter, is outside this plan. Stop and use a qualified
  professional for any mains-side work, and use only certified adapters
  for the low-voltage side.
- **Batteries:** follow the cell manufacturer's limits for charge
  current, discharge current, temperature, and protection. Damaged,
  swollen, or very hot cells should be disconnected and disposed of
  through proper channels, not charged.
- **Heat:** a linear regulator dropping several volts at hundreds of
  milliamps dissipates real heat. Check temperature and enclosure
  ventilation before sealing a design; burns and melted insulation
  are budget failures discovered too late.
- **Datasheets decide:** regulator ratings, efficiency curves, cell
  capacity, and cut-off behaviour come from manufacturer documents
  for the exact parts. This plan organises the arithmetic; it does
  not replace those ratings.
- **ESD:** handle boards with normal anti-static precautions during
  assembly, so latent damage does not masquerade as a power fault.

## Worked example

**Situation:** A 3.3 V sensor node on two AA cells (about 6 V fresh,
2,400 mAh rated), waking once a minute for 0.2 s at 25 mA, sleeping
otherwise. A linear regulator is fitted.

**Budget produced:** Sleep draw measured at the regulator output was
90 microamps, of which the regulator itself took 60 - larger than the
sensor's few microamps. Active contribution: 25 mA x (0.2/60) is about
0.08 mA average. Battery-side average, allowing for a falling AA
voltage through a linear regulator, was roughly 0.17 mA. Usable
capacity derated to about 1,900 mAh gives roughly 460 days optimistic,
but the plan reports a cautious 6-9 months after temperature and
cut-off derating, and flags the regulator quiescent current as the
first fix - swapping to a low-quiescent regulator more than doubles
the estimate on the same cells.

## Common mistakes

- Using headline capacity at a discharge rate the battery never delivers.
- Forgetting regulator quiescent current, which can dwarf sleep current.
- Counting sensor sleep currents but not the board's USB chip or LED.
- Averaging at the regulated rail and forgetting conversion back to
  battery current at a falling battery voltage.
- Peak-efficiency figures used at microamp loads, where converters
  are far less efficient.
- No derating for cold, ageing, or the converter cut-off voltage.
- Sizing for average current while transmit bursts reset the device.
- A hot linear regulator sealed in a plastic box with no airflow.
- Treating a single precise runtime figure as a promise.
- Never measuring sleep current, so the dominant term stays a guess.
- Mixing new and old cells, or charging cells not designed for it.

## Closing note

Close by naming the dominant drain, the resulting runtime range, and
the one change that would improve it most. A budget that identifies
its biggest assumption, and how to measure it, has done its job.
