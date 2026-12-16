# Side Quest 2: Voltage dividers and trimmer pots

**Difficulty:** ★☆☆☆☆  **Time:** 1–2 hours  **Soldering:** none
**Kopski connection:** the analyzer has **19 trimmer pots**, and almost every board sets a voltage with a divider.
Board 2's sweep width and offset controls are trimmers working as dividers.

[← Quest 1](../beginner_side_quest_1/README.md) · [All side quests](../beginner_side_quests.md) · [Quest 3 →](../beginner_side_quest_3/README.md)

## What you'll learn

* The voltage-divider formula, and how to check it with a meter
* **Loading**: why a divider's voltage sags when you connect something to it (the Thévenin idea)
* How a trimmer pot works, and the difference between a divider (3 wires) and a variable resistor (2 wires)

## Parts list

| Qty | Part | Source | Notes |
|---|---|---|---|
| 1 | 8×AA holder and cells | Kopski list, Jameco **216240**, **198707** | From Quest 1 |
| 1 | 10 kΩ trimmer, Bourns 3362P | Kopski list, Jameco **182837** | Buy 1–2 extra so the analyzer kit stays complete. The pins fit a breadboard. |
| 1 | 100 kΩ trimmer | Kopski list, Jameco **254036** | Buy one extra |
| 1 | Red LED | Kopski list, Jameco **333973** | |
| assorted | 680 Ω, 1 kΩ, 4.7 kΩ, 10 kΩ ×3, 100 kΩ ×2, 1 MΩ | Kopski resistor kit | |
| — | Breadboard, wires, multimeter | From Quest 1 | |
| 1 | Small screwdriver (trimmer tool) | **Buy** if needed | A plastic trimmer tool is nicer, and you'll need one for the analyzer alignment |

## Background

Two resistors in series across a voltage split it in proportion:

![Schematic for Quest 2: Voltage dividers and trimmer pots](schematic.svg)

