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

```
   +12 V (red wire) ──── R ────►|──── 0 V (black wire)
                                LED
                         (long lead on the R side)
```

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

* **AoE3** Chapter 1, sections on voltage, current and resistance, Ohm's law, and series and parallel resistors.
  AoE3 Appendix L covers workbench instruments, including multimeters.
* **LAoE** Chapter 1 (DC circuits), the first labs.
* SparkFun: How to use a breadboard: https://learn.sparkfun.com/tutorials/how-to-use-a-breadboard
* SparkFun: Voltage, current, resistance and Ohm's law: https://learn.sparkfun.com/tutorials/voltage-current-resistance-and-ohms-law
* SparkFun: How to use a multimeter: https://learn.sparkfun.com/tutorials/how-to-use-a-multimeter
* SparkFun: Light-emitting diodes: https://learn.sparkfun.com/tutorials/light-emitting-diodes-leds
* SparkFun: Resistors (color code): https://learn.sparkfun.com/tutorials/resistors
* Adafruit: Multimeters: https://learn.adafruit.com/multimeters
* All About Circuits: How voltage, current and resistance relate: https://www.allaboutcircuits.com/textbook/direct-current/chpt-2/voltage-current-resistance-relate/
* All About Circuits experiment: Ohm's law: https://www.allaboutcircuits.com/textbook/experiments/chpt-2/ohms-law/
* YouTube: Afrotechmods beginner videos: https://www.youtube.com/@Afrotechmods
  (search: https://www.youtube.com/results?search_query=afrotechmods+ohms+law)
* YouTube: EEVblog multimeter tutorial: https://www.youtube.com/results?search_query=eevblog+how+to+use+a+multimeter
