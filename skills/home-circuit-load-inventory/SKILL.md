---
name: home-circuit-load-inventory
description: Builds a room-by-room inventory of household electrical loads and circuit notes so a licensed electrician can advise. Use when someone wants to list what runs where, note breaker labels, or prepare for a home electrical check. Inventory only - it gives no wiring instructions and does not replace local electrical code or a professional.
---

# Home circuit load inventory

## Purpose

Many homes have a breaker panel with vague labels ("kitchen",
"lights?") and appliances that have grown over the years. This
skill helps the user make a calm, room-by-room list of what is
plugged in, what is fixed, and what each breaker is believed to
control, so the list can be handed to a licensed electrician.

It is an inventory, not electrical work. It does not calculate
whether a circuit is safe to extend, and it gives no instructions
for wiring, replacing devices, or opening electrical equipment.

## Questions to ask first

- **Country and region**: electrical rules and terms differ by
  place, so ask where the home is, in general terms.
- **Panel type as labelled on the outside**: breaker panel,
  consumer unit, or fuse box, and any words printed on its door?
- **Rooms to cover**: the whole home, or only a kitchen and
  utility area?
- **Who will use the list**: the user, a licensed electrician,
  a landlord, or an insurer asking for a report?
- **Known problems already noticed**: breakers that trip often,
  buzzing, warmth, flickering, or scorch marks. Record these
  exactly as the user describes them.
- **Any recent work**: new appliances, an extension, or work by
  an electrician whose paperwork the user still has?

Do not ask the user to open a panel door if they are unsure, to
remove any cover, or to test anything with tools.

## Workflow

### 1. Walk room by room

For each room, list two kinds of load:

- **Fixed loads**: hard-wired lights, ceiling fans, wall heaters,
  extractor fans, smoke alarms wired in, and similar fittings.
- **Plugged-in loads**: kettles, toasters, washing machines,
  dryers, fridges, heaters, chargers and computers.

For each item note what is written on its own rating label if
the user can read it without moving or opening anything: watts,
amps, or volts. Copy the numbers exactly. If a label cannot be
seen safely, write "label not read".

### 2. Note socket use honestly

- Count socket outlets only as seen from outside the fitting.
- Note which outlets have several plugs in them.
- Note extension leads and multi-way adaptors in use, without
  judging them. An electrician can advise on safe use.
- Note any outlet that feels warm, buzzes, or looks damaged,
  in the user's words, and flag it for urgent professional
  attention in the summary.

Do not unplug and re-plug a room full of appliances just to
test a breaker. That experiment is covered by the separate
panel-labelling skill, with its own stop rules.

### 3. Record the panel from the outside

With the user standing safely in front of the closed panel:

- copy the panel's own printed title and any warning text;
- list breaker positions in order, with the label beside each
  one exactly as written, even if it looks wrong or blank;
- note breakers marked off, taped, or covered in dust, without
  touching them;
- note any smell, sound, warmth, or visible damage near the
  panel, and if present, finish the inventory there and advise
  the user to keep away and call a licensed electrician, or
  emergency services if there is fire, smoke or injury risk.

Never remove a panel cover, look behind a dead front, or touch
wires, terminals or bus bars. Photographing the closed panel
door and labels is enough.

### 4. Flag, do not fix

Build a short flag list for the electrician, using plain words:

- breakers that trip repeatedly;
- labels that are missing, duplicated or plainly wrong;
- rooms with no label at all;
- heavy appliances whose circuit is unknown, such as dryers,
  ovens, showers or electric heating;
- anything the user described as warm, buzzing, flickering or
  smelling unusual.

Use "unknown" and "to confirm" freely. An honest gap is more
useful than a confident guess.

### 5. Prepare the handover note

Summarise in a few lines: the home's general layout, any known
problems, recent electrical work with dates, and the questions
the user wants the electrician to answer, such as whether a
room can support a planned appliance.

Make clear that any decision about adding load, moving outlets
or changing protection belongs to the licensed electrician, who
works to the electrical code in force locally.

## Output format

```text
HOME CIRCUIT LOAD INVENTORY
Home (general area only):
Date of inventory:
Prepared for: licensed electrician / other named reader

1. PANEL AS SEEN FROM OUTSIDE
Panel title and warnings (copied):
Breaker list, in order:
  Position | Printed label | User's note

2. ROOM-BY-ROOM LOADS
Room:
  Fixed fittings seen:
  Plugged-in appliances (rating label copied where read):
  Sockets seen / adaptors in use:

3. FLAGGED ITEMS FOR AN ELECTRICIAN
Item | Room or breaker | As described by user

4. RECENT WORK AND PAPERWORK

5. QUESTIONS FOR THE ELECTRICIAN
```

## Boundaries and safety

- Inventory only. Give no do-it-yourself wiring instructions:
  no advice on joining, replacing or moving wires, sockets,
  breakers or fittings, and no steps for opening live panels.
- Refer load decisions, circuit changes and any repair to a
  licensed electrician working to the local electrical code.
  Codes and required qualifications differ by country and state;
  the user's local rules come first.
- If there is smoke, fire, sparking, a strong electrical smell,
  repeated tripping, or anyone injured, tell the user to keep
  away, avoid touching the panel if it seems unsafe, and contact
  emergency services or a licensed electrician promptly.
- Never advise switching a breaker on or off to "test" a damaged
  or suspect circuit. Leave that call to the professional.
- Keep the inventory to what is visible without tools, covers
  removed, or furniture moved in awkward ways.

## Worked example

Kitchen entries might read:

```text
Room: kitchen
  Fixed: ceiling light (2 bulbs), extractor hood
  Plugged in: fridge (label: 150 W), kettle (label: 2200 W),
    microwave (label not read), toaster
  Sockets: 6 seen; one double outlet has a 4-way adaptor with
    kettle, toaster and microwave plugged in
Flagged: adaptor load and unknown circuit - ask electrician
  whether the counter outlets are on one or two breakers.
```

The inventory records the arrangement. It does not say whether
the arrangement is acceptable; that is the electrician's call.

## Common mistakes

- Guessing a breaker label from habit instead of copying what
  is written.
- Adding up watts and declaring a circuit overloaded or safe.
  Totals without a professional's assessment can mislead.
- Opening a panel cover to "have a quick look inside".
- Testing breakers on a circuit with scorch marks or a burning
  smell.
- Forgetting fixed loads such as extractor fans and heaters.
- Presenting the list to a landlord or insurer as if it were a
  professional inspection report. It is not.

## Closing check

Confirm the panel was described only from outside, every room
in scope appears, unknown circuits are marked unknown, flags
use the user's own descriptions, and the handover note names
a licensed electrician as the decision-maker for any change.
