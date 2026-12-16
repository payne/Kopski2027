# Side Quest 1: First light (LED, resistor, battery, multimeter)

**Difficulty:** ★☆☆☆☆  **Time:** 1–2 hours  **Soldering:** none
**Kopski connection:** every board. You'll use Ohm's law and your multimeter hundreds of times during the build.

[← All side quests](../beginner_side_quests.md) · [Next: Quest 2 →](../beginner_side_quest_2/README.md)

## What you'll learn

* How a solderless breadboard is wired inside
* How to measure voltage, resistance and current with a multimeter (and how *not* to)
* Ohm's law, V = I × R, and why an LED always needs a resistor
* How to read resistor color bands

## Parts list

| Qty | Part | Source | Notes |
|---|---|---|---|
| 1 | 8×AA battery holder | Kopski list, Jameco **216240** | Gives about 12 V. Fresh cells read 12.5–13 V. |
| 8 | AA alkaline cells | Kopski list, Jameco **198707** | |
| 2 | Red LED, 5 mm | Kopski list, Jameco **333973** (10-pack, 7 spare) | |
| 1 each | Resistors: 680 Ω, 1 kΩ, 2.2 kΩ, 4.7 kΩ, 10 kΩ | Kopski resistor kit, Jameco **103166** or **10720** | |
| 1 | Solderless breadboard, 830 tie-point | **Buy** (any electronics store) | Used in every quest |
| 1 | Jumper-wire kit, or 22 AWG solid wire | **Buy**, or Kopski list Jameco **2295023** | |
| 1 | Digital multimeter | **Buy**, if you don't have one | Get one with capacitance and Hz ranges for later quests |

## Background

* **Voltage** (volts, V) is electrical "pressure". **Current** (amps, A; milliamps, mA) is the flow.
  **Resistance** (ohms, Ω) resists the flow. Ohm's law ties them together: **V = I × R**.
* An **LED** (light-emitting diode) drops about 1.8–2.0 V (red) when lit, and will pass as much current as you let
  it, so it burns out without a resistor. The resistor sets the current:
  **I = (V_battery − V_LED) / R**. Most LEDs like 2–20 mA.
* LED polarity: the **long lead is + (anode)**. The short lead, next to the flat edge of the rim, is − (cathode).
* Resistor colors: black 0, brown 1, red 2, orange 3, yellow 4, green 5, blue 6, violet 7, grey 8, white 9.
  Bands 1 and 2 are digits, band 3 is the number of zeros. Yellow-violet-red = 4 7 00 = 4,700 Ω = 4.7 kΩ.
  The gold band (5% tolerance) goes on the right.

## Circuit

![Schematic for Quest 1: First light (LED, resistor, battery, multimeter)](schematic.svg)

