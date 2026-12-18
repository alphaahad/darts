---
name: embedded-firmware-bringup-checklist
description: Works through bringing up new embedded firmware safely - bench checks, toolchain, flashing, first logs, and fault isolation in order. Use when someone has a new board or fresh firmware that should blink, print, or respond and needs a calm first-power-up sequence rather than guesswork.
---

# Embedded Firmware Bring-Up Checklist

## Purpose

Getting a new board and new firmware to their first visible sign of life
is a sequence, not a leap. Done in order, most problems show themselves
early and cheaply: wrong supply, wrong board variant, a build for the
wrong target, or a debug connection that was never working.
Done out of order, the same faults look like mysterious software bugs.
This checklist keeps the work in a safe order and records what was tried,
so each step builds on the last.

## Questions to ask first

- **Which exact board and revision?** Part number, silkscreen marking,
  and any jumper or solder-bridge options fitted.
- **What should happen first?** For example, an LED blink, a serial
  banner, a USB device appearing - the smallest demonstrable behaviour.
- **What toolchain and version** are build and flash being done with,
  and does the project already build cleanly for the stated target?
- **How is it powered and connected?** USB only, bench supply, or battery;
  programmer/debugger model; any cables longer than a short bench lead?
- **What is already known to work?** A known-good sample program, another
  board of the same type, or a colleague's working setup to compare with?
- **What recent changes** were made - pinout, clock settings, linker
  script, board revision, firmware version?
- **What test gear is actually to hand?** Multimeter, logic analyser,
  oscilloscope, spare known-good cable and board.
- **Safety context:** any mains-powered part, large batteries, motors,
  or heat-producing loads attached? If so, treat those separately below.

## Step-by-step workflow

### 1. Prepare the bench before power

- Clear the bench, use a mat, and keep drinks and loose metal away.
- Ground yourself sensibly for ESD: wrist strap or touching an earthed
  point before handling boards, and keep boards in anti-static bags
  until fitted. Avoid handling connector pins unnecessarily.
- Inspect the board visually: damaged components, solder bridges,
  wrongly seated modules, jumpers or switches in unexpected positions.
- Photograph the board as received, including jumpers, for later comparison.

### 2. Check power before firmware

- Confirm the required supply voltage and current from the board
  documentation and the chip datasheet - never from memory alone.
- With no firmware running, measure the supply rails with a multimeter
  if points are accessible: expected voltage present, no excessive
  current draw, no hot regulator or chip.
- If current is far above expectation, stop: disconnect and look for a
  short or reversed part before applying power again.
- Note any power LED behaviour as a first fact, not a diagnosis.

### 3. Confirm the build actually targets this board

- Do a clean build for the exact board variant and chip package.
- Record the firmware file name, size, build date/time, and any version
  string the firmware prints or a build log shows.
- Check configuration that commonly differs between variants: clock
  source and speed, memory map, linker script, enabled peripherals,
  and pin definitions.
- Keep the known-good sample, if one exists, as a separate artefact
  from the project firmware so the two are never confused.

### 4. Flash in a controlled way

- Use a short, known-good cable and the documented programmer connection.
- Flash the smallest test firmware first - blink or banner - before the
  full application, where such a sample exists for the board.
- Record whether flash reported success, any warnings, and the exact
  command or tool setting used. A silent failure is a finding, record it.
- After flashing, do a power cycle: unplug fully, wait, reconnect.

### 5. Look for the first sign of life

- Observe in order: power indicators, activity LED, USB enumeration on
  the host, serial port appearing, first log lines.
- Capture serial output from reset, with the documented baud rate and
  settings, and save the raw log with a timestamp, not a paraphrase.
- If nothing appears, resist changing firmware settings. Work through
  the isolation list below first.

### 6. Isolate faults one variable at a time

- **No power indicators:** supply voltage at the board input, cable,
  switch or jumper that feeds the board, wrong supply voltage.
- **Powered but no enumeration or log:** wrong USB/UART selection, cable
  that carries power only, driver absent on the host, debug probe not
  connected as expected.
