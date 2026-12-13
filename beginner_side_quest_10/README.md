# Side Quest 10: Ramp generator, a mini sweep circuit

**Difficulty:** ★★★☆☆  **Time:** 2–3 hours  **Soldering:** optional
**Kopski connection:** this is a small cousin of **Board 2, the sweep generator**. A spectrum analyzer tunes its
oscillator with a voltage that rises in a straight line (a **ramp** or **sawtooth**), then snaps back and starts again.
The snap-back also produces the scope's trigger pulse. You'll build exactly that idea here, slowly enough to watch on a multimeter.

[← Quest 9](../beginner_side_quest_9/README.md) · [All side quests](../beginner_side_quests.md) · [Quest 11 →](../beginner_side_quest_11/README.md)

## What you'll learn

* A transistor **current source**: a constant current, whatever the voltage
* Constant current into a capacitor gives a **straight-line** ramp (compare with Quest 5's curved RC charge)
* Automatic reset with a Schmitt trigger (Quest 8) and a transistor switch (Quest 6): a sawtooth oscillator

## Parts list

| Qty | Part | Source | Notes |
|---|---|---|---|
| 1 | 2N3906 PNP | Kopski list, Jameco **178618** | Current source |
| 1 | 2N3904 NPN | Kopski list, Jameco **38359** | Reset switch |
| 2 | 1N4148 | Kopski list, Jameco **36038** | Sets the current-source reference |
| 1 | CD40106BE | Kopski list, Jameco **893179** | The one from Quest 8 is fine |
| 1 | 100 µF electrolytic | **Buy** (assortment) | Slow ramp |
| 1 | 10 µF electrolytic | **Buy** (assortment) | Faster ramp |
| 1 | 0.1 µF ceramic | Kopski list, Jameco **15270** | Supply bypass |
| assorted | 100 Ω, 3.3 kΩ, 4.7 kΩ, 6.8 kΩ, 10 kΩ | Resistor kit | |
| 1 | Piezo element (from Quest 8) | | Clicks on each reset, like Kopski's trigger pulse |
| — | 12 V supply, breadboard, meter, stopwatch | | |

## How the current source works

```
  +12 V ──┬──────────────┬
          │              │
       1N4148         R_E 6.8 kΩ
          │              │
       1N4148            E
          │                2N3906
          ├───────────── B
          │              C ────────┬──────────── RAMP (meter + here)
        10 kΩ                      │ +
          │                      100 µF
  0 V ────┴────────────────────────┴──────────── 0 V
```

The two diodes hold the 2N3906's base about 1.3 V below +12 V. The emitter sits one diode drop (0.65 V) above the
base, so there's about 0.65 V across R_E, whatever the collector is doing. The current is therefore
**I ≈ 0.65 V / R_E ≈ 0.1 mA**, and it flows into the capacitor at a constant rate:

**ramp speed = I / C = 0.1 mA / 100 µF ≈ 1 V per second.**

(The diodes also cancel the transistor's own 0.65 V drop as temperature changes. AoE likes this trick.)

## Instructions

### Part A: manual ramp

1. Build the current source. Short the capacitor with a jumper (through 100 Ω, to protect the capacitor) to start at 0 V.
2. Remove the short, start the stopwatch, and read the ramp voltage every 2 seconds. It should climb about
   1 V/s in a straight line, until it runs out of room at about 10–11 V.
3. Change R_E to 3.3 kΩ. The ramp should go twice as fast.
4. Plot your readings next to Quest 5's RC curve. One is straight, the other is curved.

### Part B: automatic reset (sawtooth oscillator)

5. Add the CD40106 (pin 14 → +12 V, pin 7 → 0 V, 0.1 µF bypass, **unused inputs 5, 9, 11, 13 → 0 V**).
6. Connect: RAMP → pin 1. Pin 2 → pin 3. Pin 4 → 4.7 kΩ → 2N3904 base. 2N3904 emitter → 0 V.
   2N3904 collector → 100 Ω → RAMP. Piezo from pin 4 to 0 V.
7. Power up with R_E = 6.8 kΩ and the 100 µF. The ramp climbs until it hits the Schmitt's upper threshold
   (several volts at 12 V supply). Pin 4 goes high, the 2N3904 dumps the capacitor through 100 Ω, the voltage falls
   below the lower threshold, and pin 4 goes low again. **Click.** Then it ramps again.
8. Watch the meter climb and drop. Measure the top and bottom voltages and time several cycles.
9. Swap to 10 µF: about ten times faster, a click several times a second. With 1 µF (buy or borrow) it becomes a buzz.

## Record your results

| t (s) | Ramp V, R_E = 6.8 kΩ | Ramp V, R_E = 3.3 kΩ |
|---|---|---|
| 0 | | |
| 2 | | |
| 4 | | |
| 6 | | |
| 8 | | |
| 10 | | |

| Sawtooth | Bottom V | Top V | Period (s) | Predicted period = C × (Top − Bottom) / I |
|---|---|---|---|---|
| 100 µF | | | | |
| 10 µF | | | | |

## Troubleshooting

* Ramp is curved, not straight: the transistor is in backwards (2N3906: E B C with the flat face toward you), or R_E
  is too small and the transistor is running out of headroom.
* Never resets: check the CD40106 power pins and that pin 2 really goes to pin 3.
* Resets constantly at a low voltage: the 2N3904's collector and emitter are swapped.

## Going further

* Read Kopski's Board 2 description (Part 1). Find the ramp capacitor, the current source, the reset and the trigger
  output. Which trimmers set the sweep width and offset?
* Replace R_E with a 4.7 kΩ resistor plus a 10 kΩ trimmer in series. Now you have a "sweep speed" control.

## References

* **AoE3** Chapter 2 (Bipolar Transistors): transistor current sources, and the ramp generator made from a current
  source and a capacitor. Chapter 7: sawtooth and relaxation oscillators.
* **LAoE** Chapter 5 (Transistors II): current sources.
* All About Circuits experiment: Current mirror (a related current source): https://www.allaboutcircuits.com/textbook/experiments/chpt-5/current-mirror/
* 2N3906 datasheet: https://www.onsemi.com/pdf/datasheet/2n3906-d.pdf
* TI CD40106B datasheet: https://www.ti.com/lit/ds/symlink/cd40106b.pdf
* YouTube: W2AEW current sources: https://www.youtube.com/results?search_query=w2aew+current+source
* YouTube: sawtooth generator with a constant current source: https://www.youtube.com/results?search_query=constant+current+sawtooth+generator+transistor
* Kopski Part 1 (sweep generator): `Part1_Page29_Kopski_Spectrum_Analyzer_EN-1996-09.pdf`