*Drawn with [schemdraw](https://schemdraw.readthedocs.io/) from [schematic.py](schematic.py). The text diagram below shows the same circuit.*

```
   +12 V (red wire) ──── R ────►|──── 0 V (black wire)
                                LED
                         (long lead on the R side)
```

## Simulate it

<!-- BEGIN generated:falstad -->
**[▶ Open this circuit in the Falstad simulator](https://www.falstad.com/circuit/circuitjs.html?cct=%24%201%205e-06%2010.2%2050%205%2050%205e-11%0Av%2064%20224%2064%2096%200%200%2040%2012%200%200%200.5%0Aw%2064%2096%20160%2096%200%0Ar%20160%2096%20256%2096%200%201000%0A162%20256%2096%20256%20224%202%20default-led%201%200%200%200.01%0Aw%20256%20224%2064%20224%200%0A)** (runs in your web browser, nothing to install).

Hover over a part to see its voltage and current. Double-click the resistor to change its value (try 680 Ω and 10 kΩ) and watch the LED's current change.

If the link doesn't open, go to https://www.falstad.com/circuit/circuitjs.html, choose **File → Import From Text**, and paste the contents of [falstad.txt](falstad.txt).
<!-- END generated:falstad -->

## Breadboard layout

<!-- BEGIN generated:breadboard -->
![Breadboard layout for Quest 1: battery, resistor, LED](breadboard.svg)

*Fritzing-style layout drawn from [breadboard.py](breadboard.py). A script checked it against the circuit: every lead lands on the right net. To make it in Fritzing, see [How to use these drawings](../beginner_side_quests.md#how-to-use-the-schematics-simulations-and-breadboard-drawings).*

<details><summary>Placement table (part by part)</summary>

| Part | Value / type | Holes |
|---|---|---|
| R | 1 kΩ | lead 1 → b6, lead 2 → b10 |
| LED | red LED | anode (+; on an LED, the long lead) → c10, cathode (−, band/flat side) → c13 |
| wire | red jumper | T+6 ↔ a6 |
| wire | black jumper | a13 ↔ T-13 |
| BAT+ | 8×AA + (red) | T+2 |
| BAT- | 8×AA − (black) | T-2 |

</details>
<!-- END generated:breadboard -->

## Instructions

1. **Learn the breadboard.** The five holes in each short row are connected. The long rails along the edges are
   connected along their length (on some boards the rail is split in the middle: check with the meter's
   continuity/beep setting). Read SparkFun's breadboard tutorial (below).
2. **Measure the battery.** Load the cells into the holder. Set the meter to DC volts (V⎓, 20 V range if it isn't
   auto-ranging). Red probe on the red wire, black on the black. Write down the voltage.
3. **Measure each resistor** out of circuit. Set the meter to Ω. Read the color bands first, predict the value,
   then measure. 5% resistors may be off by up to 5%.
4. **Build the circuit** with the 1 kΩ resistor. Battery + to one end of the resistor; the other end of the
   resistor to the LED's long lead; the LED's short lead to battery −. It should light.
   If it doesn't, turn the LED around: no harm done at these currents.
5. **Measure voltages** with the circuit running: across the resistor (V_R) and across the LED (V_LED).
   Check that V_R + V_LED ≈ V_battery (Kirchhoff's voltage law).
6. **Work out the current** with Ohm's law: I = V_R / R.
7. **Measure the current directly.** Move the red probe to the meter's **mA** jack and set the dial to mA.
   Break the circuit (pull the LED's short lead out of its row) and put the meter *in the gap*, so the current
   flows through the meter. Compare with step 6. **Then move the red probe back to the V jack.**
   Forgetting this is the classic way to blow the meter's fuse.
8. Repeat steps 4–7 with 680 Ω, 2.2 kΩ, 4.7 kΩ and 10 kΩ. Watch the brightness change.

## Record your results

| R (color code) | R measured | V_R | V_LED | I = V_R/R | I measured | Brightness |
|---|---|---|---|---|---|---|
| 680 Ω | | | | | | |
| 1 kΩ | | | | | | |
| 2.2 kΩ | | | | | | |
| 4.7 kΩ | | | | | | |
| 10 kΩ | | | | | | |

Battery voltage: ______ V

**Questions:** Did V_LED change much as the current changed by 20×? (It shouldn't: about 0.1–0.2 V.) What
resistor would give 5 mA from 12 V?

## Troubleshooting

* Nothing lights: LED backwards, or both LED leads in the same 5-hole row (that shorts the LED).
* Meter reads 0 in mA mode: the fuse may be blown. Check it with the continuity setting (the fuse is inside the meter).
* Meter reads negative: the probes are swapped. Harmless.

## Going further

* Put two LEDs in series with a 1 kΩ resistor. What happens to the current, and why?
* Put two resistors in series, then in parallel, and measure the total resistance.

## References

* [**AoE3**](../bibliography.md#aoe3) Chapter 1, sections on voltage, current and resistance, Ohm's law, and series and parallel resistors.
  AoE3 Appendix L covers workbench instruments, including multimeters.
* [**LAoE**](../bibliography.md#laoe) Chapter 1 (DC circuits), the first labs.
* [SparkFun](../bibliography.md#sparkfun-tutorials): How to use a breadboard: https://learn.sparkfun.com/tutorials/how-to-use-a-breadboard
* [SparkFun](../bibliography.md#sparkfun-tutorials): Voltage, current, resistance and Ohm's law: https://learn.sparkfun.com/tutorials/voltage-current-resistance-and-ohms-law
* [SparkFun](../bibliography.md#sparkfun-tutorials): How to use a multimeter: https://learn.sparkfun.com/tutorials/how-to-use-a-multimeter
* [SparkFun](../bibliography.md#sparkfun-tutorials): Light-emitting diodes: https://learn.sparkfun.com/tutorials/light-emitting-diodes-leds
* [SparkFun](../bibliography.md#sparkfun-tutorials): Resistors (color code): https://learn.sparkfun.com/tutorials/resistors
* [Adafruit](../bibliography.md#adafruit): Multimeters: https://learn.adafruit.com/multimeters
* [All About Circuits](../bibliography.md#all-about-circuits-textbook): How voltage, current and resistance relate: https://www.allaboutcircuits.com/textbook/direct-current/chpt-2/voltage-current-resistance-relate/
* [All About Circuits](../bibliography.md#all-about-circuits-textbook) experiment: Ohm's law: https://www.allaboutcircuits.com/textbook/experiments/chpt-2/ohms-law/
* YouTube: [Afrotechmods](../bibliography.md#afrotechmods) beginner videos: https://www.youtube.com/@Afrotechmods
  (search: https://www.youtube.com/results?search_query=afrotechmods+ohms+law)
* YouTube: [EEVblog](../bibliography.md#eevblog) multimeter tutorial: https://www.youtube.com/results?search_query=eevblog+how+to+use+a+multimeter
