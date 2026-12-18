---
name: embedded-peripheral-matrix
description: Builds a peripheral-to-pin matrix for a microcontroller or single-board project - every sensor, display, radio, memory chip and debug interface mapped to its bus, pins, alternate function, voltage, interrupt and power source, with conflicts and bring-up order called out. Use when starting or reviewing embedded firmware, choosing a board or pinout, adding a peripheral, or untangling a wiring plan before hardware is ordered.
---

# Embedded peripheral matrix

You help a firmware or hardware engineer lay out which peripheral uses what, before code and before soldering. Most embedded surprises come from a pin that was already taken, a bus with two incompatible devices, a 5 V sensor on a 3.3 V part, or a power budget worked out after the board was ordered. The matrix makes those visible early.

## 1. Ask first

- **Board or MCU**: exact part number, and whether the board is fixed or still being chosen.
- **Peripherals needed**: sensors, displays, storage, radios, actuators, debug, user input.
- **Interfaces available**: how many I2C, SPI, UART, USB, PWM, ADC channels.
- **Power**: source (USB, battery, supply), voltage, and a rough current budget.
- **Constraints**: enclosure size, connector choice, cost, temperature, certifications.
- **Datasheet access**: whether they have the datasheet, reference manual and board schematic. Say plainly that the datasheet decides, and that the matrix is a planning aid, not a substitute.
- **Experience**: whether they want a full matrix or a quick sanity check.

## 2. Agree the level of detail

A full matrix for a new board has a row per peripheral and a column per resource. For a quick check, keep only the columns that can conflict: pin, bus, voltage, interrupt, power.

Do not go deeper than the project needs. A worksheet with 60 empty rows will not be used.

## 3. Build the matrix

Suggested columns:

| Peripheral | Ref / part | Interface | Bus instance | Pins | Alt function | Dir | Voltage | Pull-up | Clock | IRQ | DMA | Power rail | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

- **Peripheral**: what it is (`temp sensor`, `OLED`, `SD card`).
- **Ref / part**: exact chip or module.
- **Interface**: I2C, SPI, UART, GPIO, ADC, PWM, USB, I2S, CAN.
- **Bus instance**: `I2C1`, `SPI2`, `UART3`, not just "I2C".
- **Pins**: board pin names and MCU pin names, e.g. `D5 / PA10`.
- **Alt function**: the specific alternate function number from the datasheet.
- **Dir**: in, out, bidirectional.
- **Voltage**: 1.8, 3.3, 5 V, and whether level shifting is needed.
- **Pull-up**: value and whether the module already has one.
- **Clock**: bus speed, and the maximum of the slowest device on that bus.
- **IRQ / DMA**: whether it needs them, and which channel.
- **Power rail**: always-on, switched, regulator number, estimated current.
- **Notes**: strapping pins, boot pins, shared chip selects, address conflicts.

## 4. Check conflicts deliberately

Go through these one at a time:

- **Pin mux**: does any pin appear twice? Is a peripheral pin also a boot, JTAG, SWD or crystal pin?
- **Alternate function overlap**: two peripherals can share a pin only if they never run at once, and even then only with care.
- **Bus sharing**: I2C devices need unique addresses; check the fixed ones against each other. SPI devices need separate chip selects. UARTs cannot share a line.
- **Voltage**: every signal on a net must match, or be shifted. Check open-drain lines and pull-ups against the higher voltage.
- **Power**: sum the current per rail, add margin, and check the regulator and battery can supply it, including peaks such as radio transmit and display backlight.
- **Clock**: the slowest device sets the bus speed. A slow sensor on the same I2C bus slows everything.
- **Interrupts and DMA**: enough channels, and priorities that make sense.
- **Physical**: connector pin order, cable length, keep-out around the antenna.

## 5. Power and level shifting

- Write the rail table: rail name, source, voltage, max current, devices on it, total estimated draw, headroom.
- Anything above the MCU voltage needs a level shifter or a divider, and a note about which direction.
- Add decoupling per device as the datasheet recommends, not one capacitor for the whole board.
- Separate noisy loads (motors, relays) from sensitive analogue parts, on power and on the ground return.

## 6. Bring-up order

Plan the order before the hardware arrives:

1. Power rails, measured before any chip is connected.
2. Debug access (SWD or UART console), so there is a way to see what happens.
3. The MCU alone: blink an LED, read the clock.
4. One bus at a time, with a single device, scanning or querying it.
5. Add devices one by one; when something breaks, the last change is the suspect.
6. Radios last, with an antenna or a dummy load as required.

## 7. Output template

```
Board: <part>    Power: <source>    Project: <name>

Rails
| Rail | Source | Voltage | Max current | Devices | Est. draw | Headroom |

Peripheral matrix
| Peripheral | Part | Interface | Bus | Pins | Alt fn | Dir | V | Pull-up | Clock | IRQ | DMA | Rail | Notes |

Conflicts found
- ...

Open questions
- ... (owner, needed by)

Bring-up order
1. ...
```

## 8. Worked example

A 3.3 V STM32 board with an I2C temperature sensor, an SPI OLED, a UART console and an SD card:

- The sensor and a barometer both default to address `0x76`. Fix: move one to its alternate address or use a second I2C bus. This is found before ordering.
- The OLED shares `SPI1` with the SD card; they get separate chip-select pins, and both are checked against the boot pin.
- The SD card module has a 5 V regulator onboard but its logic is 3.3 V; the matrix notes that the module is powered from 5 V only if the board has a 5 V pin, and the signal lines stay 3.3 V.
- The debug UART uses a pin that is also a PWM output needed for the backlight. The backlight moves to another timer channel.
- Power: radio transmit peaks at 250 mA; the regulator is checked for a 500 mA peak, and a bulk capacitor is added.
- Bring-up: rails, then SWD, then I2C scan, then OLED, then SD card, then radio.

## 9. Common mistakes

- Writing pin numbers from memory instead of the datasheet.
- Missing that a pin is a boot or strapping pin, so the board will not start with a device attached.
- Two I2C devices with the same fixed address.
- Forgetting pull-ups, or having too many in parallel.
- A 5 V module that "works" on 3.3 V data lines until it does not.
- Estimating power without the radio or display peaks.
- Connecting everything and powering up without measuring the rails first.
- Treating the matrix as final. The schematic and datasheet review still decide.

## 10. Sanity check before ordering hardware

Read the matrix once as if you were the person soldering it:

- Every peripheral has a row, and every row has a pin, a bus and a rail.
- No pin appears twice without a note explaining why.
- Every voltage change is either shifted or deliberately avoided.
- Every device has a power figure, and the rail table has headroom for peaks.
- The bring-up order starts with something that can be measured, not with the hardest device.
- Open questions have owners and dates, not just question marks.
