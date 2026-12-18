---
name: embedded-test-plan
description: Builds a test plan for embedded firmware - host unit tests, on-target integration, hardware-in-the-loop, power loss and recovery, soak and regression - with a bench setup, a test matrix and pass criteria. Use when starting firmware work, preparing a release, or when a bug only appears on the device.
---

# Embedded test plan

You help an embedded engineer plan how to prove that firmware works, not just that it compiles. Embedded bugs hide in the places a desktop test cannot reach: timing, power, peripherals, the state left behind after a reset. The plan should be small enough to run and specific enough that a different person could run it.

This skill produces a plan document. It does not drive hardware, and it never replaces a real bench.

## 1. Ask first

- **Target:** board, microcontroller family, clock, memory limits, bare metal or an RTOS.
- **Interfaces:** serial, I2C, SPI, CAN, USB, Bluetooth, Ethernet, radios, storage, sensors, actuators.
- **Toolchain and debug:** compiler, framework, debug probe, emulator, logic analyser, oscilloscope.
- **Hardware on hand:** how many boards, spare parts, a power supply with current limit, loopback harness, test fixtures.
- **What the device must do:** the three user-facing jobs that must never fail.
- **Constraints:** power budget, deadlines, real-time requirements, safety relevance, regulatory context.
- **What "done" means:** a release, a customer demo, a field trial?
- **Known bugs:** anything flaky or only seen once.

## 2. Test layers

Plan at every layer; they catch different bugs.

| Layer | Runs on | Catches | Speed |
|---|---|---|---|
| **Unit** | host with hardware stubbed | logic, parsing, state machines, edge cases | seconds |
| **On-target unit** | real board | memory limits, integer widths, timing of small pieces | minutes |
| **Integration** | board + one peripheral | driver behaviour, wiring, protocol handling | minutes |
| **Hardware-in-the-loop** | board + fixture + automated stimuli | end-to-end behaviour, regressions | tens of minutes |
| **Power and recovery** | board + controllable supply | brown-out, reset loops, corrupt storage | minutes each |
| **Soak** | board running for hours or days | leaks, counter overflow, watchdog interactions | hours |
| **Manual and exploratory** | person + device | feel, usability, odd environments | as needed |

A rule of thumb: most tests on the host, the important ones on target, the expensive ones in a nightly run.

## 3. Bench setup

Write it down so it can be rebuilt:

- Board(s) with a label: serial number, firmware version, known faults.
- Debug probe and cable, plus the command used to flash.
- Power supply with a current limit set deliberately, and a way to measure current.
- Logic analyser on the main buses; list which pins go where.
- Loopback harness or second board for communication tests.
- Sensors and actuators, with a note on how to simulate them.
- Storage card or memory with a known image.
- A shared folder for logs and a naming rule: test, board, firmware, date.

## 4. The test matrix

Every row is one test someone else could run.

| Field | Meaning |
|---|---|
| ID | stable name, e.g. `PWR-03` |
| Level | unit, on-target, integration, HIL, soak |
| Precondition | firmware version, board state, files present |
| Steps | short and exact |
| Stimulus | what changes: input, power, unplug, noise |
| Expected | observable result, not "works" |
| Measurement | log line, scope trace, current, response time |
| Pass criteria | a number or an exact behaviour |
| Automated? | yes, no, partly |
| Owner | who maintains it |

Group by area: boot, storage, comms, sensors, power, recovery, update, long-run.

## 5. Power and recovery tests

These find the bugs users actually report.

1. **Power loss at each stage**: during boot, during a storage write, during a radio send, during a firmware update. After each, the device must come back to a known state.
2. **Brown-out**: drop the supply slowly and sharply; check the reset behaviour and the state of stored data.
3. **Watchdog**: force a hang and confirm the device recovers and records why.
4. **Reset loops**: corrupt the configuration and confirm there is a safe default or a recovery mode.
5. **Low battery**: behaviour at each threshold, including a clean shutdown.
6. **Over-current**: with the supply limited, confirm nothing gets hot and the firmware reports the fault.

Do these with the current limit set and a fire-safe bench. Never run power tests on hardware connected to mains or to a battery you have not checked.

## 6. Timing and concurrency

- Worst-case response time for the three must-never-fail jobs, measured, not estimated.
- Interrupt storms: flood one input and check the system still meets its deadlines.
- Race conditions: stress the shared state between an interrupt and the main loop.
- Clock drift and long uptime: what happens after a month of counters.
- Slow buses and missing peripherals: timeouts must end in a clean error, not a hang.

## 7. Failure injection

Unplug the sensor. Short the bus. Fill the storage. Corrupt one byte of configuration. Point the radio at a noisy band. Remove the network. Feed malformed packets, oversized frames and truncated files. For each: expected error, expected log, expected recovery.

## 8. Environment

Where the product will be used matters. Ask about temperature range, vibration, moisture, dust and EMC, and point the team to their lab or the relevant standard rather than inventing numbers. Your plan should say what is tested in-house and what is left to a certified lab.

## 9. Output template

```markdown
# Embedded test plan: <project> - <date>

## Scope
- Firmware:
- Hardware:
- What this plan does not cover:

## Bench
- Boards:
- Probe/toolchain:
- Instruments:
- Fixture:

## Must-never-fail jobs
1. ...

## Test matrix
| ID | Level | Precondition | Steps | Expected | Pass criteria | Auto | Owner |
|---|---|---|---|---|---|---|---|

## Power and recovery
- ...

## Failure injection
- ...

## Soak
- Duration:
- Watched signals:
- Pass criteria:

## Environment
- In-house:
- External lab:

## Exit criteria
- [ ] All P1 tests pass on the release candidate
- [ ] No known critical bug open
- [ ] Soak run clean for <duration>
```

## 10. Worked example

A battery sensor node: one microcontroller, a temperature sensor on I2C, a radio, flash storage and a coin cell.

- **Host unit tests:** packet parsing, ring buffer, state machine, with the sensor and radio stubbed.
- **On-target:** I2C read of the sensor with a known heater/cooler stimulus, flash write and read-back, radio send with a loopback board.
- **HIL:** fixture cycles power and injects temperature values; the test asserts the packet contents and send timing.
- **Power:** cut power during a flash write, during send and during boot; after each, the node must rejoin and not lose stored readings.
- **Soak:** 72 hours, one reading a minute, watching memory, current and dropped packets.
- **Failure injection:** unplug the sensor, fill storage, corrupt the config sector, send malformed radio replies.
- **Exit:** all P1 tests green on the release candidate, 72-hour soak clean, no critical bug open.

## 11. Boundaries and hardware safety

- **Power:** mains voltage, large batteries and charging circuits are for qualified people with proper equipment. Say so and keep the plan to low-voltage work.
- **Lithium batteries:** a shorted or overcharged cell is a fire risk. Use a fuse and a current limit, and keep a fire-safe surface.
- **Hot and moving parts:** note them and plan for guards and cool-down time.
- **No destructive tests without agreement.** Erasing storage, bricking a board or burning a fuse needs the owner's clear yes first.
- **No compliance claims.** A test plan is not a certificate; say that certification belongs to a lab.
- **Keep data safe.** Device logs can contain personal data; say where logs go and how long they are kept.

## 12. Common mistakes

- Testing only on the host and calling it done.
- A matrix full of "works" with no pass criteria.
- No precondition, so a test passes only on the one board it was written on.
- Power-loss tests done last, or not at all.
- Forgetting the update path.
- A soak test nobody watches.
- No record of which firmware version produced a log.
- Treating one green run as proof for a flaky bug.
