# Side Quest 9: The common-emitter amplifier

**Difficulty:** ★★★☆☆  **Time:** 2–3 hours  **Soldering:** none
**Kopski connection:** the preamp (two 2N3906s) and parts of Boards 2 and 4 are transistor stages that have to be
**biased** correctly. When you troubleshoot the analyzer, the first thing you'll do is measure DC voltages on the
transistors and compare them with what they should be. That's what this quest teaches.

[← Quest 8](../beginner_side_quest_8/README.md) · [All side quests](../beginner_side_quests.md) · [Quest 10 →](../beginner_side_quest_10/README.md)

## What you'll learn

* How to **bias** a transistor so it amplifies (the active region from Quest 6, on purpose this time)
* Predicting DC voltages on paper, then checking them with a meter. This is the most useful troubleshooting skill there is.
* Voltage gain ≈ −R_C / R_E, and what an emitter bypass capacitor does
* Why a well-designed stage doesn't care about β

## Parts list

| Qty | Part | Source | Notes |
|---|---|---|---|
| 2 | 2N3904 NPN | Kopski list, Jameco **38359** | Two, to swap and compare |
| 1 | 100 kΩ | Resistor kit | R1 (bias divider, top) |
| 1 | 15 kΩ | Resistor kit | R2 (bias divider, bottom) |
| 1 | 5.6 kΩ | Resistor kit | R_C |
| 1 | 1 kΩ | Resistor kit | R_E |
| 2 | 0.1 µF ceramic | Kopski list, Jameco **15270** | Input and output coupling |
| 1 | 100 µF electrolytic | **Buy** (assortment) | Emitter bypass, Part C |
| 1 | 100 kΩ and 1 kΩ | Resistor kit | Input attenuator (÷100) |
| — | Quest 8 tone oscillator (signal source), piezo, 12 V supply, breadboard, meter | | |

## Design (worked on paper first)

Supply 12 V. Aim for about 1 mA of collector current, with the collector sitting near the middle of the supply.

![Schematic for Quest 9: The common-emitter amplifier](schematic.svg)