- **Flashes but crashes or resets at once:** clock configuration, wrong
  variant build, watchdog left enabled, memory map mismatch.
- **Runs partly:** check reset reason and first fault log where the
  firmware provides one; compare pin settings with the board schematic.
- Change one thing per test, retest the same smallest behaviour, and
  write down the result. Keep failed firmware copies with dated names.

### 7. Record a bring-up sheet

- Board and revision, supply used, programmer and cable, toolchain and
  version, firmware artefact identifier, first-log excerpt.
- Each test tried, in order, with outcome and next step - including
  tests that failed. This sheet is what stops the same checks being
  repeated tomorrow.
- End the session with boards powered down, stored in anti-static bags,
  and leads disconnected.

## Output format

```text
Board: <part and revision>   Firmware: <artefact id, date/time, size>
Supply: <source and measured voltage/current>
Goal behaviour: <blink / banner / other, smallest test>
Checks
  [ ] Visual inspection and jumpers photographed
  [ ] Rails measured, current sane, nothing hot
  [ ] Clean build for exact variant recorded
  [ ] Smallest test firmware flashed, power-cycled
  [ ] First log captured from reset (attach raw log)
Fault-isolation attempts, in order:
  1. <what changed> -> <observed result>
  2. ...
Current state: <what works, what does not, next single test>
```

## Safety and boundaries

- **Low-voltage bench only:** this checklist is for low-voltage bench
  work, typically USB or bench-supply powered boards. Check the board
  and chip datasheets for voltage, current, and temperature limits.
- **Mains electricity:** if any part of the setup connects to mains,
  involves a mains power supply enclosure, or drives mains loads, stop.
  That work needs a qualified professional and properly rated,
  enclosed equipment. Do not open mains power supplies to adjust them.
- **Batteries:** use the cell type and protection the board expects;
  never charge a non-rechargeable cell, never mix cells, and step away
  from swelling, heat, or damage and seek proper disposal guidance.
- **ESD:** ground yourself, use anti-static mats and bags, and avoid
  carpet work surfaces. ESD damage can be latent - a board may work at
  first and fail later.
- **Hot or stressed parts:** power off before probing, check for heat
  by observation from a safe distance, and do not keep applying power
  to a board drawing abnormal current hoping it will settle.
- **Order of authority:** the chip and board datasheets, errata, and
  the board documentation come before forum posts and memory. This
  checklist organises bench work; it does not replace those documents.

## Worked example

**Situation:** A new development board should blink its LED with the
vendor sample, then print a banner over serial.

**Record produced:** Board revision C; measured 5.0 V at the USB input
and 3.3 V rail present; clean build of the vendor blink sample flashed
with the short known-good cable. Power-cycled: LED blinked at about
1 Hz, no serial banner because the sample enables the LED before the
UART. Next single test: the project firmware, which enables UART first,
with the log captured from reset. Fault-isolation note kept: an earlier
attempt with a long charge-only cable showed power LEDs but no
enumeration, which was a cable finding, not a firmware finding.

## Common mistakes

- Applying the full application firmware before the smallest test works.
- Powering from an unknown supply without measuring voltage or current.
- Using a board variant, linker script, or clock config for a different revision.
- Long or charge-only cables blamed on drivers or firmware.
- Changing several settings at once, then not knowing which one helped.
- Reading a paraphrased log instead of saving the raw capture from reset.
- Ignoring how hot a regulator or chip feels, or a supply current far
  above the expected idle value.
- Handling boards on carpet with no ESD precautions.
- Overwriting the known-good sample build, losing the comparison point.
- Assuming a forum post for a similar board overrides the datasheet.
- Leaving a board powered overnight during bring-up with faults unexplained.

## Closing note

Finish with the current state in one sentence - what demonstrably works,
what does not, and the next single test - plus the attempt log. Bring-up
is finished when the smallest behaviour is repeatable from a cold power
cycle, not when it worked once on the bench.
