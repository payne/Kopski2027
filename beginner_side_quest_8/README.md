# Side Quest 8: Schmitt-trigger oscillators (CD40106): flasher, tone and beeper

**Difficulty:** ★★☆☆☆  **Time:** 2 hours  **Soldering:** none
**Kopski connection:** Board 1's DC/DC converter is driven by a **74C14 hex Schmitt inverter** (your kit has the
CD40106 substitute, which has the same pinout). This quest is that chip doing the job it does in the analyzer:
being an oscillator.

[← Quest 7](../beginner_side_quest_7/README.md) · [All side quests](../beginner_side_quests.md) · [Quest 9 →](../beginner_side_quest_9/README.md)

## What you'll learn

* What an IC (integrated circuit) is, how pins are numbered, and how to handle CMOS chips
* **Hysteresis**: why a Schmitt trigger has two switching thresholds
* The one-resistor, one-capacitor Schmitt oscillator
* Why unused CMOS inputs must never be left floating
* Gating one oscillator with another (a beeper)

## Parts list

| Qty | Part | Source | Notes |
|---|---|---|---|
| 1 | CD40106BE hex Schmitt inverter | Kopski list, Jameco **893179** | Buy one extra for the side quests |
| 1 | 100 kΩ trimmer | Kopski list, Jameco **254036** | Tone control (optional) |
| 1 | 4.7 µF electrolytic | Kopski list, Jameco **31000** | Flasher timing |
| 1 | 0.022 µF film | Kopski list, Jameco **2280015** (buy one extra) | Tone timing |
| 1 | 0.1 µF ceramic | Kopski list, Jameco **15270** | Supply bypass |
| 1 | 1N4148 | Kopski list, Jameco **36038** | Gating diode |
| 1 | Red LED | Kopski list, Jameco **333973** | |
| assorted | 2.2 kΩ, 10 kΩ, 47 kΩ, 100 kΩ | Resistor kit | |
| 1 | **Passive** piezo element / piezo transducer (not a "buzzer" with built-in electronics) | **Buy**: Jameco, Digi-Key, Adafruit, SparkFun | About $1–2 |
| — | 12 V from your Quest 4 supply (header pin 1), breadboard, meter | | |

## Background

* **Pin numbering:** with the notch (or dot) at the top, pin 1 is top left, and pins count **down the left side and up
  the right side**. The CD40106 is a 14-pin chip: **pin 14 = +V (VDD), pin 7 = 0 V (VSS).**
* It has six inverters: inputs on pins **1, 3, 5, 9, 11, 13**; outputs on **2, 4, 6, 8, 10, 12**
  (1→2, 3→4, 5→6, 9→8, 11→10, 13→12). The 74C14, CD4069UB and 74C04 use the same pinout.
* An inverter outputs the opposite of its input. A **Schmitt** inverter switches *up* at one threshold (about 60% of
  VDD) and *down* at a lower one (about 40%). This gap is the hysteresis.
* **Oscillator:** put a resistor from output to input, and a capacitor from input to 0 V. The capacitor charges
  until it crosses the upper threshold, the output flips low, the capacitor discharges until the lower threshold,
  the output flips high... Frequency is roughly **1 / (R × C)** (it varies from chip to chip and with VDD, so measure it).
* **CMOS handling:** touch something grounded before picking the chip up. **Tie every unused input to 0 V or VDD**:
  a floating CMOS input wanders, wastes current and can make the chip oscillate wildly.
* We run it at 12 V because the CD40106 is rated for 3–18 V and can drive an LED harder at higher voltages.

## Circuit

```
                 ┌─── 100 kΩ ───┐                         ┌─── 47 kΩ ───┐
                 │              │                         │             │
  (+)4.7 µF ─────┴─ pin 1 ▷o pin 2 ─── 2.2 kΩ ── LED ── 0 V   pin 3 ▷o pin 4 ──── piezo ── 0 V
     │                                                     │
   0 V                                                  0.022 µF
                                                           │
                                                          0 V
  Pin 14 → +12 V, pin 7 → 0 V, 0.1 µF from pin 14 to pin 7 (as close to the chip as you can).
  Unused inputs 5, 9, 11, 13 → 0 V.  Leave unused outputs 6, 8, 10, 12 unconnected.
```

## Instructions

### Part A: flasher

1. Place the chip across the breadboard's center gap, notch toward one end. Wire pin 14, pin 7, the 0.1 µF
   bypass capacitor, and tie inputs 3, 5, 9, 11 and 13 to 0 V for now.
2. Flasher: 100 kΩ from pin 2 to pin 1, 4.7 µF from pin 1 (+ lead) to 0 V, LED with 2.2 kΩ from pin 2 to 0 V.
3. Power up. The LED blinks roughly 1–3 times a second. Count it.
4. Measure the voltage on pin 1 with the meter. Watch it swing between the two thresholds. Write down the highest and
   lowest values you see: that's the hysteresis.

### Part B: tone

5. Remove pin 3's tie to 0 V. Add 47 kΩ from pin 4 to pin 3 and 0.022 µF from pin 3 to 0 V. Connect the piezo from
   pin 4 to 0 V. You'll hear a tone of roughly 1 kHz.
6. Measure the frequency with the meter's Hz range on pin 4.
7. Replace the 47 kΩ with a 10 kΩ resistor in series with the 100 kΩ trimmer. Turn the trimmer: the pitch changes.

### Part C: beeper (one oscillator gates the other)

8. Add a 1N4148 from pin 2 (flasher output) to pin 3 (tone input): **anode at pin 2, band at pin 3**. When the flasher
   output is high, it holds the tone oscillator's input high and stops it. You now hear beep... beep... beep.

### Part D: louder (bridge drive)

9. Remove the tie on pin 5, connect pin 5 to pin 4, and move the piezo so it sits between pin 4 and pin 6. Pin 6 is
   always the opposite of pin 4, so the piezo sees twice the voltage swing.

## Record your results

| Measurement | Value |
|---|---|
| Flasher: blinks per 10 s | |
| Pin 1 highest / lowest voltage (thresholds) | |
| Tone frequency, 47 kΩ / 0.022 µF | |
| Tone range with the trimmer | |
| Supply current (meter in series with +12 V) | |

## Troubleshooting

* Nothing happens, or the chip gets warm: check pins 14 and 7. A reversed supply can destroy CMOS chips.
* Erratic behavior: an unused input is floating.
* No sound: an *active* buzzer won't work here, and some piezo elements need to be held against a surface to be loud.

## Going further

* Read the Board 1 schematic in Kopski Part 1. Find the 74C14 oscillator. What are its R and C? Estimate its frequency.

## References

* **AoE3** Chapter 7 (Oscillators and Timers): relaxation oscillators and the Schmitt-trigger oscillator.
  Chapter 10 (Digital Logic) and Chapter 12 (Logic Interfacing): CMOS, Schmitt inputs, unused inputs, driving LEDs.
* TI CD40106B datasheet: https://www.ti.com/lit/ds/symlink/cd40106b.pdf
* SparkFun: Integrated circuits (pin numbering, DIP packages): https://learn.sparkfun.com/tutorials/integrated-circuits
* SparkFun: Logic levels: https://learn.sparkfun.com/tutorials/logic-levels
* All About Circuits: CMOS gate circuitry: https://www.allaboutcircuits.com/textbook/digital/chpt-3/cmos-gate-circuitry/
* YouTube: Ben Eater (clear explanations of logic and clocks): https://www.youtube.com/@BenEater
* YouTube: Schmitt trigger oscillator: https://www.youtube.com/results?search_query=schmitt+trigger+inverter+oscillator+40106
