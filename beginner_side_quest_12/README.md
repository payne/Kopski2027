# Side Quest 12: CMOS inverters and an AM-band "transmitter" (CD4069UB)

**Difficulty:** ★★☆☆☆  **Time:** 2–3 hours  **Soldering:** none
**Kopski connection:** your kit's CD4069UBE replaces the **74C04s** on Boards 2 and 4. Here you'll use it three ways:
as logic, as an amplifier, and as a radio-frequency oscillator you can hear on an ordinary AM radio. It's your first
step into RF.

[← Quest 11](../beginner_side_quest_11/README.md) · [All side quests](../beginner_side_quests.md) · [Quest 13 →](../beginner_side_quest_13/README.md)

## What you'll learn

* What an inverter (NOT gate) does, and what "unbuffered" (the **UB** in CD4069UB) means
* An RC oscillator at about 1 MHz, which is a radio frequency
* What a **carrier** is, and how switching it on and off (modulation) sends a tone to a radio

## Parts list

| Qty | Part | Source | Notes |
|---|---|---|---|
| 1 | CD4069UBE hex inverter | Kopski list, Jameco **894761** | Buy two extra for Quests 12–13 |
| 1 | 10 kΩ trimmer | Kopski list, Jameco **182837** | Tunes the RF oscillator |
| 1 | 100 pF ceramic | Kopski list, Jameco **2300855** (10-pack) | RF oscillator timing |
| 1 | 0.022 µF film | Kopski list, Jameco **2280015** | Audio oscillator timing |
| 1 | 0.1 µF ceramic | Kopski list, Jameco **15270** | Supply bypass |
| 1 | 1N4148 | Kopski list, Jameco **36038** | Gating diode |
| 1 | Red LED | Kopski list, Jameco **333973** | |
| assorted | 1 kΩ, 2.2 kΩ, 10 kΩ, 22 kΩ, 100 kΩ, 220 kΩ, 1 MΩ | Resistor kit | |
| 1 | AM (medium-wave) radio | Any cheap portable AM radio | |
| — | 5 V and 12 V from Quest 4, breadboard, meter | | |

## Background

* Same pinout as the CD40106 (Quest 8): pin 14 +V, pin 7 0 V; inverters 1→2, 3→4, 5→6, 9→8, 11→10, 13→12.
  Tie unused inputs to 0 V.
* The CD4069**UB** is *unbuffered*: each inverter is just one pair of transistors. Biased in the middle with a resistor
  from output to input, it becomes a (crude) **linear amplifier**. That's what makes it good for crystal oscillators (Quest 13).
* **Two-inverter RC oscillator:** frequency f ≈ 1 / (2.2 × R × C). With C = 100 pF and R between 1 kΩ and 11 kΩ, it
  tunes roughly 0.4–4.5 MHz, which covers the AM broadcast band (530–1700 kHz).
* An AM radio tuned to your oscillator's frequency hears a **carrier**: the background hiss goes quiet. Switch the
  carrier on and off 1000 times a second and the radio plays a 1 kHz tone. That's amplitude modulation.

## Instructions

### Part A: logic and LED (12 V supply)

1. Power the chip (pin 14 to +12 V, pin 7 to 0 V, 0.1 µF bypass). Tie all unused inputs to 0 V.
2. Inverter 1: pin 1 through 100 kΩ to a jumper you can touch to 0 V or +12 V. Pin 2 → 2.2 kΩ → LED → 0 V.
   Input low = LED on; input high = LED off.

### Part B: the inverter as an amplifier

3. Remove the jumper and put 1 MΩ from pin 2 to pin 1. Measure pin 1 and pin 2: both sit near **half the supply**.
   The inverter has biased itself into its linear region, like Quest 9's transistor.

### Part C: RF oscillator (5 V supply)

4. Move the chip to +5 V. Build this with inverters 1 and 2:

| From | To |
|---|---|
| Pin 1 (input A) | 100 kΩ → node **X** |
| Pin 2 (output A) | **pin 3** (input B), and also 1 kΩ → 10 kΩ trimmer (as a variable resistor) → node **X** |
| Pin 4 (output B) | 100 pF → node **X**, and a 20–30 cm wire "antenna" |

5. Put the AM radio right next to the wire. Tune the radio to a quiet spot near 1000 kHz. Slowly turn the trimmer:
   at some point the hiss goes silent. That's your carrier. Move the radio's dial and follow it with the trimmer.
6. If your meter's Hz range goes to a few MHz, measure pin 4 and compare with the radio's dial.

### Part D: modulation, sending a tone

7. Build a second, audio-rate oscillator from inverters 3 and 4 with the same layout: pin 5 → 220 kΩ → node **Y**;
   pin 6 → pin 9, and pin 6 → 22 kΩ → **Y**; pin 8 → 0.022 µF → **Y**. Its output is pin 8, at about
   1 / (2.2 × 22 kΩ × 0.022 µF) ≈ 940 Hz. (Pins 9 and 5 are now used, so untie them from 0 V.)
8. Add a 1N4148 from pin 8, the audio oscillator's output (anode), to **pin 1** (band). When the audio output is high, it
   holds pin 1 high and stops the RF oscillator. The carrier turns on and off about 940 times a second.
9. Your AM radio now plays a tone. You've built a (very) small radio transmitter.

**Stay legal:** keep the antenna wire under about 30 cm. The signal then only reaches a metre or two, well inside
the FCC's Part 15 limits for unlicensed low-power devices. Don't add a long antenna.

## Record your results

| Measurement | Value |
|---|---|
| Part B: pin 1 and pin 2 voltage with 1 MΩ feedback | |
| Part C: lowest and highest frequency heard on the radio | |
| Part C: frequency on the meter (if it can) | |
| Part D: tone frequency (meter on the audio oscillator) | |

## Troubleshooting

* No carrier: check that the 100 pF goes to pin 4 (not 2). Turn the trimmer through its whole range while tuning the
  radio slowly. Try the radio at the low end of the dial.
* You hear the carrier at several dial positions: those are **harmonics** (2×, 3×...) of a square wave. Quest 14
  uses that on purpose.

## Going further

* Tune the radio to 2× and 3× your oscillator's frequency. Square waves are rich in odd harmonics.
* Kopski's Board 4 uses 74C04 inverters. Find them in the schematic. Are they used as logic or as amplifiers?

## References

* [**AoE3**](../bibliography.md#aoe3) Chapter 10 (Digital Logic: CMOS inverters), Chapter 7 (Oscillators: RC and logic-gate oscillators),
  Chapter 1 (the "AM radio" example and what a carrier is).
* [TI CD4069UB datasheet](../bibliography.md#cd4069ub) (including linear operation): https://www.ti.com/lit/ds/symlink/cd4069ub.pdf
* [All About Circuits](../bibliography.md#all-about-circuits-textbook): CMOS gate circuitry: https://www.allaboutcircuits.com/textbook/digital/chpt-3/cmos-gate-circuitry/
* [All About Circuits](../bibliography.md#all-about-circuits-textbook): Mixed-frequency AC signals (harmonics): https://www.allaboutcircuits.com/textbook/alternating-current/chpt-7/mixed-frequency-ac-signals/
* [**ARRL Handbook**](../bibliography.md#arrl-handbook), modulation chapter: https://www.arrl.org/arrl-handbook-reference
* YouTube: [W2AEW](../bibliography.md#w2aew) on amplitude modulation: https://www.youtube.com/results?search_query=w2aew+amplitude+modulation
* YouTube: CMOS inverter oscillator: https://www.youtube.com/results?search_query=cd4069+oscillator
