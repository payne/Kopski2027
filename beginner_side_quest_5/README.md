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

```
  +5 V ──o  o──── 100 kΩ ────┬──── (meter + probe here)
     jumper "switch"         │ +
                           100 µF
                             │
  0 V ───────────────────────┴──── (meter − probe here)
```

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

* **AoE3** Chapter 1: capacitors, RC circuits, "V(t) = V(1 − e^(−t/RC))", and differentiators/integrators.
* **LAoE** Chapter 2 (RC circuits).
* SparkFun: Capacitors: https://learn.sparkfun.com/tutorials/capacitors
* All About Circuits: Capacitor transient response: https://www.allaboutcircuits.com/textbook/direct-current/chpt-16/capacitor-transient-response/
* All About Circuits: Voltage and current calculations (RC): https://www.allaboutcircuits.com/textbook/direct-current/chpt-16/voltage-current-calculations/
* YouTube: Afrotechmods capacitors: https://www.youtube.com/results?search_query=afrotechmods+capacitors
* YouTube: W2AEW RC time constant: https://www.youtube.com/results?search_query=w2aew+rc+time+constant
