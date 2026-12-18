---
name: embedded-sensor-wiring-plan
description: Plans low-voltage sensor wiring for a microcontroller project - pin choices, pull-ups, level shifting, cable runs and bench checks before power-up. Use when someone is connecting sensors or modules to a microcontroller board and needs a wiring plan they can check before applying power.
---

# Embedded Sensor Wiring Plan

## Purpose

Most sensor problems are wiring problems wearing a software disguise:
a pin used twice, two devices driving the same line, a 5 V signal into
a 3.3 V input, or a missing common ground. A short plan made before
power is applied catches those faults on paper, where they are free.
The output is a pin-by-pin plan the builder can follow, check with a
multimeter, and debug modularly - one sensor at a time.

## Questions to ask first

- **Which microcontroller board exactly**, and which chip and voltage
  does it use? Board variant and revision matter for pin capabilities.
- **Which sensors or modules**, exact part numbers where possible, and
  any breakout board variants (these often differ in onboard pull-ups
  and regulators).
- **Interface per device:** analogue, digital, serial (UART), shared
  bus such as I2C or SPI, or one-wire style. Any device datasheets or
  pinout diagrams to hand?
- **Supply voltage each device needs**, and the board logic voltage.
  Are they the same, or is level shifting needed between them?
- **Where will devices sit?** On the same bench, across a box, or metres
  away, with cables passing near motors, relays, or mains wiring?
- **What must be left free:** programming pins, boot-mode pins, pins
  needed later, or pins reserved by the board (for example a built-in
  LED or flash chip).
- **Environment:** indoors bench only, or an enclosure with heat,
  moisture, vibration, or long cable runs?
- **Test gear available:** multimeter, and ideally a logic analyser or
  oscilloscope for bus signals.

## Step-by-step workflow

### 1. Inventory every device before touching a wire

- List each sensor/module with: supply voltage range, logic levels,
  interface type, current draw (typical and peak from the datasheet),
  and any onboard pull-ups, regulators, or level shifters on a breakout.
- Note anything the datasheet forbids or warns about: absolute maximum
  input voltage, devices that must not share a bus, open-drain lines
  that need external pull-ups.
- Record the source of each fact - datasheet section or module pinout -
  so disagreements can be resolved against documents, not memory.

### 2. Allocate pins on paper

- Start a table: device pin, signal, board pin, board pin function
  (analogue input, PWM, bus clock/data, interrupt), and notes.
- Reserve boot, programming, and debug pins for their board purpose;
  do not casually assign them to sensors.
- For shared buses, put all devices on the same clock/data pins and
  check for address clashes where devices have fixed addresses.
- Prefer interrupt-capable pins for devices that signal readiness, and
  analogue-capable pins only where analogue reading is actually needed.
- Check each board pin's electrical limits in the chip datasheet:
  input voltage tolerance, sink/source current, and any 5 V-tolerant
  claims for the specific package and mode in use.

### 3. Decide pull-ups, series parts and level shifting

- **I2C and other open-drain buses:** work out total pull-up resistance
  needed. Breakout boards often carry their own pull-ups; several in
  parallel can make the bus too stiff. One set, sized sensibly, is the aim.
- **Level shifting:** where a 5 V device meets a 3.3 V input, plan a
  proper method from the datasheets: a level shifter designed for the
  bus type, a voltage divider for slow one-way signals, or a device
  variant that runs at 3.3 V. A plain divider is not suitable for fast
  or bidirectional bus lines.
- **Long or noisy runs:** consider series resistors near the driver,
  twisted pairs for clock/data with ground, and keeping signal lines
  away from motor and relay wiring.
- **Analogue sensors:** plan a stable reference, decouple the supply
  at the sensor, and keep analogue lines short and away from digital
  clock lines where the layout allows.

### 4. Plan power and grounding routes

- Draw how supply reaches each device: board rail, separate regulator,
  or direct battery. Check total current against rail and regulator
  ratings, including sensor peaks.
- Ensure every device shares a common ground reference with the board.
  A sensor powered elsewhere without a ground link has no reliable signal.
- Plan decoupling capacitors close to each device as the datasheet
  suggests, especially for radio and fast-switching parts.
- Decide connector types that cannot easily be plugged in backwards
  for power lines, and label polarity where connectors are symmetrical.

### 5. Plan the cable and mechanical layout

