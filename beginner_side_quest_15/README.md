# Side Quest 15: SA602AN mixer lab (sum and difference frequencies)

**Difficulty:** ★★★☆☆  **Time:** 2–3 hours  **Soldering:** optional
**Kopski connection:** this is the heart of **Board 3, the RF module**, which has **two SA602s**. A swept spectrum
analyzer works by *mixing*: the input signal is mixed with a swept oscillator, and only the mixing product that lands
on a fixed frequency gets through. In this quest you'll mix two signals you made yourself and see the new frequencies
appear on your SDR.

[← Quest 14](../beginner_side_quest_14/README.md) · [All side quests](../beginner_side_quests.md) · [Quest 16 →](../beginner_side_quest_16/README.md)

## What you'll learn

* What a **mixer** does: from inputs at f₁ and f₂ it makes **f₁ + f₂** and **|f₁ − f₂|**
* How to wire an SA602 (NE602): RF input, local-oscillator (LO) input, output
* Injecting an external LO at the right level

## Parts list

| Qty | Part | Source | Notes |
|---|---|---|---|
| 1 | SA602AN mixer/oscillator, DIP-8 | Kopski list, Jameco **1367795** | **Buy 2 extra** for Quests 15–17 |
| 1 | 8-pin DIP socket | **Buy** | Protects the SA602 from soldering heat if you make it permanent |
| 1 | 10 MHz module from Quest 14 | | The LO |
| 1 | 3.58 MHz crystal oscillator from Quest 13 | | The "RF" signal |
| 3 | 0.001 µF ceramic | Kopski list, Jameco **15190** | Coupling |
| 2 | 0.1 µF ceramic | Kopski list, Jameco **15270** | Bypass |
| assorted | 68 Ω, 100 Ω, 1 kΩ, 4.7 kΩ | Resistor kit | Attenuators |
| — | 5 V supply (Quest 4), RTL-SDR (Quest 13), breadboard | | |

## Background

* **SA602AN pinout** (DIP-8, notch up): 1 IN_A, 2 IN_B, 3 GND, 4 OUT_A, 5 OUT_B, 6 OSC base (LO input),
  7 OSC emitter, 8 VCC (4.5–8 V).
* The inputs and outputs each have about **1.5 kΩ** of internal resistance. Don't feed DC into the inputs: always use
  a coupling capacitor.
* The datasheet says an external LO must be **at least 200 mV peak-to-peak**, fed into pin 6 through a DC-blocking
  capacitor. Our 10 MHz can puts out 5 V, so we divide it down to about 0.3 V.
* The SA602 is a **double-balanced** (Gilbert-cell) mixer: ideally the output has only the sum and difference, with the
  original inputs largely cancelled. Real ones leak a little.

## Circuit

![Schematic for Quest 15: SA602AN mixer lab (sum and difference frequencies)](schematic.svg)

