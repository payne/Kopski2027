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

* **AoE3** Chapter 2 (Bipolar Transistors): the common-emitter amplifier, biasing, emitter degeneration, the Ebers–Moll
  model and r_e. This is the heart of the chapter.
* **LAoE** Chapters 4 and 5 (Transistors I and II).
* All About Circuits: Common-emitter amplifier: https://www.allaboutcircuits.com/textbook/semiconductors/chpt-4/common-emitter-amplifier/
* All About Circuits: Biasing calculations: https://www.allaboutcircuits.com/textbook/semiconductors/chpt-4/biasing-calculations/
* 2N3904 datasheet: https://www.onsemi.com/pdf/datasheet/2n3903-d.pdf
* YouTube: W2AEW transistor biasing: https://www.youtube.com/results?search_query=w2aew+transistor+biasing
* YouTube: W2AEW common-emitter amplifier: https://www.youtube.com/results?search_query=w2aew+common+emitter+amplifier
