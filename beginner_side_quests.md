# Beginner side quests: small projects built from the Kopski parts

The Kopski analyzer is a big build. These **side quests** are small, separate projects that use the same parts
(SA602AN, 78L05, 2N3904/2N3906, 1N4148, CD40106, CD4069UB, the 10 MHz oscillator can, trimmers and so on).
Each one teaches one idea you will need when you build the real boards. Do them in order: each quest uses
skills, and sometimes circuits, from the ones before it.

Each folder has a `README.md` with a parts list (Jameco numbers from [jameco_parts.md](jameco_parts.md) where
the part is on that list, plus anything extra to buy), step-by-step instructions, a table to record your
measurements, and references: *The Art of Electronics*, YouTube, and well-respected websites.

| # | Folder | Project | New idea | Kopski board it prepares you for |
|---|---|---|---|---|
| 1 | [beginner_side_quest_1](beginner_side_quest_1/README.md) | First light: LED, resistor, battery, multimeter | Ohm's law, using a breadboard and a meter | All |
| 2 | [beginner_side_quest_2](beginner_side_quest_2/README.md) | Voltage dividers and trimmer pots | Dividers, loading, trimmers | All (there are 19 trimmers in the analyzer) |
| 3 | [beginner_side_quest_3](beginner_side_quest_3/README.md) | Diodes: one-way valves | Diode drop, polarity protection, the log law | Board 1, Board 4 (log amp) |
| 4 | [beginner_side_quest_4](beginner_side_quest_4/README.md) | Build a 5 V bench supply (78L05) | **First soldering**, regulators | Board 1 (power) |
| 5 | [beginner_side_quest_5](beginner_side_quest_5/README.md) | Capacitors and RC timing | Time constants, reading capacitor codes | All |
| 6 | [beginner_side_quest_6](beginner_side_quest_6/README.md) | The transistor as a switch | NPN/PNP switching, measuring hFE, touch switch | Boards 1, 2, 4 |
| 7 | [beginner_side_quest_7](beginner_side_quest_7/README.md) | Blinky: two-transistor multivibrator | Positive feedback, oscillation | Board 1 (DC/DC converter oscillates) |
| 8 | [beginner_side_quest_8](beginner_side_quest_8/README.md) | Schmitt-trigger oscillators (CD40106) | Hysteresis, CMOS ICs, unused inputs | Board 1 (74C14) |
| 9 | [beginner_side_quest_9](beginner_side_quest_9/README.md) | Common-emitter amplifier | Biasing, gain | Board 2, Board 4, preamp |
| 10 | [beginner_side_quest_10](beginner_side_quest_10/README.md) | Ramp generator: a mini sweep circuit | Current sources, sawtooth waves | **Board 2 (sweep generator)** |
| 11 | [beginner_side_quest_11](beginner_side_quest_11/README.md) | LM386 audio amplifier | IC amplifiers; becomes the audio stage for quests 16–17 | Listening tool |
| 12 | [beginner_side_quest_12](beginner_side_quest_12/README.md) | CMOS inverters and an AM-band "transmitter" (CD4069UB) | Logic, RC oscillators, radio carriers | Board 2, Board 4 (74C04) |
| 13 | [beginner_side_quest_13](beginner_side_quest_13/README.md) | Crystal oscillator (CD4069UB + 3.58 MHz crystal) | Crystals, harmonics, hearing RF | RF module (oscillators) |
| 14 | [beginner_side_quest_14](beginner_side_quest_14/README.md) | 10 MHz marker / comb generator and WWV | Harmonics, zero-beat, frequency error | **Comb generator (calibrator)** |
| 15 | [beginner_side_quest_15](beginner_side_quest_15/README.md) | SA602AN mixer lab | Mixing: sum and difference frequencies | **Board 3 (RF module, two SA602s)** |
| 16 | [beginner_side_quest_16](beginner_side_quest_16/README.md) | Hear the atomic clock: WWV receiver (SA602AN + LM386) | Direct-conversion receiver | Board 3 |
| 17 | [beginner_side_quest_17](beginner_side_quest_17/README.md) | 40 m QRP CW receiver (SA602AN crystal VXO) | Internal SA602 oscillator, tuned input | Board 3, and HBQRP club life |

Quests 1–11 can be done before the first Kopski meeting gets to boards. Quests 12–17 are radio-frequency projects
and line up with the RF module (Board 3) later in the year.

## Buy once, use for every quest

Put these on your first order. Quest 1 explains each of them.