- Sketch device positions, cable lengths, and routing. Keep bus cables
  short; long I2C runs are a common failure.
- Choose one colour convention for power, ground, and each signal, and
  write it in the plan. Consistency beats cleverness.
- Strain-relieve cables at connectors; a wiring plan that tugs loose
  in its enclosure is not finished.

### 6. Bench checks before first power-up

- With power off, check continuity and shorts with a multimeter:
  supply to ground, and each signal line to its intended pin.
- Verify with a meter that no 5 V rail is connected to a 3.3 V-only pin,
  and that ground is common end to end.
- Power up with one device at a time, starting with the simplest.
  Confirm its supply voltage at its own pins, then look for its
  expected behaviour or bus response before adding the next device.
- Capture bus behaviour where gear allows: pulled-up idle levels,
  clock present, acknowledgement after an address, sane analogue counts.

## Output format

```text
Board: <exact board/revision, logic voltage>
Devices
  <part> | supply <range> | interface <type> | sheet note <pull-ups etc.>
Pin plan
  | Device pin | Signal   | Board pin | Function | Notes        |
  | VCC        | +3V3     | 3V3       | power    | common ground |
  | SDA        | data     | ...       | I2C      | one pull-up set |
Power and levels: <rails, total current estimate, level shifting used>
Cable plan: <lengths, colours, routing, connectors>
Before power: [ ] continuity/shorts checked  [ ] levels verified
Bring-up order: <device 1, test> then <device 2, test> ...
```

## Safety and boundaries

- **Low-voltage bench safety:** this plan covers low-voltage sensor
  wiring at board and battery levels. Work power-off while wiring,
  and check for shorts before applying power.
- **Datasheets decide:** voltage ranges, absolute maximum ratings,
  pull-up requirements, and level compatibility come from the chip
  and module datasheets for the exact parts in hand. If a number is
  not in a document, treat it as unknown, not as a guess.
- **Mains electricity:** sensors or wiring that connect to mains,
  or relays/actuators switching mains loads, are outside this plan.
  Stop and use a qualified professional with properly rated, enclosed
  equipment. Keep low-voltage sensor wiring physically separate from
  any mains wiring.
- **ESD:** handle boards and electrostatic-sensitive sensors with an
  earthed wrist strap or by touching an earthed point first, on an
  anti-static mat where possible, and store parts in anti-static bags.
- **Batteries:** do not wire charging circuits by guesswork. Use the
  protection and charge method the cell and board specify, and never
  exceed a cell's rated current.
- **Shorts and heat:** if a regulator or device becomes hot, smells,
  or draws abnormal current at first power, disconnect immediately and
  recheck the plan - do not leave it powered to "settle down".

## Worked example

**Situation:** A 3.3 V board, one I2C temperature sensor on a breakout
with onboard 4.7 kohm pull-ups, and one analogue light sensor.

**Plan produced:** SDA/SCL on the board's labelled I2C pins with no
extra pull-ups added, because the breakout already provides them;
address checked against a second I2C device in the project - no clash.
The light sensor is wired to a free analogue pin, powered from 3.3 V,
with its ground run straight back to the board's ground star point.
Cable kept to 15 cm, clock/data twisted with ground. Before power:
meter confirmed no 3.3 V-to-5 V connections and no supply shorts.
Bring-up order: temperature sensor first (expect bus acknowledgement),
then light sensor (expect counts varying with a hand shadow).

## Common mistakes

- Wiring from a pinout diagram for a different board revision.
- Two devices driving one line, or a push-pull output tied to another.
- Doubling up onboard pull-ups until a bus cannot pull low properly.
- 5 V logic into a pin whose datasheet maximum is lower than 5 V.
- Forgetting the common ground when a sensor is powered separately.
- Using boot or programming pins for sensors, then being unable to flash.
- Long I2C cable runs near motors, blamed on the library afterwards.
- Level-shifting a fast bidirectional bus with a simple divider.
- Powering everything up at once, so a single fault masks all others.
- No colour convention, so replacement cables are wired differently.
- Trusting memory for voltage limits instead of reading the datasheet.
- Leaving supply pins un-decoupled on noisy or radio parts.

## Closing note

End with the bring-up order and the single first test. A wiring plan
is good when a second person could wire from it, check it with a
meter, and power up one device at a time without asking questions.
