# Side Quest 4: Build a 5 V bench supply (78L05), your first soldering

**Difficulty:** ★★☆☆☆  **Time:** 2–3 hours  **Soldering:** yes, your first
**Kopski connection:** Board 1 (the power board) uses **two 78L05 regulators** exactly like this one. You'll also
use this little supply for most of the later quests.

[← Quest 3](../beginner_side_quest_3/README.md) · [All side quests](../beginner_side_quests.md) · [Quest 5 →](../beginner_side_quest_5/README.md)

## What you'll learn

* How to solder through-hole parts on perfboard, and how to inspect a joint
* What a three-terminal voltage regulator does, and why it needs capacitors
* Reverse-polarity protection and a power-on LED (from Quests 1 and 3)
* Load testing: does the voltage stay at 5 V when you draw current?

## Parts list

| Qty | Part | Source | Notes |
|---|---|---|---|
| 1 | 78L05 regulator, TO-92 | Kopski list, Jameco **51182** | Buy 1–2 extra so the analyzer kit stays complete |
| 1 | 1N4148 diode | Kopski list, Jameco **36038** | Reverse-polarity protection |
| 1 | 1 µF tantalum (input cap) | Kopski list, Jameco **33662** | Buy one extra. A 4.7 µF electrolytic (Jameco **31000**) also works. |
| 1 | 0.1 µF ceramic disc (output cap) | Kopski list, Jameco **15270** (10-pack, 7 spare) | |
| 1 | 4.7 µF electrolytic (output cap) | Kopski list, Jameco **31000** (10-pack, 3 spare) | |
| 1 | Red LED + 1 kΩ resistor | Kopski list, Jameco **333973**; resistor kit | "Power on" light, about 3 mA |
| 1 | SPST mini toggle switch | Kopski list, Jameco **76523** | Optional (buy one extra) |
| 1 | 3-pin male header (cut from a strip) | Kopski list, Jameco **2168211** | Plugs the supply into the breadboard |
| 1 | Small perfboard | **Buy**: BusBoard SB400, Jameco **2125051**, or any small perfboard | |
| 1 | 8×AA holder and cells | Kopski list, Jameco **216240**, **198707** | |
| 1 each | 220 Ω and 1 kΩ resistors (load test) | Resistor kit | |
| — | Soldering iron, solder, wick, flush cutters, safety glasses | **Buy** if needed: see BUILD_PLAN.md section 2 | |

## Background

A **78L05** takes any input from about 7 V to 30 V and gives a steady **5.0 V** out, up to 100 mA. It burns
the extra voltage as heat: at 12 V in and 30 mA out it dissipates (12 − 5) × 0.03 = 0.21 W, which makes it
warm. It needs a few volts of headroom (the **dropout**, about 1.7 V), so the input must stay above about 6.7 V.

The capacitors keep it stable: without them a regulator can oscillate. Put them **close** to the regulator's pins.

**78L05 pinout (TO-92):** flat face toward you, leads down, left to right: **OUT, GND, IN**.
(This is *not* the same order as the bigger 7805. Always check the datasheet.)

## Circuit

![Schematic for Quest 4: Build a 5 V bench supply (78L05), your first soldering](schematic.svg)