| Item | Why | Where |
|---|---|---|
| Solderless breadboard, 830 tie-point, with power rails | Every quest is tried on a breadboard first | Jameco, Digi-Key, Mouser, Adafruit, SparkFun, Amazon |
| Jumper-wire kit (pre-cut, solid 22 AWG) | Neat breadboard wiring. Jameco #2295023 hookup wire (on the Kopski list) works too. | Same |
| Digital multimeter with **capacitance** and **frequency (Hz)** ranges | Every quest. A frequency range that reaches 10 MHz is a bonus. | Same, or a hardware store. About $25–60. |
| Electrolytic capacitor assortment (1 µF to 1000 µF, 25 V or more) | Quests 5, 7, 10, 11, 16, 17 | Same |
| Ceramic capacitor assortment (10 pF to 0.1 µF) | Quests 12–17 | Same |
| A 9 V battery and a snap (Jameco #109154) | Quests 11, 16, 17 | Jameco or any store |
| An **RTL-SDR Blog V4** USB radio and the free SDR++ program | Quests 13–17: lets you *see* RF signals on your laptop, like a mini spectrum analyzer | https://www.rtl-sdr.com/v4/ |

## Spares so the analyzer isn't short

The side quests use real Kopski parts. Many Jameco parts come in packs of 10, so you already have spares of most
small parts (2N3906, 1N4148, LEDs, 0.1 µF, 470 pF, 4.7 µF). **Add these to your order** so your analyzer
kit stays complete:

| Add | Jameco # | Why |
|---|---|---|
| 10 more 2N3904 | 38359 | The analyzer uses all 10 of the first pack |
| 10 more 1N4148 | 36038 | The analyzer uses 8 of the first 10 |
| 2 more SA602AN | 1367795 | Quests 15–17, and a spare if you damage one |
| 1 more CD40106BE, 2 more CD4069UBE | 893179, 894761 | Quests 8, 10, 12, 13 |
| 2 more 78L05 | 51182 | Quests 4, 14–17 |
| 1 more 10 MHz oscillator can | 27887 | Quests 14–16 (only 32 in stock: order early) |
| 2 more 10 kΩ trimmers, 1 more 100 kΩ trimmer | 182837, 254036 | Quests 2, 8, 9, 11, 12 |
| 1 more 3.5–13 pF trimmer cap | 134818 | Quest 17 |
| Perfboard, small (BusBoard SB400) | 2125051 | Quests 4, 11 and the receivers |

## How to use the schematics, simulations and breadboard drawings

Most quests now have up to three pictures of the same circuit, as well as the original text diagram:

| Quest | Schematic | Simulation (Falstad) | Breadboard drawing |
|---|---|---|---|
| 1, 2, 5, 6, 7, 8, 9, 10 | ✓ | ✓ | ✓ |
| 4, 11, 13, 15, 16 | ✓ | — | ✓ |
| 17 | ✓ | — | — |
| 3, 12, 14 | — (no circuit diagram yet) | — | — |

**Schematic** (`schematic.svg`). A proper circuit diagram, drawn from `schematic.py` with the free
[schemdraw](https://schemdraw.readthedocs.io/) library. The text diagram under it shows the same circuit, for reading
in a terminal. AoE's appendix on drawing schematics explains the conventions: lines that cross without a dot are
**not** connected.

**Simulation** ("Simulate it" section). One click opens the circuit in Paul Falstad's free
[CircuitJS simulator](https://www.falstad.com/circuit/circuitjs.html), which runs in a web browser. Moving dots show current; hover over
any part to read its voltage and current; click a switch to flip it; right-click a part and choose **View in New Scope**
to graph it. The same circuit is saved as `falstad.txt`, which you can paste in with **File → Import From Text** if a link ever stops
working. The simulator's parts are idealized, and it has no 78L05, LM386, SA602 or crystal-oscillator models that behave
like the real ones, so quests 4, 11, 13 and 15–17 have no simulation. Build those for real.

**Breadboard drawing** (`breadboard.svg`). Shows where every lead goes. Columns are numbered; rows a–e (top half) and
f–j (bottom half); in each half, the five holes of one column are connected. The **+** and **−** rails run the
length of the board. Parts are labelled with short names (R1, C2, Q1...) and listed with their values under the
drawing; resistors show their real colour bands. The `<details>` table under each drawing lists every part, hole by hole.

Every breadboard drawing is checked by a script: `breadboard.py` holds both the layout and the intended circuit (a
"netlist"), and the script confirms every lead lands on the right connection before it draws the picture. A misplaced
lead fails the check. Even so, compare it with the schematic as you build, because that's the skill you're learning.
Your breadboard may number its rows or columns from the other end; only the connections matter.

Quest 17 has no breadboard drawing: its toroid and crystal VXO are better built "ugly style" on copper-clad board, as
the quest explains.

### Building the layouts in Fritzing

[Fritzing](https://fritzing.org) is the breadboard/schematic/PCB program Ed and Jim use. (The Fritzing project asks for
a small contribution to download it; some Linux distributions package it.) To turn a drawing into a Fritzing file:

1. **File → New**, then open the **Breadboard** view. A breadboard is already there; use the "half+" size for most
   quests and the full size for Quest 16.
2. Drag in each part from the **Core** parts bin (search by name, e.g. "resistor", "LED", "electrolytic", "NPN",
   "IC"). In the **Inspector**, set the value: resistance, capacitance, transistor type, or for an IC the pin count and
   chip label ("CD40106", "SA602AN", and so on).
3. Push each lead into the hole listed in the placement table. A hole turns green when it connects.
4. Drag from a hole to draw each jumper wire; right-click a wire to set its colour to match the drawing.
5. Open the **Schematic** view. Fritzing has drawn "ratsnest" lines from your breadboard connections. Tidy them up and
   compare them with `schematic.svg`: it's a second check.
6. Save the `.fzz` file in the quest's folder so the club can share it.

### Changing a drawing

Edit `schematic.py`, `breadboard.py` or `falstad.py` in the quest folder, then rebuild everything from the repo root:

```
uv run --no-project --with schemdraw python tools/make_side_quest_figures.py
```

The script rewrites the SVG files and the generated parts of each README, and stops with a message if a breadboard
layout doesn't match its netlist. The shared code is in `tools/sqlib.py` (breadboard drawings and Falstad links) and
`tools/sa602.py` (the SA602 symbol).

## Safety, once, for all quests

* Everything here runs on batteries at 12 V or less. That can't shock you, but a shorted AA pack can make a wire
  hot enough to burn. **Never connect the battery leads to each other**, and never measure *current* (meter in
  the mA/A jack) straight across a battery.
* Wear safety glasses when soldering and when clipping leads (they fly).
* Solder fumes are mostly flux smoke: use a fan, and wash your hands after handling solder (it may contain lead).
* Electrolytic and tantalum capacitors have a + and − lead. Put them in backwards and they can pop.
* The radio quests (12–17) make tiny signals. Keep antennas short where the quest says so. Receiving needs no
  licence; *transmitting* on ham bands does (see https://www.arrl.org/getting-licensed).

## The core references (used in every quest)

* [**AoE3**](bibliography.md#aoe3): Horowitz and Hill, *The Art of Electronics*, 3rd ed. (2015). https://artofelectronics.net/
  Chapter 1 (Foundations), 2 (Bipolar Transistors), 7 (Oscillators and Timers), 9 (Voltage Regulation),
  10 and 12 (Digital Logic, Logic Interfacing).
* [**LAoE**](bibliography.md#laoe): Hayes and Horowitz, *Learning the Art of Electronics: A Hands-On Lab Course* (2016).
  https://learningtheartofelectronics.com/ This is the lab-book companion to AoE and is written for beginners.
  Its first five chapters (DC circuits, RC circuits, diodes, transistors I and II) match quests 1–10.
* [**All About Circuits** free textbook](bibliography.md#all-about-circuits-textbook) (Kuphaldt, *Lessons in Electric Circuits*): https://www.allaboutcircuits.com/textbook/
* [**SparkFun tutorials**](bibliography.md#sparkfun-tutorials): https://learn.sparkfun.com/tutorials (beginner-friendly)
* [**ARRL Handbook**](bibliography.md#arrl-handbook) and [**Experimental Methods in RF Design**](bibliography.md#experimental-methods-in-rf-design) (EMRFD, Hayward, Campbell and Larkin):
  https://www.arrl.org/arrl-handbook-reference, https://www.arrl.org/shop/Experimental-Methods-in-RF-Design/
* YouTube: Alan Wolke [W2AEW](bibliography.md#w2aew) (https://www.youtube.com/@w2aew), [EEVblog](bibliography.md#eevblog) (https://www.youtube.com/@EEVblog),
  [Afrotechmods](bibliography.md#afrotechmods) (https://www.youtube.com/@Afrotechmods), [GreatScott!](bibliography.md#greatscott) (https://www.youtube.com/@greatscottlab),
  [Charlie Morris ZL2CTM](bibliography.md#charlie-morris-zl2ctm) (https://www.youtube.com/@CharlieMorrisZL2CTM)

Links were checked on 2026-12-12. YouTube links are channel pages or YouTube searches, which last longer than
links to single videos.
