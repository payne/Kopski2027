# Side Quest 5: Capacitors and RC timing

**Difficulty:** ★☆☆☆☆  **Time:** 1–2 hours  **Soldering:** none
**Kopski connection:** the analyzer has about 60 capacitors. Every oscillator and filter in it depends on an
RC (or LC) time constant, and you'll need to read capacitor markings like "102" and "104" when sorting parts.

[← Quest 4](../beginner_side_quest_4/README.md) · [All side quests](../beginner_side_quests.md) · [Quest 6 →](../beginner_side_quest_6/README.md)

## What you'll learn

* What a capacitor stores, and the **RC time constant** τ = R × C
* That capacitor charging is *exponential*, not a straight line (you'll compare this with a straight-line ramp in Quest 10)
* How to read capacitor codes and polarity

## Parts list

| Qty | Part | Source | Notes |
|---|---|---|---|
| 1 | 100 µF electrolytic, 16 V or more | **Buy** (electrolytic assortment) | |
| 1 | 470 µF electrolytic | **Buy** (electrolytic assortment) | For the LED fade |
| 2 | 4.7 µF electrolytic | Kopski list, Jameco **31000** (10-pack) | |
| 1 each | 0.001 µF, 0.1 µF ceramic discs | Kopski list, Jameco **15190**, **15270** | For practising codes and the capacitance meter |
| 1 each | 1 kΩ, 10 kΩ, 100 kΩ | Resistor kit | |
| 1 | Red LED | Kopski list, Jameco **333973** | |
| — | 5 V supply from Quest 4, breadboard, meter, a clock or phone stopwatch | | |

## Background

* A capacitor stores charge. Through a resistor it charges like this: after **one τ (= R × C seconds)** it reaches
  63% of the supply; after 5τ it is essentially full (99%). Discharging, it falls to 37% after one τ.
* 100 kΩ × 100 µF = 10 seconds. That's slow enough to watch on a multimeter.
* **Codes:** "104" = 10 followed by 4 zeros, in **picofarads** = 100,000 pF = 0.1 µF. "102" = 1,000 pF = 0.001 µF
  (= 1 nF). "471" = 470 pF. Small values may just say "15" or "15J" (15 pF, ±5%).
* **Polarity:** electrolytics have a stripe with "−" signs on the negative lead, and the + lead is longer.
  Tantalums usually mark the **+** lead instead. Ceramic and film capacitors have no polarity.

## Circuit

![Schematic for Quest 5: Capacitors and RC timing](schematic.svg)

*Drawn with [schemdraw](https://schemdraw.readthedocs.io/) from [schematic.py](schematic.py). The text diagram below shows the same circuit.*

```
  +5 V ──o  o──── 100 kΩ ────┬──── (meter + probe here)
     jumper "switch"         │ +
                           100 µF
                             │
  0 V ───────────────────────┴──── (meter − probe here)
```

## Simulate it

<!-- BEGIN generated:falstad -->
**[▶ Open this circuit in the Falstad simulator](https://www.falstad.com/circuit/circuitjs.html?cct=%24%201%200.005%2010.2%2050%205%2050%205e-11%0Av%2032%20192%2032%2064%200%200%2040%205%200%200%200.5%0Aw%2032%2064%2096%2064%200%0As%2096%2064%20160%2064%200%201%20false%0Ar%20160%2064%20256%2064%200%20100000%0Ac%20256%2064%20256%20192%200%200.0001%200%200.001%0Aw%20256%20192%2032%20192%200%0A)** (runs in your web browser, nothing to install).

Click the switch to start charging, and hover over the capacitor to watch its voltage climb: 63% of 5 V (3.2 V) after one time constant, 10 seconds. To graph it, right-click the capacitor and choose **View in New Scope**.

If the link doesn't open, go to https://www.falstad.com/circuit/circuitjs.html, choose **File → Import From Text**, and paste the contents of [falstad.txt](falstad.txt).
<!-- END generated:falstad -->

## Breadboard layout

<!-- BEGIN generated:breadboard -->
![Breadboard layout for Quest 5: RC charging (100 kΩ, 100 µF)](breadboard.svg)

*Fritzing-style layout drawn from [breadboard.py](breadboard.py). A script checked it against the circuit: every lead lands on the right net. To make it in Fritzing, see [How to use these drawings](../beginner_side_quests.md#how-to-use-the-schematics-simulations-and-breadboard-drawings).*

<details><summary>Placement table (part by part)</summary>

| Part | Value / type | Holes |
|---|---|---|
| SW | jumper (the switch) | lead 1 → T+4, lead 2 → a4 |
| R | 100 kΩ | lead 1 → b4, lead 2 → b9 |
| C | 100 µF | + lead → c9, − lead → c12 |
| wire | black jumper | a12 ↔ T-12 |
| SUP+ | +5 V from Quest 4 | T+1 |
| SUP- | 0 V | T-1 |
| METER+ | meter + (red probe) | e9 |
| METER- | meter − (black probe) | T-15 |

</details>
<!-- END generated:breadboard -->

## Instructions

### Part A: read and measure capacitors

1. Read the code on each ceramic capacitor and write its value. Measure it with the meter's capacitance range.

### Part B: charging curve

2. Build the circuit. Short the capacitor with a jumper wire first so it starts at 0 V, then remove the short.
3. Connect the jumper "switch" to +5 V and start your stopwatch. Read the voltage every 5 seconds for 60 seconds.
4. **Discharge:** move the jumper from +5 V to 0 V (so the capacitor discharges through the 100 kΩ). Read every 5 s again.
5. Plot voltage against time. Mark 1τ = 10 s. Is the voltage about 3.2 V (63% of 5 V) at 10 s?

### Part C: LED fade

6. Charge the 470 µF capacitor from +5 V (through 100 Ω or straight from the supply rail: it's fine at 5 V),
   then disconnect it from the supply and connect it across a 1 kΩ + LED in series. Watch the LED fade.
   Why does it fade fastest at first?

### Part D: combinations

7. Put two 4.7 µF capacitors in parallel and measure (about 9.4 µF). Then in series (about 2.35 µF). Capacitors
   add the opposite way to resistors.

## Record your results

| t (s) | V charging | V discharging |
|---|---|---|
| 0 | | |
| 5 | | |
| 10 | | |
| 15 | | |
| 20 | | |
| 30 | | |
| 40 | | |
| 50 | | |
| 60 | | |

## Troubleshooting

* Voltage never reaches 5 V: the meter's 10 MΩ input is a load, and electrolytics leak a little. You'll see
  about 4.9 V. That's normal.
* The curve is faster than expected: electrolytics are often −20%/+80% from their marked value. Measure C first.

## Going further

* Repeat with 10 kΩ (τ = 1 s). You can no longer follow it by hand. You'll need an oscilloscope, or the idea of the
  next quests: make the circuit repeat itself.

## References

* [**AoE3**](../bibliography.md#aoe3) Chapter 1: capacitors, RC circuits, "V(t) = V(1 − e^(−t/RC))", and differentiators/integrators.
* [**LAoE**](../bibliography.md#laoe) Chapter 2 (RC circuits).
* [SparkFun](../bibliography.md#sparkfun-tutorials): Capacitors: https://learn.sparkfun.com/tutorials/capacitors
* [All About Circuits](../bibliography.md#all-about-circuits-textbook): Capacitor transient response: https://www.allaboutcircuits.com/textbook/direct-current/chpt-16/capacitor-transient-response/
* [All About Circuits](../bibliography.md#all-about-circuits-textbook): Voltage and current calculations (RC): https://www.allaboutcircuits.com/textbook/direct-current/chpt-16/voltage-current-calculations/
* YouTube: [Afrotechmods](../bibliography.md#afrotechmods) capacitors: https://www.youtube.com/results?search_query=afrotechmods+capacitors
* YouTube: [W2AEW](../bibliography.md#w2aew) RC time constant: https://www.youtube.com/results?search_query=w2aew+rc+time+constant