*Drawn with [schemdraw](https://schemdraw.readthedocs.io/) from [schematic.py](schematic.py). The text diagram below shows the same circuit.*

```
                                   +5 V
                                    │
                         0.1 µF ── pin 8 (VCC)
  3.58 MHz osc ── 4.7 kΩ ──┬── 0.001 µF ── pin 1 (IN_A)          pin 4 (OUT_A) ── 0.001 µF ── 30 cm wire "antenna"
  (Quest 13, pin 4)       100 Ω                                  pin 5 (OUT_B): leave open
                           │           0.1 µF ── pin 2 (IN_B)
                          0 V            │
                                        0 V
  10 MHz can ── 1 kΩ ──┬── 0.001 µF ── pin 6 (OSC_B, LO input)
  (Quest 14, pin 8)   68 Ω                       pin 7 (OSC_E): leave open
                       │
                      0 V                        pin 3 (GND) ── 0 V
```

* **RF divider:** 4.7 kΩ / 100 Ω takes the 5 V square wave down to about 0.1 V peak-to-peak.
* **LO divider:** 1 kΩ / 68 Ω gives about 0.32 V peak-to-peak, above the datasheet's 200 mV minimum.
* All three circuits (3.58 MHz oscillator, 10 MHz can, SA602) share one 5 V supply and one 0 V.

## Breadboard layout

<!-- BEGIN generated:breadboard -->
![Breadboard layout for Quest 15: SA602AN mixer lab](breadboard.svg)

*Fritzing-style layout drawn from [breadboard.py](breadboard.py). A script checked it against the circuit: every lead lands on the right net. To make it in Fritzing, see [How to use these drawings](../beginner_side_quests.md#how-to-use-the-schematics-simulations-and-breadboard-drawings).*

<details><summary>Placement table (part by part)</summary>

| Part | Value / type | Holes |
|---|---|---|
| U1 | SA602AN | pin 1 at f10, notch to the left (pins 5–8 along row e) |
| CB | 0.1 µF | lead 1 → T+9, lead 2 → T-9 |
| C2 | 0.1 µF | lead 1 → j11, lead 2 → B-11 |
| RA1 | 4.7 kΩ | lead 1 → h2, lead 2 → h6 |
| RA2 | 100 Ω | lead 1 → j6, lead 2 → B-6 |
| CIN | 0.001 µF | lead 1 → g6, lead 2 → g10 |
| RL1 | 1 kΩ | lead 1 → b3, lead 2 → b7 |
| RL2 | 68 Ω | lead 1 → a7, lead 2 → T-7 |
| CLO | 0.001 µF | lead 1 → c7, lead 2 → c12 |
| COUT | 0.001 µF | lead 1 → h13, lead 2 → h17 |
| wire | black jumper | T-24 ↔ B-24 |
| wire | red jumper | a10 ↔ T+10 |
| wire | black jumper | j12 ↔ B-12 |
| SUP+ | +5 V from Quest 4 | T+1 |
| SUP- | 0 V | B-1 |
| RF | 3.58 MHz from Quest 13 pin 4 | j2 |
| LO | 10 MHz from Quest 14 pin 8 | a3 |
| ANT | 30 cm wire to the SDR | j17 |

</details>
<!-- END generated:breadboard -->

## Instructions

1. Build the SA602 circuit with neither signal connected. Power up and measure pins 1, 2, 4, 5 and 6 to ground: each
   should sit at a DC voltage set by the chip (roughly 1–4 V). Write them down; they're useful for troubleshooting the
   analyzer's RF module later.
2. Put the SDR antenna near the output wire (not near the oscillators: keep them a little apart, with short wires).
3. Connect **only the LO** (10 MHz). On the SDR, look at 10 MHz: a little LO leakage.
4. Connect **only the RF** (3.58 MHz). Look at 3.58 MHz: a little leakage. Nothing new appears.
5. Connect **both**. Look for the new signals:
   * **10 − 3.579545 = 6.420 MHz** (difference)
   * **10 + 3.579545 = 13.580 MHz** (sum)
   These weren't there before. That's mixing.
6. Disconnect one input. The new signals vanish. Reconnect: they're back.
7. Bonus products: because both inputs are square waves, you'll also find 3 × 3.58 ± 10 MHz, 2 × 10 ± 3.58 MHz, and so
   on. Find two of them.

## Record your results

| Signal | Expected (MHz) | Seen? | Strength (dB on SDR) |
|---|---|---|---|
| LO leakage | 10.000 | | |
| RF leakage | 3.580 | | |
| Difference | 6.420 | | |
| Sum | 13.580 | | |
| 3 × RF − LO | 0.739 | | |
| 3 × RF + LO | 20.739 | | |

DC voltages (no signals): pin 1 ____ pin 2 ____ pin 4 ____ pin 5 ____ pin 6 ____ pin 7 ____

## How this becomes a spectrum analyzer

Imagine the LO is not fixed at 10 MHz but **sweeps** slowly over a wide range (Kopski's Board 2 ramp, Quest 10, drives a
varactor-tuned oscillator in the RF module), and imagine there's a narrow filter after the mixer that passes only one
frequency. As the LO sweeps, each input signal takes its turn landing in that filter, and the display shows a spike at
that moment. That's a swept superheterodyne spectrum analyzer. Kopski's design does this twice (two SA602s).

## Troubleshooting

* No sum or difference: check the LO level (0.2–0.5 V p-p at pin 6). Check pin 8 has 5 V and pin 3 is grounded.
* Everything is very strong and messy: the inputs are too large. Use bigger attenuation on the RF input (10 kΩ / 100 Ω).
* Signals from the oscillators themselves swamp the SDR: move the SDR antenna closer to the SA602 output and farther from
  the oscillators.

## Going further

* Swap: make the 3.58 MHz oscillator the LO (pin 6) and the 10 MHz can the RF input (pin 1). Same products?
* Read the Kopski Part 1 RF module description. Which frequencies does each SA602 mix, and where do the sum or difference
  go?

## References

* [NXP SA602A datasheet](../bibliography.md#sa602a) (Rev. 3, 2014; pinout, 1.5 kΩ input/output, ≥200 mV p-p external LO):
  https://www.eg.bucknell.edu/~dkelley/eceg497/Datasheet_SA602A.pdf
  (NXP lists the part as no longer manufactured, so the copy on nxp.com may not be available.)
* [**AoE3**](../bibliography.md#aoe3) Chapter 1 ("putting it all together": the AM radio example and frequency translation); [**AoE 2nd edition**](../bibliography.md#aoe-2nd-ed)
  Chapter 13 (high-frequency techniques: modulation, mixers and receivers).
* [**ARRL Handbook**](../bibliography.md#arrl-handbook), mixers chapter: https://www.arrl.org/arrl-handbook-reference
* [**Experimental Methods in RF Design**](../bibliography.md#experimental-methods-in-rf-design) (ARRL), chapters on mixers and receivers: https://www.arrl.org/shop/Experimental-Methods-in-RF-Design/
* [All About Circuits](../bibliography.md#all-about-circuits-textbook): Mixed-frequency AC signals: https://www.allaboutcircuits.com/textbook/alternating-current/chpt-7/mixed-frequency-ac-signals/
* YouTube: [W2AEW](../bibliography.md#w2aew), mixers and the NE602/SA612: https://www.youtube.com/results?search_query=w2aew+mixer+sa612
* YouTube: [W2AEW](../bibliography.md#w2aew), how a spectrum analyzer works: https://www.youtube.com/results?search_query=w2aew+spectrum+analyzer+basics
* YouTube: [Charlie Morris ZL2CTM](../bibliography.md#charlie-morris-zl2ctm) (SA612 receivers and experiments): https://www.youtube.com/@CharlieMorrisZL2CTM
* [Kopski Part 1](../bibliography.md#kopski-part-1) (RF module): `Part1_Page29_Kopski_Spectrum_Analyzer_EN-1996-09.pdf`
