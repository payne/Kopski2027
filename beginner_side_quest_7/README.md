# Side Quest 7: Blinky, the two-transistor astable multivibrator

**Difficulty:** ★★☆☆☆  **Time:** 1–2 hours (plus optional soldering)  **Soldering:** optional
**Kopski connection:** the DC/DC converter on Board 1 starts with an oscillator. Every oscillator, from this
blinker to the 145–245 MHz sweeping LO in the RF module, works on the same idea: **positive feedback** plus a
time constant.

[← Quest 6](../beginner_side_quest_6/README.md) · [All side quests](../beginner_side_quests.md) · [Quest 8 →](../beginner_side_quest_8/README.md)

## What you'll learn

* How two transistor switches (Quest 6) and two RC timers (Quest 5) make an oscillator
* How to predict the blink rate: each half lasts about **0.69 × R × C**
* Why the supply voltage matters (reverse base–emitter breakdown)

## Parts list

| Qty | Part | Source | Notes |
|---|---|---|---|
| 2 | 2N3904 NPN | Kopski list, Jameco **38359** | |
| 2 | Red LED | Kopski list, Jameco **333973** | |
| 2 | 330 Ω | Resistor kit | Collector resistors |
| 2 | 47 kΩ | Resistor kit | Base resistors |
| 2 | 10 µF electrolytic, 16 V or more | **Buy** (electrolytic assortment) | |
| 2 | 4.7 µF electrolytic | Kopski list, Jameco **31000** | For a faster blink |
| — | 5 V supply (Quest 4), breadboard, meter | | |

## Circuit

The circuit is two copies of one "half", cross-connected. Here is one half:

```
  +5 V ── 330 Ω ── LED1 ──┬── Q1 collector            +5 V ── 47 kΩ (R2) ──┬── Q2 base
        (long lead to R)  │                                                │
                          └──(+) C1 10 µF (−)──────────────────────────────┘
  Q1 emitter ── 0 V
```

The other half is the mirror image: Q2's collector drives C2, and C2's − lead goes to **Q1's** base.

Every connection, as a checklist:

| From | To |
|---|---|
| +5 V | 330 Ω → LED1 (long lead to the resistor) → **Q1 collector** |
| +5 V | 330 Ω → LED2 → **Q2 collector** |
| +5 V | 47 kΩ (R2) → **Q2 base** |
| +5 V | 47 kΩ (R3) → **Q1 base** |
| Q1 collector | C1 **+** lead; C1 **−** lead → **Q2 base** |
| Q2 collector | C2 **+** lead; C2 **−** lead → **Q1 base** |
| Both emitters | 0 V |

## How it works

When Q1 switches on, its collector drops to 0 V. C1 passes that sudden drop to Q2's base, pulling it below 0 V,
so Q2 turns off. C1 then charges through R2 until Q2's base reaches 0.65 V, Q2 turns on, and the same thing
happens the other way round. Each half-cycle lasts about 0.69 × R × C = 0.69 × 47 kΩ × 10 µF ≈ 0.32 s.

**Why 5 V and not 12 V?** When a collector drops, the other transistor's base is pulled almost a full supply voltage
below 0 V. The 2N3904's base–emitter junction is only rated for 6 V in reverse. At 12 V it would break down
(it usually still works, but it slowly degrades the transistor and changes the timing). AoE discusses this.

## Instructions

1. Build the circuit on the breadboard, carefully following the connection table.
2. Power up. The LEDs should alternate about 1.5 times per second.
3. Count blinks for 30 seconds and work out the period. Compare with 2 × 0.69 × R × C.
4. Measure (meter on DC V) the voltage on each base. It jumps around, but you may see it go **negative**.
5. Replace both 10 µF with 4.7 µF. Predict, then measure the new rate.
6. Make it unequal: 10 µF for C1 and 4.7 µF for C2. One LED stays on longer (a different **duty cycle**).
7. Optional: solder it onto perfboard. Your first soldered circuit that *does* something.

## Record your results

| C1 | C2 | Predicted period (s) | Blinks in 30 s | Measured period (s) |
|---|---|---|---|---|
| 10 µF | 10 µF | 0.65 | | |
| 4.7 µF | 4.7 µF | | | |
| 10 µF | 4.7 µF | | | |

## Troubleshooting

* Both LEDs on, no blinking: a capacitor is in backwards or misplaced (check the table). Some circuits need a tiny
  nudge to start: briefly touch one base to 0 V.
* One LED never lights: that LED is backwards.

## Going further

* Replace one 47 kΩ base resistor with a 47 kΩ resistor in series with a 100 kΩ trimmer (Jameco **254036**) to adjust the rate.
* Make it fast (0.01 µF and 10 kΩ, a few kHz) and listen with the piezo from Quest 8 between one collector and 0 V.

## References

* **AoE3** Chapter 2 (transistor switches; reverse base–emitter breakdown) and Chapter 7 (Oscillators and Timers:
  relaxation oscillators).
* **LAoE** Chapters 4 and 5 (Transistors I and II).
* All About Circuits: Oscillator circuits: https://www.allaboutcircuits.com/textbook/semiconductors/chpt-9/oscillator-circuits/
* SparkFun: Transistors (has an astable example in the applications section): https://learn.sparkfun.com/tutorials/transistors
* YouTube: Afrotechmods / GreatScott! astable multivibrator:
  https://www.youtube.com/results?search_query=astable+multivibrator+two+transistors+explained
* YouTube: W2AEW on positive feedback and oscillators: https://www.youtube.com/results?search_query=w2aew+oscillator+basics
