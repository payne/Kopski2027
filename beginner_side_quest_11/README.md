# Side Quest 11: LM386 audio amplifier

**Difficulty:** ★★☆☆☆  **Time:** 2–3 hours  **Soldering:** yes (the finished module)
**Kopski connection:** not part of the analyzer, but it's the **listening tool** for the radio quests. You'll plug
it into the SA602 receivers in Quests 16 and 17. It's also a gentle introduction to IC amplifiers before the
analyzer's log amp (Board 4).

[← Quest 10](../beginner_side_quest_10/README.md) · [All side quests](../beginner_side_quests.md) · [Quest 12 →](../beginner_side_quest_12/README.md)

## What you'll learn

* Using an IC amplifier from its datasheet's "typical application" circuit
* Supply bypassing, output coupling capacitors, and the Zobel network (why there's a 10 Ω and a 0.047 µF on the output)
* Setting gain with one capacitor (×20 or ×200)

## Parts list

| Qty | Part | Source | Notes |
|---|---|---|---|
| 1 | **LM386N-1** audio amplifier, DIP-8 | **Buy** (Jameco, Digi-Key, Mouser) | Not on the Kopski list. Buy two. |
| 1 | 8-pin DIP socket | **Buy** | Lets you swap the chip |
| 1 | 10 kΩ trimmer (volume) | Kopski list, Jameco **182837** | Or buy a 10 kΩ panel pot with a knob (nicer) |
| 1 | 10 µF electrolytic | **Buy** (assortment) | Gain ×200 (pins 1–8) |
| 1 | 100 µF electrolytic | **Buy** (assortment) | Supply bypass |
| 1 | 220 µF electrolytic | **Buy** (assortment) | Output coupling to the speaker |
| 1 | 0.047 µF ceramic or film | **Buy** (assortment) | Zobel network |
| 1 | 0.1 µF ceramic | Kopski list, Jameco **15270** | Supply bypass |
| 1 | 10 Ω | Resistor kit | Zobel network |
| 1 | Small speaker, 8 Ω, 0.25–0.5 W | **Buy** | Or old headphones / earbuds (via the same 220 µF) |
| 1 | 9 V battery + snap | **Buy**; snap Jameco **109154** | The LM386N-1 is rated 4–12 V |
| 1 | Small perfboard | Jameco **2125051** | For the finished module |
| 1 | 3-pin male header | Kopski list, Jameco **2168211** | Input, 0 V, +9 V |

## Background

* **LM386 pinout** (DIP-8, notch up, pin 1 top left): 1 GAIN, 2 −IN, 3 +IN, 4 GND, 5 OUT, 6 +V, 7 BYPASS, 8 GAIN.
* With pins 1 and 8 open, the gain is 20 (26 dB). A 10 µF capacitor from pin 1 (+) to pin 8 raises it to 200 (46 dB).
* The output sits at half the supply (about 4.5 V), so the **220 µF** blocks the DC from the speaker.
* The 10 Ω + 0.047 µF "Zobel" network keeps the amplifier from oscillating at high frequencies.
* A radio receiver needs lots of audio gain, so the receivers in Quests 16–17 use gain = 200.

## Circuit (from the TI datasheet's typical application)

![Schematic for Quest 11: LM386 audio amplifier](schematic.svg)

*Drawn with [schemdraw](https://schemdraw.readthedocs.io/) from [schematic.py](schematic.py). The text diagram below shows the same circuit.*

```
                         +9 V ──┬──────────────┬─────────┐
                                │              │+        │
                              pin 6         100 µF     0.1 µF
                                │              │         │
                        ┌──── LM386 ────┐     0 V       0 V
  IN ── 10 kΩ trimmer   │               │
        (ends: IN, 0 V; │  3 +IN   OUT 5 ├──┬──(+)220 µF──── speaker ──── 0 V
         wiper → pin 3)─┤               │  │
                0 V ────┤  2 −IN        │ 10 Ω
                0 V ────┤  4 GND        │  │
                        │  1 ─(+)10µF─ 8 │ 0.047 µF
                        │  7 (open)     │  │
                        └───────────────┘ 0 V
```

## Breadboard layout

<!-- BEGIN generated:breadboard -->
![Breadboard layout for Quest 11: LM386 audio amplifier](breadboard.svg)

*Fritzing-style layout drawn from [breadboard.py](breadboard.py). A script checked it against the circuit: every lead lands on the right net. To make it in Fritzing, see [How to use these drawings](../beginner_side_quests.md#how-to-use-the-schematics-simulations-and-breadboard-drawings).*

<details><summary>Placement table (part by part)</summary>

| Part | Value / type | Holes |
|---|---|---|
| U1 | LM386 | pin 1 at f10, notch to the left (pins 5–8 along row e) |
| C1 | 100 µF | + lead → T+7, − lead → T-7 |
| C2 | 0.1 µF | lead 1 → T+8, lead 2 → T-8 |
| C3 | 10 µF (gain 200) | + lead → h8, − lead → c8 |
| VR | 10 kΩ volume | lead 1 → g4, wiper → g5, lead 3 → g6 |
| C4 | 220 µF | + lead → b13, − lead → b17 |
| RZ | 10 Ω | lead 1 → c13, lead 2 → c15 |
| CZ | 0.047 µF | lead 1 → a15, lead 2 → T-15 |
| wire | black jumper | T-26 ↔ B-26 |
| wire | red jumper | a12 ↔ T+12 |
| wire | black jumper | j11 ↔ B-11 |
| wire | black jumper | j13 ↔ B-13 |
| wire | blue jumper | g10 ↔ g8 |
| wire | blue jumper | d10 ↔ d8 |
| wire | green jumper | i5 ↔ i12 |
| wire | black jumper | j6 ↔ B-6 |
| SUP+ | +9 V (battery red) | T+1 |
| SUP- | 0 V (battery black) | B-1 |
| IN | IN (signal) | j4 |
| SPK+ | speaker | a17 |
| SPK- | speaker (other lead) | T-25 |

</details>
<!-- END generated:breadboard -->

## Instructions

1. Build it on the breadboard first, at gain 20 (leave the 10 µF out).
2. Check DC before connecting a signal: measure pin 5 to 0 V. It should be about half the supply (4–5 V).
3. **Signal source:** the Quest 8 tone oscillator through a ÷100 attenuator (100 kΩ / 1 kΩ, as in Quest 9), or a
   phone's headphone output (use a 3.5 mm plug breakout, and start with the phone's volume low).
   Connect it to the volume trimmer's top end; trimmer bottom end to 0 V; wiper to pin 3.
4. Turn up the volume. Listen. Measure the supply current (meter in series with the +9 V): it rises with volume.
5. Add the 10 µF between pins 1 (+) and 8. The gain jumps ×10. Reduce the volume to match.
6. Touch your finger to pin 3 at gain 200: you'll hear a loud hum. That's how sensitive the input is (and why the
   receivers need it).
7. **Solder the module** on a small perfboard with the DIP socket and a 3-pin header (IN, 0 V, +9 V). Label it.

## Record your results

| Measurement | Gain 20 | Gain 200 |
|---|---|---|
| Pin 5 DC voltage | | |
| Idle supply current | | |
| Supply current at loud volume | | |

## Troubleshooting

* Motorboating (a putt-putt sound) or squealing: add or move the 100 µF and 0.1 µF closer to pin 6; check the Zobel network.
* Loud hum all the time: the input is floating. Make sure the trimmer's bottom end goes to 0 V.
* Distorted sound: the battery is low, or the input is too large. Turn the volume down.

## Going further

* Use pin 7: a 10 µF from pin 7 to 0 V improves the hum rejection when powered from a noisy supply.
* Build the "bass boost" variant from the TI datasheet.

## References

* [TI LM386 datasheet](../bibliography.md#lm386) (typical applications, gain settings): https://www.ti.com/lit/ds/symlink/lm386.pdf
* [**AoE3**](../bibliography.md#aoe3) Chapter 2: push-pull output stages (what's inside the LM386); Chapter 1 for coupling capacitors.
* [**ARRL Handbook**](../bibliography.md#arrl-handbook), audio amplifier and receiver chapters: https://www.arrl.org/arrl-handbook-reference
* YouTube: LM386 build and explanation: https://www.youtube.com/results?search_query=lm386+audio+amplifier+explained
* YouTube: [GreatScott!](../bibliography.md#greatscott) audio amplifiers: https://www.youtube.com/results?search_query=greatscott+audio+amplifier+lm386
