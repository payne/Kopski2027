# Side Quest 6: The transistor as a switch

**Difficulty:** ★★☆☆☆  **Time:** 2 hours  **Soldering:** none
**Kopski connection:** the analyzer uses ten 2N3904s and three 2N3906s (Boards 1, 2 and 4 and the preamp).
Several of them work as switches: for example, the transistor that resets the sweep ramp on Board 2.

[← Quest 5](../beginner_side_quest_5/README.md) · [All side quests](../beginner_side_quests.md) · [Quest 7 →](../beginner_side_quest_7/README.md)

## What you'll learn

* How a small base current controls a big collector current (NPN 2N3904)
* "On" (saturated) versus "half on" (active), and how to **measure a transistor's current gain, hFE (β)**
* The PNP (2N3906) "high-side" switch
* A Darlington pair, built as a touch switch

## Parts list

| Qty | Part | Source | Notes |
|---|---|---|---|
| 2 | 2N3904 NPN | Kopski list, Jameco **38359** | Buy a second 10-pack |
| 1 | 2N3906 PNP | Kopski list, Jameco **178618** (10-pack, 7 spare) | |
| 2 | Red LED | Kopski list, Jameco **333973** | |
| assorted | 330 Ω, 1 kΩ, 10 kΩ ×2, 100 kΩ, 1 MΩ | Resistor kit | |
| — | 5 V supply (Quest 4), breadboard, meter | | |

## Background

* **2N3904 and 2N3906 pinout:** flat face toward you, leads down: **E B C** (emitter, base, collector).
* In an NPN transistor, current into the **base** lets a much larger current (β times larger, typically 100–300)
  flow from **collector** to **emitter**. The base–emitter junction is a diode, so the base sits about 0.65 V
  above the emitter when it conducts.
* As a **switch**, you give the base more current than it needs, so the transistor is fully on ("saturated"), with
  only about 0.1–0.2 V from collector to emitter.
* **Always** use a base resistor. Base straight to +5 V would burn out the base–emitter junction.

## Circuits

![Schematic for Quest 6: The transistor as a switch](schematic.svg)

