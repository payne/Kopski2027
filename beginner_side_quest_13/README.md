# Side Quest 13: Crystal oscillator (CD4069UB + 3.58 MHz crystal), and seeing RF

**Difficulty:** ★★★☆☆  **Time:** 2–3 hours (plus setting up the SDR)  **Soldering:** optional
**Kopski connection:** the analyzer's RF module has oscillators, and its calibrator uses a crystal-controlled 10 MHz
source (Quest 14). Here you'll build a crystal oscillator yourself, and set up a software-defined radio (SDR) that lets
you **see** signals on a screen. An SDR waterfall is a cousin of the spectrum analyzer you're building.

[← Quest 12](../beginner_side_quest_12/README.md) · [All side quests](../beginner_side_quests.md) · [Quest 14 →](../beginner_side_quest_14/README.md)

## What you'll learn

* What a quartz crystal does, and why crystal oscillators are so much more stable than RC ones
* The **Pierce** oscillator, the standard logic-gate crystal oscillator
* How to use an SDR to see a carrier and its harmonics

## Parts list

| Qty | Part | Source | Notes |
|---|---|---|---|
| 1 | CD4069UBE | Kopski list, Jameco **894761** | The one from Quest 12 |
| 1 | **3.579545 MHz crystal, HC-49** ("colorburst" crystal) | **Buy** (Jameco, Digi-Key, Mouser) | Cheap and common. Any crystal from 1 to 4 MHz works; adjust where the steps say 3.58 MHz. |
| 2 | 22 pF or 33 pF ceramic, NP0 | **Buy** (ceramic assortment) | Load capacitors |
| 1 | 1 MΩ | Resistor kit | Bias resistor |
| 1 | 2.2 kΩ | Resistor kit | Limits the drive to the crystal |
| 1 | 0.1 µF ceramic | Kopski list, Jameco **15270** | Supply bypass |
| 1 | **RTL-SDR Blog V4** USB dongle with its antenna kit | **Buy**: https://www.rtl-sdr.com/v4/ (about $40) | Used in Quests 13–17 |
| — | Free SDR software: **SDR++** (https://www.sdrpp.org/) or SDR# (https://airspy.com/download/) | | |
| — | Alternative to the SDR: a shortwave radio with an SSB/BFO mode, or a ham-club member's receiver | | |
| — | 12 V and 5 V supply, breadboard, meter | | |

## Background

* A quartz crystal vibrates mechanically at one very precise frequency. In a circuit it behaves like an extremely
  sharp tuned circuit, so an oscillator built around it stays within a few parts per million (ppm) of its marked frequency.
  An RC oscillator (Quest 12) drifts by percent.
* **Pierce oscillator:** one unbuffered inverter biased into its linear region (Quest 12 Part B), with the crystal and two
  small capacitors from output back to input. The crystal and capacitors give the extra 180° phase shift for oscillation.
* A CMOS square wave contains odd **harmonics** (3×, 5×, 7×...) and, because it's never perfectly square, weaker
  even ones too. You'll see them on the SDR.

## Circuit

![Schematic for Quest 13: Crystal oscillator (CD4069UB + 3.58 MHz crystal), and seeing RF](schematic.svg)

*Drawn with [schemdraw](https://schemdraw.readthedocs.io/) from [schematic.py](schematic.py). The text diagram below shows the same circuit.*

```
             ┌─────────── 1 MΩ ───────────┐
             │                            │
  A ─────────┴── pin 1 ▷o pin 2 ──────────┴── 2.2 kΩ ──── B
  │             (inverter 1)                              │
  ├─────────────────────── crystal ───────────────────────┤
  │                                                       │
 22 pF                                                  22 pF
  │                                                       │
 0 V                                                     0 V

  Pin 2 → pin 3 (inverter 2 is a buffer). Pin 4 is the output: put a 10 cm wire on it as an "antenna".
  Pin 14 → supply, pin 7 → 0 V, 0.1 µF bypass, unused inputs (5, 9, 11, 13) → 0 V.
```

In words: the 1 MΩ goes from pin 1 to pin 2. The crystal goes from pin 1 to the far end of the 2.2 kΩ (whose other end
is pin 2). Each end of the crystal has a 22 pF capacitor to 0 V.

## Breadboard layout

<!-- BEGIN generated:breadboard -->
![Breadboard layout for Quest 13: CD4069UB 3.58 MHz crystal oscillator](breadboard.svg)

*Fritzing-style layout drawn from [breadboard.py](breadboard.py). A script checked it against the circuit: every lead lands on the right net. To make it in Fritzing, see [How to use these drawings](../beginner_side_quests.md#how-to-use-the-schematics-simulations-and-breadboard-drawings).*

<details><summary>Placement table (part by part)</summary>

| Part | Value / type | Holes |
|---|---|---|
| U1 | CD4069UB | pin 1 at f10, notch to the left (pins 8–14 along row e) |
| CB | 0.1 µF | lead 1 → T+9, lead 2 → T-9 |
| R1 | 1 MΩ | lead 1 → i10, lead 2 → g11 |
| XTAL | 3.579545 MHz crystal | lead 1 → g10, lead 2 → g6 |
| R2 | 2.2 kΩ | lead 1 → h11, lead 2 → h6 |
| CA | 22 pF | lead 1 → j10, lead 2 → B-10 |
| CC | 22 pF | lead 1 → j6, lead 2 → B-6 |
| wire | black jumper | T-24 ↔ B-24 |
| wire | red jumper | a10 ↔ T+10 |
| wire | black jumper | j16 ↔ B-16 |
| wire | black jumper | a11 ↔ T-11 |
| wire | black jumper | a13 ↔ T-13 |
| wire | black jumper | a15 ↔ T-15 |
| wire | black jumper | j14 ↔ B-14 |
| wire | green jumper | j11 ↔ j12 |
| SUP+ | +5 V (or +12 V) | T+1 |
| SUP- | 0 V | B-1 |
| ANT | pin 4: 10 cm wire antenna | g13 |

</details>
<!-- END generated:breadboard -->

## Instructions

### Part A: set up the SDR first

1. Install SDR++ (or SDR#) and the driver, following the RTL-SDR Blog quick-start guide (https://www.rtl-sdr.com/qsg).
2. Connect the antenna, tune to an FM broadcast station (88–108 MHz, mode WFM) and make sure you hear it.
3. Tune to the 49-metre shortwave band (5.9–6.2 MHz, mode AM) in the evening, or to WWV at 10.000 MHz (AM).
   This proves the SDR works at HF. The V4 tunes HF without extra hardware.

### Part B: build and see the oscillator

4. Build the circuit at **5 V**. Put the SDR antenna near (not touching) the output wire.
5. Tune the SDR to 3.5795 MHz in CW or USB mode. You should see a sharp spike on the spectrum, and a thin straight line
   on the waterfall, and hear a steady tone when you tune slightly off it.
6. If it doesn't start at 5 V, use **12 V**. The CD4069UB is faster at higher supply voltages.
7. Measure pin 4 with the meter's Hz range, if it reaches 4 MHz.
8. **Harmonics:** tune to 7.159, 10.739, 14.318 MHz and higher. How far up can you still see it?
9. **Stability:** watch the spike while you warm the crystal between your fingers. It barely moves (a few Hz).
   Compare: put your finger near Quest 12's RC oscillator. It jumps by kHz.

## Record your results

| Measurement | Value |
|---|---|
| Lowest supply voltage where it still starts | |
| Frequency shown on the SDR | |
| Frequency on the meter (if it can) | |
| Harmonics seen (MHz) | |
| Drift when warmed by your fingers | |

## Troubleshooting

* No signal: check the 1 MΩ (it biases the inverter; without it nothing works). Try 33 pF load capacitors, or 12 V.
* Signal at a strange frequency: the 2.2 kΩ may be too small or the crystal is oscillating on an overtone. Try 4.7 kΩ.
* SDR shows spikes everywhere: some are its own internal signals. Turn your oscillator off and on to be sure which one is yours.

## Going further

* The SDR waterfall *is* a spectrum display. Compare it with the Kopski analyzer: the SDR computes the spectrum with an
  FFT; Kopski sweeps an oscillator and mixes (Quest 15 shows mixing).
* Replace one 22 pF with the 3.5–13 pF trimmer (Jameco **134818**) in parallel with 15 pF, and watch the frequency
  shift a few hundred Hz as you turn it. That's "pulling" a crystal, used in Quest 17.

## References

* [**AoE3**](../bibliography.md#aoe3) Chapter 7 (Oscillators and Timers): quartz crystals and crystal oscillators, including the CMOS Pierce oscillator.
* [TI CD4069UB datasheet](../bibliography.md#cd4069ub): https://www.ti.com/lit/ds/symlink/cd4069ub.pdf
* [All About Circuits](../bibliography.md#all-about-circuits-textbook): Oscillator circuits: https://www.allaboutcircuits.com/textbook/semiconductors/chpt-9/oscillator-circuits/
* [RTL-SDR Blog V4](../bibliography.md#rtl-sdr-blog-v4) and quick-start guide: https://www.rtl-sdr.com/v4/, https://www.rtl-sdr.com/qsg
* [SDR++](../bibliography.md#rtl-sdr-blog-v4): https://www.sdrpp.org/
* [**Experimental Methods in RF Design**](../bibliography.md#experimental-methods-in-rf-design) (ARRL), oscillator chapter: https://www.arrl.org/shop/Experimental-Methods-in-RF-Design/
* YouTube: [W2AEW](../bibliography.md#w2aew) crystal oscillators: https://www.youtube.com/results?search_query=w2aew+crystal+oscillator
* YouTube: [W2AEW](../bibliography.md#w2aew) using an RTL-SDR: https://www.youtube.com/results?search_query=w2aew+rtl-sdr
* YouTube: [Ham Radio Crash Course](../bibliography.md#ham-radio-crash-course) (SDR set-up videos): https://www.youtube.com/@HamRadioCrashCourse