*Drawn with [schemdraw](https://schemdraw.readthedocs.io/) from [schematic.py](schematic.py). The text diagram below shows the same circuit.*

```
              1N4148                 78L05
  BAT + ──o/o───►|────┬──────────── IN    OUT ──┬─────┬──────┬──── +5 V  (header pin 3)
        switch        │                 GND     │     │      │
                      │  +               │     0.1µF  4.7µF  1 kΩ
                    1 µF tant            │      │    + │      │
                      │                  │      │      │     LED (long lead up)
  BAT − ──────────────┴──────────────────┴──────┴──────┴──────┴──── 0 V   (header pin 2)

  Header pin 1: +12 V "raw" (after the diode), for circuits that want the full battery voltage.
```

## Breadboard layout

<!-- BEGIN generated:breadboard -->
![Breadboard layout for Quest 4: 78L05 5 V supply (breadboard trial)](breadboard.svg)

*Fritzing-style layout drawn from [breadboard.py](breadboard.py). A script checked it against the circuit: every lead lands on the right net. To make it in Fritzing, see [How to use these drawings](../beginner_side_quests.md#how-to-use-the-schematics-simulations-and-breadboard-drawings).*

<details><summary>Placement table (part by part)</summary>

| Part | Value / type | Holes |
|---|---|---|
| D1 | 1N4148 | anode (+; on an LED, the long lead) → b2, cathode (−, band/flat side) → b6 |
| C1 | 1 µF tant. | + lead → a6, − lead → T-6 |
| U1 | 78L05 | OUT → e10, GND → e11, IN → e12 |
| C2 | 0.1 µF | lead 1 → T+13, lead 2 → T-13 |
| C3 | 4.7 µF | + lead → T+17, − lead → T-17 |
| R1 | 1 kΩ | lead 1 → T+22, lead 2 → a22 |
| LED | red LED | anode (+; on an LED, the long lead) → b22, cathode (−, band/flat side) → b25 |
| wire | orange jumper | d6 ↔ d12 |
| wire | black jumper | a11 ↔ T-11 |
| wire | red jumper | a10 ↔ T+10 |
| wire | black jumper | a25 ↔ T-25 |
| BATSW | battery + (through the switch) | a2 |
| BAT- | battery − (black) | T-1 |

</details>
<!-- END generated:breadboard -->

## Instructions

1. **Practice soldering first.** Solder ten scrap resistors into a corner of the perfboard and cut them out again.
   A good joint is shiny and shaped like a little volcano, wets both the pad and the lead, and has no blobs.
   Read the Adafruit guide below and watch one of the videos *before* you start.
2. **Try it on the breadboard first.** Build the circuit on the breadboard, power it up, measure 5 V. Only then solder.
3. **Plan the layout** on paper. Keep the two capacitors within about ½" of the 78L05.
4. **Solder the lowest parts first:** resistor, diode (band toward the regulator), then the header, the
   capacitors (watch + and −), the LED (long lead toward +5 V) and finally the 78L05 (flat face as in your plan).
   Don't hold the iron on the 78L05 for more than 3–4 seconds per pin.
5. **Inspect** every joint with a magnifier. Look for solder bridges between neighboring holes.
6. **Check for shorts before power:** meter on Ω, between +5 V and 0 V, and between +12 V and 0 V. You should
   **not** read near 0 Ω.
7. **Power it up.** The LED should light. Measure +5 V out: the 78L05 spec is 4.8–5.2 V.
8. **Load test.** Put a 220 Ω resistor from +5 V to 0 V (about 23 mA). Measure again. Then 1 kΩ (5 mA).
   The output should barely move. That's regulation.
9. **Reverse test.** Connect the battery backwards for a second. Nothing should happen (the diode blocks it).
10. Label the header pins with a marker: **12 V, 0 V, 5 V.**

## Record your results

| Condition | Battery V | +12 V raw (after diode) | +5 V out |
|---|---|---|---|
| No load (LED only) | | | |
| 1 kΩ load (5 mA) | | | |
| 220 Ω load (23 mA) | | | |

## Troubleshooting

* Output 0 V: regulator in backwards, or a missing ground connection on the middle pin.
* Output equals input: regulator in backwards or damaged. Replace it.
* Output 5 V but drops a lot under load: battery is weak, or the input is below about 7 V.

## Going further

* Measure the current drawn from the battery with no load. Most of it is the LED. Swap in a 4.7 kΩ resistor to
  save battery life.
* Read the Kopski Part 1 schematic for Board 1 and find the two 78L05s. What does each one feed?

## References

* [**AoE3**](../bibliography.md#aoe3) Chapter 9 (Voltage Regulation and Power Conversion): three-terminal regulators and why they need bypass capacitors.
  Appendix L (workbench tools) for soldering equipment.
* [ST L78L datasheet](../bibliography.md#78l05) (pinout, recommended 0.33 µF input / 0.1 µF output): https://www.st.com/resource/en/datasheet/l78l.pdf
* [Adafruit Guide to Excellent Soldering](../bibliography.md#adafruit): https://learn.adafruit.com/adafruit-guide-excellent-soldering
* [SparkFun](../bibliography.md#sparkfun-tutorials): How to solder, through-hole: https://learn.sparkfun.com/tutorials/how-to-solder-through-hole-soldering
* [SparkFun](../bibliography.md#sparkfun-tutorials): Working with wire: https://learn.sparkfun.com/tutorials/working-with-wire
* YouTube: [EEVblog](../bibliography.md#eevblog) soldering tutorial (three parts): https://www.youtube.com/results?search_query=eevblog+soldering+tutorial
* YouTube: [GreatScott!](../bibliography.md#greatscott) linear regulators: https://www.youtube.com/results?search_query=greatscott+linear+voltage+regulator
* [Kopski Part 1](../bibliography.md#kopski-part-1), Board 1 schematic (in this folder's parent): `Part1_Page29_Kopski_Spectrum_Analyzer_EN-1996-09.pdf`
