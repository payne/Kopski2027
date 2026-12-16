# Side Quest 7: Blinky, the two-transistor astable multivibrator

**Difficulty:** ★★☆☆☆  **Time:** 1–2 hours (plus optional soldering)  **Soldering:** optional
**Kopski connection:** the DC/DC converter on Board 1 starts with an oscillator. Every oscillator, from this
blinker to the 145–245 MHz sweeping LO in the RF module, works on the same idea: **positive feedback** plus a
time constant.

[← Quest 6](../beginner_side_quest_6/README.md) · [All side quests](../beginner_side_quests.md) · [Quest 8 →](../beginner_side_quest_8/README.md)

## What you'll learn

* How two transistor switches (Quest 6) and two RC timers (Quest 5) make an oscillator
* How to predict the blink rate: each half lasts about **0.69 × R × C**
* Why the supply voltage matters (reverse base–emitter breakdown)

## Parts list

| Qty | Part | Source | Notes |
|---|---|---|---|
| 2 | 2N3904 NPN | Kopski list, Jameco **38359** | |
| 2 | Red LED | Kopski list, Jameco **333973** | |
| 2 | 330 Ω | Resistor kit | Collector resistors |
| 2 | 47 kΩ | Resistor kit | Base resistors |
| 2 | 10 µF electrolytic, 16 V or more | **Buy** (electrolytic assortment) | |
| 2 | 4.7 µF electrolytic | Kopski list, Jameco **31000** | For a faster blink |
| — | 5 V supply (Quest 4), breadboard, meter | | |

## Circuit

The circuit is two copies of one "half", cross-connected. Here is one half:

![Schematic for Quest 7: Blinky, the two-transistor astable multivibrator](schematic.svg)