*Drawn with [schemdraw](https://schemdraw.readthedocs.io/) from [schematic.py](schematic.py). The text diagram below shows the same circuit.*

```
  V_in ──┬
         R1
         ├──── V_out = V_in × R2 / (R1 + R2)
         R2
  0 V ───┴
```

If you connect a **load** (anything that draws current) to V_out, V_out drops. The rule of thumb: the load should
be at least 10× bigger than R1 and R2 in parallel. AoE explains this with the **Thévenin equivalent**: the divider
behaves like a voltage V_out with a resistor (R1 ∥ R2) in series.

A **trimmer** is a divider whose middle tap (the **wiper**) you can slide. The two end pins are the full
resistance. The middle pin is the wiper. On a 3362P, the wiper is the pin on its own on one side of the triangle,
usually marked "2". Check with the meter: the resistance between the two end pins doesn't change when you turn the screw.

## Simulate it

<!-- BEGIN generated:falstad -->
**[▶ Open this circuit in the Falstad simulator](https://www.falstad.com/circuit/circuitjs.html?cct=%24%201%205e-06%2010.2%2050%205%2050%205e-11%0Av%2032%20224%2032%2064%200%200%2040%2012%200%200%200.5%0Aw%2032%2064%20128%2064%200%0Ar%20128%2064%20128%20144%200%2010000%0Ar%20128%20144%20128%20224%200%2010000%0Aw%20128%20224%2032%20224%200%0Aw%20128%20144%20192%20144%200%0As%20192%20144%20256%20144%200%201%20false%0Ar%20256%20144%20256%20224%200%2010000%0Aw%20256%20224%20128%20224%200%0Av%20352%20224%20352%2064%200%200%2040%2012%200%200%200.5%0Aw%20352%2064%20416%2064%200%0Ar%20416%2064%20480%2064%200%20680%0A174%20480%2064%20544%20112%200%2010000%200.5%20Trimmer%0A162%20512%20112%20512%20224%202%20default-led%201%200%200%200.01%0Aw%20512%20224%20352%20224%200%0A)** (runs in your web browser, nothing to install).

Left: hover over the junction of R1 and R2 to read V_out, then click the switch to connect the 10 kΩ load and watch V_out sag from 6 V to 4 V. Right: drag the trimmer's slider (on the right-hand side of the simulator) to dim the LED.

If the link doesn't open, go to https://www.falstad.com/circuit/circuitjs.html, choose **File → Import From Text**, and paste the contents of [falstad.txt](falstad.txt).
<!-- END generated:falstad -->

## Breadboard layout

<!-- BEGIN generated:breadboard -->
![Breadboard layout for Quest 2: divider with load (top), trimmer divider (bottom)](breadboard.svg)

*Fritzing-style layout drawn from [breadboard.py](breadboard.py). A script checked it against the circuit: every lead lands on the right net. To make it in Fritzing, see [How to use these drawings](../beginner_side_quests.md#how-to-use-the-schematics-simulations-and-breadboard-drawings).*

<details><summary>Placement table (part by part)</summary>

| Part | Value / type | Holes |
|---|---|---|
| R1 | 10 kΩ | lead 1 → b4, lead 2 → b8 |
| R2 | 10 kΩ | lead 1 → c8, lead 2 → c12 |
| RL | 10 kΩ | lead 1 → e8, lead 2 → e12 |
| VR | 10 kΩ | lead 1 → h16, wiper → h17, lead 3 → h18 |
| wire | red jumper | T+24 ↔ B+24 |
| wire | black jumper | T-23 ↔ B-23 |
| wire | red jumper | T+4 ↔ a4 |
| wire | black jumper | a12 ↔ T-12 |
| wire | red jumper | j16 ↔ B+16 |
| wire | black jumper | j18 ↔ B-18 |
| BAT+ | 8×AA + (red) | T+1 |
| BAT- | 8×AA − (black) | T-1 |
| METER+ | meter + (wiper) | i17 |

</details>
<!-- END generated:breadboard -->

## Instructions

### Part A: fixed dividers

1. Build R1 = 10 kΩ, R2 = 10 kΩ across the 12 V battery. Predict V_out (half the battery). Measure it.
2. Change R2 to 4.7 kΩ. Predict, then measure.
3. Swap in R1 = R2 = 100 kΩ. V_out should be the same as step 1. Same ratio, same voltage.

### Part B: loading

4. With R1 = R2 = 10 kΩ, connect a **10 kΩ load** from V_out to 0 V. Measure V_out. It drops from 6 V to about 4 V.
   Why? The load is in parallel with R2: 10 k ∥ 10 k = 5 k.
5. Try loads of 100 kΩ and 1 MΩ. The bigger the load resistor, the less it sags.
6. Now repeat with R1 = R2 = 100 kΩ and a 10 kΩ load. Much worse! A "stiff" divider needs small resistors (but small
   resistors waste battery current). This trade-off appears all over the Kopski design.

### Part C: the trimmer as a divider

7. Put the 10 kΩ trimmer's end pins across the 12 V battery. Measure from the wiper to 0 V while turning the screw.
   Single-turn 3362 trimmers turn about ¾ of a turn from end to end. **Don't force them past the stops.**
8. Set the wiper to exactly 5.00 V. This is what you'll do in the Kopski alignment, over and over.

### Part D: the trimmer as a variable resistor (LED dimmer)

9. Wire: 12 V → 680 Ω → trimmer end pin → wiper → LED (long lead) → LED short lead → 0 V. Leave the other end
   pin unconnected (or tie it to the wiper). Turning the screw now changes the LED's brightness.
   The **680 Ω is a safety resistor**: with the trimmer at 0 Ω, it still limits the LED current to about 15 mA.

## Record your results

| Circuit | Predicted V_out | Measured V_out |
|---|---|---|
| 10k / 10k | | |
| 10k / 4.7k | | |
| 100k / 100k | | |
| 10k / 10k + 10k load | | |
| 10k / 10k + 100k load | | |
| 10k / 10k + 1M load | | |
| 100k / 100k + 10k load | | |

## Troubleshooting

* Wiper voltage jumps or is noisy: cheap trimmers can be scratchy. Turn it back and forth a few times.
* Divider reads a bit off: your meter has an input resistance of about 10 MΩ, which itself loads big dividers a little.

## Going further

* Your meter is a load! Build a 1 MΩ / 1 MΩ divider and measure V_out. Is it 6 V? (A 10 MΩ meter reads about 5.7 V.)
* Find the Thévenin resistance of your 10k/10k divider from your Part B data.

## References

* [**AoE3**](../bibliography.md#aoe3) Chapter 1: voltage dividers and Thévenin's equivalent circuit (one of the most important ideas in the book).
* [**LAoE**](../bibliography.md#laoe) Chapter 1 (DC circuits): the voltage divider and "input and output impedance" labs.
* [SparkFun](../bibliography.md#sparkfun-tutorials): Voltage dividers: https://learn.sparkfun.com/tutorials/voltage-dividers
* [All About Circuits](../bibliography.md#all-about-circuits-textbook): Voltage divider circuits: https://www.allaboutcircuits.com/textbook/direct-current/chpt-6/voltage-divider-circuits/
* [Bourns 3362 trimmer datasheet](../bibliography.md#bourns-3362): search "Bourns 3362" at https://www.bourns.com/
* YouTube: [W2AEW](../bibliography.md#w2aew) on Thévenin and loading: https://www.youtube.com/results?search_query=w2aew+thevenin
* YouTube: [Afrotechmods](../bibliography.md#afrotechmods) potentiometers: https://www.youtube.com/results?search_query=afrotechmods+potentiometer