*Drawn with [schemdraw](https://schemdraw.readthedocs.io/) from [schematic.py](schematic.py). The text diagram below shows the same circuit.*

```
             +12 V ──────┬───────────────┐
                         │               │
                      R1 100 kΩ       R_C 5.6 kΩ
                         │               ├──── 0.1 µF ──── OUT
   IN ── 0.1 µF ─────────┼──── B         C
                         │      2N3904
                      R2 15 kΩ          E
                         │               │
                         │           R_E 1 kΩ   (Part C: 100 µF across R_E, + at the emitter)
                         │               │
              0 V ───────┴───────────────┘
```

| Quantity | How to calculate | Predicted |
|---|---|---|
| V_B | 12 × 15 / (100 + 15) | 1.57 V |
| V_E | V_B − 0.65 | 0.92 V |
| I_E ≈ I_C | V_E / R_E | 0.92 mA |
| V_C | 12 − I_C × R_C | 6.8 V |
| Gain (no bypass) | − R_C / R_E | about −5.6 |

The divider current (about 0.1 mA) is ten times bigger than the base current (about 0.005 mA), so the base voltage
hardly depends on β. That's the trick that makes the stage insensitive to which 2N3904 you use.

## Simulate it

<!-- BEGIN generated:falstad -->
**[▶ Open this circuit in the Falstad simulator](https://www.falstad.com/circuit/circuitjs.html?cct=%24%201%205e-06%2010.2%2050%2012%2050%205e-11%0AR%20128%2032%20128%2016%200%200%2040%2012%200%200%200.5%0Ar%20128%2032%20128%20144%200%20100000%0Ar%20128%20144%20128%20256%200%2015000%0Ag%20128%20256%20128%20272%200%200%0AR%20224%2032%20224%2016%200%200%2040%2012%200%200%200.5%0Ar%20224%2032%20224%20128%200%205600%0At%20176%20144%20224%20144%200%201%200%200%20200%20default%0Aw%20128%20144%20176%20144%200%0Ar%20224%20160%20224%20256%200%201000%0Ag%20224%20256%20224%20272%200%200%0Aw%20224%20160%20288%20160%200%0As%20288%20160%20288%20208%200%201%20false%0Ac%20288%20208%20288%20256%200%200.0001%200%200.001%0Ag%20288%20256%20288%20272%200%200%0Av%2032%20256%2032%20144%200%201%201000%200.02%200%200%200.5%0Ag%2032%20256%2032%20272%200%200%0Ac%2032%20144%2096%20144%200%201e-07%200%200.001%0Aw%2096%20144%20128%20144%200%0Aw%20224%20128%20352%20128%200%0Ac%20352%20128%20416%20128%200%201e-07%200%200.001%0Ar%20416%20128%20416%20256%200%20100000%0Ag%20416%20256%20416%20272%200%200%0A)** (runs in your web browser, nothing to install).

The input is a 20 mV, 1 kHz sine wave standing in for Quest 8's tone. Right-click the input source and the 100 kΩ load and choose **View in New Scope** to compare them. The gain is about R_C / R_E ≈ 5.6. Close the switch (Part C) and the gain jumps, to well over 100.

If the link doesn't open, go to https://www.falstad.com/circuit/circuitjs.html, choose **File → Import From Text**, and paste the contents of [falstad.txt](falstad.txt).
<!-- END generated:falstad -->

## Breadboard layout

<!-- BEGIN generated:breadboard -->
![Breadboard layout for Quest 9: common-emitter amplifier](breadboard.svg)

*Fritzing-style layout drawn from [breadboard.py](breadboard.py). A script checked it against the circuit: every lead lands on the right net. To make it in Fritzing, see [How to use these drawings](../beginner_side_quests.md#how-to-use-the-schematics-simulations-and-breadboard-drawings).*

<details><summary>Placement table (part by part)</summary>

| Part | Value / type | Holes |
|---|---|---|
| Q1 | 2N3904 | E → c10, B → c11, C → c12 |
| R1 | 100 kΩ | lead 1 → T+8, lead 2 → a11 |
| RC | 5.6 kΩ | lead 1 → T+15, lead 2 → a12 |
| R2 | 15 kΩ | lead 1 → e11, lead 2 → g11 |
| RE | 1 kΩ | lead 1 → e10, lead 2 → g10 |
| CE | 100 µF (Part C) | + lead → d10, − lead → h8 |
| CIN | 0.1 µF | lead 1 → b6, lead 2 → b11 |
| COUT | 0.1 µF | lead 1 → b12, lead 2 → b17 |
| wire | black jumper | j11 ↔ B-11 |
| wire | black jumper | j10 ↔ B-10 |
| wire | black jumper | j8 ↔ B-8 |
| SUP+ | +12 V | T+1 |
| SUP- | 0 V | B-1 |
| IN | IN (from Quest 8 tone) | a6 |
| OUT | OUT (meter / scope / piezo) | a17 |

</details>
<!-- END generated:breadboard -->

## Instructions

### Part A: DC operating point

1. Build the circuit with no input signal. Measure V_B, V_E and V_C to 0 V. Compare with the table.
2. Swap in the second 2N3904. The voltages should barely change (compare with Quest 6, where β mattered a lot).

### Part B: AC gain

3. Make a ÷100 attenuator for the tone from Quest 8: tone output (pin 4) → 100 kΩ → node → 1 kΩ → 0 V.
   The node now has a small (about 0.1 V) copy of the tone. Connect the node to IN.
   The oscillator and the amplifier must share the same 0 V.
4. Set the meter to **AC volts**. Measure at the attenuator node (input) and at OUT. Gain = V_out / V_in.
   (A cheap meter's AC range is only accurate for sine waves near 50–60 Hz. The *ratio* is still meaningful at 1 kHz.)
5. Listen: touch the piezo between OUT and 0 V, then between IN and 0 V. Which is louder?

### Part C: emitter bypass

6. Put the 100 µF capacitor across R_E (+ lead at the emitter). The DC voltages don't change, but the AC gain jumps
   to around 100 or more, limited by the transistor itself (AoE's r_e = 25 mV / I_C ≈ 27 Ω).
7. The output now clips (it's flattened at the top and bottom). Make the attenuator ÷1000 (100 kΩ / 100 Ω) to bring it back.

## Record your results

| | Predicted | Transistor #1 | Transistor #2 |
|---|---|---|---|
| V_B | 1.57 V | | |
| V_E | 0.92 V | | |
| V_C | 6.8 V | | |
| I_C = (12 − V_C)/5.6 kΩ | 0.92 mA | | |
| AC gain, no bypass | 5.6 | | |
| AC gain, with bypass | ~100+ | | |

## Troubleshooting

* V_C near 12 V: transistor off (V_B wrong, or the transistor's E and C are swapped).
* V_C near 1 V: transistor saturated (R1 and R2 swapped?).
* No AC output: coupling capacitors in the wrong row, or the oscillator's 0 V isn't connected to the amplifier's 0 V.

## Going further

* The Kopski preamp uses PNP transistors (2N3906). Redesign this stage "upside down" for a 2N3906 and build it.
* Add a 1 kΩ trimmer in series with the 100 µF to set any gain between 5.6 and 100+.

## References

* [**AoE3**](../bibliography.md#aoe3) Chapter 2 (Bipolar Transistors): the common-emitter amplifier, biasing, emitter degeneration, the Ebers–Moll
  model and r_e. This is the heart of the chapter.
* [**LAoE**](../bibliography.md#laoe) Chapters 4 and 5 (Transistors I and II).
* [All About Circuits](../bibliography.md#all-about-circuits-textbook): Common-emitter amplifier: https://www.allaboutcircuits.com/textbook/semiconductors/chpt-4/common-emitter-amplifier/
* [All About Circuits](../bibliography.md#all-about-circuits-textbook): Biasing calculations: https://www.allaboutcircuits.com/textbook/semiconductors/chpt-4/biasing-calculations/
* [2N3904 datasheet](../bibliography.md#2n3904): https://www.onsemi.com/pdf/datasheet/2n3903-d.pdf
* YouTube: [W2AEW](../bibliography.md#w2aew) transistor biasing: https://www.youtube.com/results?search_query=w2aew+transistor+biasing
* YouTube: [W2AEW](../bibliography.md#w2aew) common-emitter amplifier: https://www.youtube.com/results?search_query=w2aew+common+emitter+amplifier