*Drawn with [schemdraw](https://schemdraw.readthedocs.io/) from [schematic.py](schematic.py). The text diagram below shows the same circuit.*

```
  +5 V ── 330 Ω ── LED1 ──┬── Q1 collector            +5 V ── 47 kΩ (R2) ──┬── Q2 base
        (long lead to R)  │                                                │
                          └──(+) C1 10 µF (−)──────────────────────────────┘
  Q1 emitter ── 0 V
```

The other half is the mirror image: Q2's collector drives C2, and C2's − lead goes to **Q1's** base.

Every connection, as a checklist:

| From | To |
|---|---|
| +5 V | 330 Ω → LED1 (long lead to the resistor) → **Q1 collector** |
| +5 V | 330 Ω → LED2 → **Q2 collector** |
| +5 V | 47 kΩ (R2) → **Q2 base** |
| +5 V | 47 kΩ (R3) → **Q1 base** |
| Q1 collector | C1 **+** lead; C1 **−** lead → **Q2 base** |
| Q2 collector | C2 **+** lead; C2 **−** lead → **Q1 base** |
| Both emitters | 0 V |

## How it works

When Q1 switches on, its collector drops to 0 V. C1 passes that sudden drop to Q2's base, pulling it below 0 V,
so Q2 turns off. C1 then charges through R2 until Q2's base reaches 0.65 V, Q2 turns on, and the same thing
happens the other way round. Each half-cycle lasts about 0.69 × R × C = 0.69 × 47 kΩ × 10 µF ≈ 0.32 s.

**Why 5 V and not 12 V?** When a collector drops, the other transistor's base is pulled almost a full supply voltage
below 0 V. The 2N3904's base–emitter junction is only rated for 6 V in reverse. At 12 V it would break down
(it usually still works, but it slowly degrades the transistor and changes the timing). AoE discusses this.

## Simulate it

<!-- BEGIN generated:falstad -->
**[▶ Open this circuit in the Falstad simulator](https://www.falstad.com/circuit/circuitjs.html?cct=%24%201%200.0001%2010.2%2050%205%2050%205e-11%0At%2096%20192%20144%20192%200%201%200%200%20200%20default%0At%20384%20192%20336%20192%200%201%200%200%20200%20default%0Ag%20144%20208%20144%20224%200%200%0Ag%20336%20208%20336%20224%200%200%0AR%20144%2032%20144%2016%200%200%2040%205%200%200%200.5%0Ar%20144%2032%20144%20112%200%20330%0A162%20144%20112%20144%20176%202%20default-led%201%200%200%200.01%0AR%20336%2032%20336%2016%200%200%2040%205%200%200%200.5%0Ar%20336%2032%20336%20112%200%20330%0A162%20336%20112%20336%20176%202%20default-led%201%200%200%200.01%0AR%2064%2032%2064%2016%200%200%2040%205%200%200%200.5%0Ar%2064%2032%2064%20192%200%2047000%0Aw%2064%20192%2096%20192%200%0AR%20416%2032%20416%2016%200%200%2040%205%200%200%200.5%0Ar%20416%2032%20416%20192%200%2047000%0Aw%20416%20192%20384%20192%200%0Aw%20144%20176%20192%20176%200%0Aw%20192%20176%20192%20256%200%0Ac%20192%20256%20288%20256%200%201e-05%201%200.001%0Aw%20288%20256%20384%20256%200%0Aw%20384%20256%20384%20192%200%0Aw%20336%20176%20256%20176%200%0Aw%20256%20176%20256%20320%200%0Ac%20256%20320%20160%20320%200%201e-05%200%200.001%0Aw%20160%20320%2064%20320%200%0Aw%2064%20320%2064%20192%200%0A)** (runs in your web browser, nothing to install).

The LEDs take turns, about 0.3 s each. Hover over a transistor's base during the 'off' half: it goes several volts **below** 0 V. That's why the quest runs at 5 V, not 12 V.

If the link doesn't open, go to https://www.falstad.com/circuit/circuitjs.html, choose **File → Import From Text**, and paste the contents of [falstad.txt](falstad.txt).
<!-- END generated:falstad -->

## Breadboard layout

<!-- BEGIN generated:breadboard -->
![Breadboard layout for Quest 7: two-transistor blinker](breadboard.svg)

*Fritzing-style layout drawn from [breadboard.py](breadboard.py). A script checked it against the circuit: every lead lands on the right net. To make it in Fritzing, see [How to use these drawings](../beginner_side_quests.md#how-to-use-the-schematics-simulations-and-breadboard-drawings).*

<details><summary>Placement table (part by part)</summary>

| Part | Value / type | Holes |
|---|---|---|
| Q1 | 2N3904 | E → f5, B → f6, C → f7 |
| Q2 | 2N3904 | E → f14, B → f15, C → f16 |
| C1 | 10 µF | + lead → g7, − lead → g15 |
| C2 | 10 µF | + lead → h16, − lead → h6 |
| R3 | 47 kΩ | lead 1 → i6, lead 2 → i3 |
| R2 | 47 kΩ | lead 1 → i15, lead 2 → i12 |
| LED1 | red LED | anode (+; on an LED, the long lead) → i9, cathode (−, band/flat side) → i7 |
| R1 | 330 Ω | lead 1 → B+9, lead 2 → j9 |
| LED2 | red LED | anode (+; on an LED, the long lead) → i18, cathode (−, band/flat side) → i16 |
| R4 | 330 Ω | lead 1 → B+18, lead 2 → j18 |
| wire | black jumper | j5 ↔ B-5 |
| wire | black jumper | j14 ↔ B-14 |
| wire | red jumper | j3 ↔ B+3 |
| wire | red jumper | j12 ↔ B+12 |
| SUP+ | +5 V from Quest 4 | B+1 |
| SUP- | 0 V | B-1 |

</details>
<!-- END generated:breadboard -->

## Instructions

1. Build the circuit on the breadboard, carefully following the connection table.
2. Power up. The LEDs should alternate about 1.5 times per second.
3. Count blinks for 30 seconds and work out the period. Compare with 2 × 0.69 × R × C.
4. Measure (meter on DC V) the voltage on each base. It jumps around, but you may see it go **negative**.
5. Replace both 10 µF with 4.7 µF. Predict, then measure the new rate.
6. Make it unequal: 10 µF for C1 and 4.7 µF for C2. One LED stays on longer (a different **duty cycle**).
7. Optional: solder it onto perfboard. Your first soldered circuit that *does* something.

## Record your results

| C1 | C2 | Predicted period (s) | Blinks in 30 s | Measured period (s) |
|---|---|---|---|---|
| 10 µF | 10 µF | 0.65 | | |
| 4.7 µF | 4.7 µF | | | |
| 10 µF | 4.7 µF | | | |

## Troubleshooting

* Both LEDs on, no blinking: a capacitor is in backwards or misplaced (check the table). Some circuits need a tiny
  nudge to start: briefly touch one base to 0 V.
* One LED never lights: that LED is backwards.

## Going further

* Replace one 47 kΩ base resistor with a 47 kΩ resistor in series with a 100 kΩ trimmer (Jameco **254036**) to adjust the rate.
* Make it fast (0.01 µF and 10 kΩ, a few kHz) and listen with the piezo from Quest 8 between one collector and 0 V.

## References

* [**AoE3**](../bibliography.md#aoe3) Chapter 2 (transistor switches; reverse base–emitter breakdown) and Chapter 7 (Oscillators and Timers:
  relaxation oscillators).
* [**LAoE**](../bibliography.md#laoe) Chapters 4 and 5 (Transistors I and II).
* [All About Circuits](../bibliography.md#all-about-circuits-textbook): Oscillator circuits: https://www.allaboutcircuits.com/textbook/semiconductors/chpt-9/oscillator-circuits/
* [SparkFun](../bibliography.md#sparkfun-tutorials): Transistors (has an astable example in the applications section): https://learn.sparkfun.com/tutorials/transistors
* YouTube: [Afrotechmods](../bibliography.md#afrotechmods) / GreatScott! astable multivibrator:
  https://www.youtube.com/results?search_query=astable+multivibrator+two+transistors+explained
* YouTube: [W2AEW](../bibliography.md#w2aew) on positive feedback and oscillators: https://www.youtube.com/results?search_query=w2aew+oscillator+basics