*Drawn with [schemdraw](https://schemdraw.readthedocs.io/) from [schematic.py](schematic.py). The text diagram below shows the same circuit.*

```
  NPN low-side switch                        PNP high-side switch

  +5 V ── 330 Ω ──►|── C                     +5 V ──────────── E
                  LED    2N3904                         2N3906
  control ── 10 kΩ ──── B                    control ── 10 kΩ ── B
                         E ── 0 V                               C ── 330 Ω ──►|── 0 V
                                                                             LED
  control = +5 V → LED on                    control = 0 V  → LED on
  control = 0 V  → LED off                   control = +5 V → LED off
```

## Simulate it

<!-- BEGIN generated:falstad -->
**[▶ Open this circuit in the Falstad simulator](https://www.falstad.com/circuit/circuitjs.html?cct=%24%201%205e-06%2010.2%2050%205%2050%205e-11%0AR%20224%2032%20224%2016%200%200%2040%205%200%200%200.5%0Ar%20224%2032%20224%2096%200%20330%0A162%20224%2096%20224%20160%202%20default-led%201%200%200%200.01%0At%20176%20176%20224%20176%200%201%200%200%20200%20default%0Ag%20224%20192%20224%20208%200%200%0Ar%2096%20176%20176%20176%200%2010000%0AR%2032%20112%2032%2096%200%200%2040%205%200%200%200.5%0As%2032%20112%2096%20112%200%201%20false%0Aw%2096%20112%2096%20176%200%0Ar%2096%20176%2096%20240%200%20100000%0Ag%2096%20240%2096%20256%200%200%0AR%20544%2032%20544%2016%200%200%2040%205%200%200%200.5%0Aw%20544%2032%20544%2064%200%0At%20496%2080%20544%2080%200%20-1%200%200%20200%20default%0Ar%20544%2096%20544%20160%200%20330%0A162%20544%20160%20544%20224%202%20default-led%201%200%200%200.01%0Ag%20544%20224%20544%20240%200%200%0Ar%20416%2080%20496%2080%200%2010000%0AR%20352%2080%20352%2064%200%200%2040%205%200%200%200.5%0As%20352%2080%20416%2080%200%201%20false%0Ar%20416%2080%20416%20144%200%20100000%0Ag%20416%20144%20416%20160%200%200%0A)** (runs in your web browser, nothing to install).

Click a switch to set its control to +5 V (closed) or 0 V (open). The 100 kΩ resistors only stand in for you moving the control wire between the rails. Hover over each transistor to see its base current.

If the link doesn't open, go to https://www.falstad.com/circuit/circuitjs.html, choose **File → Import From Text**, and paste the contents of [falstad.txt](falstad.txt).
<!-- END generated:falstad -->

## Breadboard layout

<!-- BEGIN generated:breadboard -->
![Breadboard layout for Quest 6: NPN switch (top), PNP switch (bottom)](breadboard.svg)

*Fritzing-style layout drawn from [breadboard.py](breadboard.py). A script checked it against the circuit: every lead lands on the right net. To make it in Fritzing, see [How to use these drawings](../beginner_side_quests.md#how-to-use-the-schematics-simulations-and-breadboard-drawings).*

<details><summary>Placement table (part by part)</summary>

| Part | Value / type | Holes |
|---|---|---|
| R1 | 330 Ω | lead 1 → T+2, lead 2 → a2 |
| LED1 | red LED | anode (+; on an LED, the long lead) → b2, cathode (−, band/flat side) → b6 |
| Q1 | 2N3904 | E → e4, B → e5, C → e6 |
| R2 | 10 kΩ | lead 1 → d5, lead 2 → d9 |
| Q2 | 2N3906 | E → f4, B → f5, C → f6 |
| R3 | 10 kΩ | lead 1 → g5, lead 2 → g9 |
| R4 | 330 Ω | lead 1 → h6, lead 2 → h10 |
| LED2 | red LED | anode (+; on an LED, the long lead) → i10, cathode (−, band/flat side) → i13 |
| wire | red jumper | T+20 ↔ B+20 |
| wire | black jumper | T-19 ↔ B-19 |
| wire | black jumper | a4 ↔ T-4 |
| wire | red jumper | j4 ↔ B+4 |
| wire | black jumper | j13 ↔ B-13 |
| SUP+ | +5 V from Quest 4 | T+1 |
| SUP- | 0 V | T-1 |
| CTRL1 | control (yellow): move to + or − rail | a9 |
| CTRL2 | control (yellow): move to + or − rail | j9 |

</details>
<!-- END generated:breadboard -->

## Instructions

### Part A: NPN switch

1. Build the NPN circuit. Use a jumper wire as the "control" and touch it to +5 V, then to 0 V. The LED switches.
2. With the LED on, measure: V_BE (base to emitter), V_CE (collector to emitter), and the voltage across each resistor.
3. Base current I_B = (voltage across 10 kΩ) / 10 kΩ. Collector current I_C = (voltage across 330 Ω) / 330 Ω.
   Note I_C / I_B. In saturation it's much less than β: the LED and 330 Ω, not the transistor, limit I_C.

### Part B: measuring β (hFE)

4. Change the base resistor to **1 MΩ** (control at +5 V). Now I_B ≈ (5 − 0.65) / 1 MΩ ≈ 4.4 µA, which is too small
   to saturate the transistor. The LED is dimmer.
5. Measure the voltage across 330 Ω to get I_C. **β ≈ I_C / I_B.** Check V_CE: it's now well above 0.2 V (active region).
6. Swap in a different 2N3904 from the bag. Is its β the same? (It won't be. AoE's advice: never design a circuit that
   needs a particular β. You'll see how in Quest 9.)
7. If your meter has an hFE socket, compare.

### Part C: PNP switch

8. Build the PNP circuit. Now the LED lights when the control goes to **0 V**. Measure V_EB and V_EC.

### Part D: Darlington touch switch

| From | To |
|---|---|
| +5 V | 330 Ω → LED (long lead to the resistor) → **both collectors** (Q1 C and Q2 C joined) |
| Touch wire A (bare end) | 100 kΩ → **Q1 base** |
| Q1 emitter | **Q2 base** |
| Q2 emitter | 0 V |
| Touch wire B (bare end) | +5 V |

9. Q1's emitter drives Q2's base, and both collectors go to the LED. The combined gain is β₁ × β₂, perhaps 20,000.
10. Bridge the bare ends of touch wires A and B with a damp finger. The LED lights through your skin's resistance!
    (The 100 kΩ protects Q1.) If the LED glows on its own, the circuit is picking up hum: add 1 MΩ from Q1's base to 0 V.

## Record your results

| Measurement | Part A (10 kΩ base) | Part B (1 MΩ base) | Part C (PNP) |
|---|---|---|---|
| V_BE (or V_EB) | | | |
| V_CE (or V_EC) | | | |
| I_B | | | |
| I_C | | | |
| I_C / I_B | | | |

## Troubleshooting

* LED never lights: transistor pins wrong (E-B-C, flat face toward you), or the LED is backwards.
* LED always on: collector and emitter swapped, or the base is floating near another wire.

## Going further

* Replace the LED with the piezo element from Quest 8 or a small relay (with a 1N4148 across the coil, band to +).
  The diode is needed for coils: find out why in AoE Chapter 1 (inductive kick).

## References

* [**AoE3**](../bibliography.md#aoe3) Chapter 2 (Bipolar Transistors): the transistor switch, the "transistor man" model, Darlington connection,
  and AoE's rule that a good design doesn't depend on β.
* [**LAoE**](../bibliography.md#laoe) Chapter 4 (Transistors I).
* [2N3904 datasheet](../bibliography.md#2n3904) (onsemi): https://www.onsemi.com/pdf/datasheet/2n3903-d.pdf
* [2N3906 datasheet](../bibliography.md#2n3906) (onsemi): https://www.onsemi.com/pdf/datasheet/2n3906-d.pdf
* [SparkFun](../bibliography.md#sparkfun-tutorials): Transistors: https://learn.sparkfun.com/tutorials/transistors
* [All About Circuits](../bibliography.md#all-about-circuits-textbook) experiment: Transistor as a switch: https://www.allaboutcircuits.com/textbook/experiments/chpt-5/transistor-as-a-switch/
* [All About Circuits](../bibliography.md#all-about-circuits-textbook): Active-mode operation (BJT): https://www.allaboutcircuits.com/textbook/semiconductors/chpt-4/active-mode-operation-bjt/
* YouTube: [W2AEW](../bibliography.md#w2aew) transistor switch: https://www.youtube.com/results?search_query=w2aew+transistor+switch
* YouTube: [GreatScott!](../bibliography.md#greatscott) transistors: https://www.youtube.com/results?search_query=greatscott+electronic+basics+transistor
