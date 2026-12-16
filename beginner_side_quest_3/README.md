# Side Quest 3: Diodes, the one-way valves

**Difficulty:** ★☆☆☆☆  **Time:** 1–2 hours  **Soldering:** none
**Kopski connection:** Board 1 uses six 1N4148s in its DC/DC converter (which makes the +33 V supply) and Board 2 uses two.
A diode's voltage grows with the **logarithm** of its current: that's the same family of ideas behind a log amplifier
(Board 4), which shows signals in dB.

[← Quest 2](../beginner_side_quest_2/README.md) · [All side quests](../beginner_side_quests.md) · [Quest 4 →](../beginner_side_quest_4/README.md)

## What you'll learn

* Forward and reverse bias; the ~0.6 V silicon diode drop
* How diode voltage changes with current (about 60 mV for every 10× change in current)
* Reverse-polarity protection, which you'll build into your power supply in Quest 4
* How to use the meter's **diode test** setting, including finding the pins of a transistor

## Parts list

| Qty | Part | Source | Notes |
|---|---|---|---|
| 2 | 1N4148 small-signal diode | Kopski list, Jameco **36038** | Buy a second 10-pack: the analyzer uses 8 |
| 1 | Red LED | Kopski list, Jameco **333973** | |
| 1 | 2N3904 NPN transistor | Kopski list, Jameco **38359** | Only used as a "two diodes in one" test subject |
| 1 each | 1 kΩ, 10 kΩ, 100 kΩ, 1 MΩ | Kopski resistor kit | |
| — | Battery pack, breadboard, wires, meter | From Quest 1 | |

## Background

* A diode lets current flow one way only: from **anode** to **cathode**. The cathode end is marked with a **band**.
  Schematic symbol: `──►|──` (current flows in the direction of the arrow; the bar is the band).
* A silicon diode doesn't conduct much until about 0.5–0.7 V forward. After that, the voltage barely rises:
  every 10× more current adds only about 60 mV. This is the **diode equation** (AoE calls it the Shockley or Ebers–Moll equation).
* Backwards (reverse biased), a 1N4148 passes only nanoamps, up to its breakdown voltage (100 V for the 1N4148).

## Instructions

### Part A: diode test mode

1. Set the meter to the diode symbol. Red probe on the anode, black on the cathode (band): it reads about 0.6 V
   (some meters show 600 mV). Reverse the probes: "OL" (open).
2. Try the LED: about 1.6–1.9 V, and on many meters the LED glows faintly.
3. **Find the pins of a 2N3904.** Flat face toward you, leads down: the pins are **E, B, C** (emitter, base,
   collector) from left to right. An NPN transistor looks like two diodes with their anodes joined at the base:
   red on B, black on E reads about 0.7 V; red on B, black on C reads about 0.7 V; every other combination reads OL.
   This is how you check a transistor before soldering it into the analyzer.

### Part B: voltage versus current (the log law)

4. Build: +12 V → resistor R → 1N4148 anode; cathode (band) → 0 V.
5. For R = 1 MΩ, 100 kΩ, 10 kΩ and 1 kΩ, measure V_diode and V_R. Current I = V_R / R.
   **Don't go below 1 kΩ** at 12 V: 100 Ω would pass about 110 mA and put over 1 W into a ¼ W resistor.
6. Each step is ×10 in current. How much does V_diode change each step?

### Part C: reverse-polarity protection

7. Build the LED circuit from Quest 1 (12 V → 1 kΩ → LED → 0 V) but put a 1N4148 in series at the battery +,
   band toward the circuit. It still lights (a little dimmer: the diode takes 0.6–0.7 V).
8. Now swap the battery leads. Nothing happens, and nothing is hurt. That's the protection.
   **Cost:** you lose about 0.7 V. In Quest 4 you'll decide whether that's worth it.

## Record your results

| R | V_R | I = V_R/R | V_diode | Change from previous row |
|---|---|---|---|---|
| 1 MΩ | | | | — |
| 100 kΩ | | | | |
| 10 kΩ | | | | |
| 1 kΩ | | | | |

Plot V_diode against I with a logarithmic I axis (any spreadsheet can do this). It should be close to a straight line.

## Troubleshooting

* Diode reads OL both ways: it's open, or your probes are in the wrong jacks.
* Reads near 0 V both ways: it's shorted. Throw it out.

## Going further

* Put two 1N4148s in series. What is the total drop?
* Warm the diode between your fingers while watching V_diode at 10 kΩ. It drops about 2 mV per °C: diodes are
  thermometers. (Kopski's log amp has to live with this temperature effect.)

## References

* [**AoE3**](../bibliography.md#aoe3) Chapter 1: diodes and diode circuits (rectification, diode clamps, the diode as a one-way valve).
  Chapter 2 covers the Ebers–Moll equation and the "60 mV per decade" rule.
* [**LAoE**](../bibliography.md#laoe) Chapter 3 (Diode circuits).
* [SparkFun](../bibliography.md#sparkfun-tutorials): Diodes: https://learn.sparkfun.com/tutorials/diodes
* [SparkFun](../bibliography.md#sparkfun-tutorials): Polarity: https://learn.sparkfun.com/tutorials/polarity
* [All About Circuits](../bibliography.md#all-about-circuits-textbook): Introduction to diodes and rectifiers: https://www.allaboutcircuits.com/textbook/semiconductors/chpt-3/introduction-to-diodes-and-rectifiers/
* [All About Circuits](../bibliography.md#all-about-circuits-textbook): Meter check of a diode: https://www.allaboutcircuits.com/textbook/semiconductors/chpt-3/meter-check-of-a-diode/
* [All About Circuits](../bibliography.md#all-about-circuits-textbook): Diode ratings: https://www.allaboutcircuits.com/textbook/semiconductors/chpt-3/diode-ratings/
* [1N914/1N4148 datasheet](../bibliography.md#1n4148) (onsemi): https://www.onsemi.com/pdf/datasheet/1n914-d.pdf
* YouTube: [W2AEW](../bibliography.md#w2aew) diode basics: https://www.youtube.com/results?search_query=w2aew+diode+basics
* YouTube: [Afrotechmods](../bibliography.md#afrotechmods) diodes: https://www.youtube.com/results?search_query=afrotechmods+diodes
