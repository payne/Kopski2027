# Side Quest 16: Hear the atomic clock, a WWV receiver (SA602AN + LM386)

**Difficulty:** ★★★☆☆  **Time:** 3–4 hours  **Soldering:** recommended
**Kopski connection:** Board 3's second SA602 converts its signal down to audio-range frequencies, just like this
receiver. You'll also learn the practical side of RF: short leads, bypassing, and keeping the oscillator away from the input.

[← Quest 15](../beginner_side_quest_15/README.md) · [All side quests](../beginner_side_quests.md) · [Quest 17 →](../beginner_side_quest_17/README.md)

## What you'll learn

* What a **direct-conversion** receiver is: a mixer whose LO is right at the signal frequency, so the difference
  frequency is *audio*
* Connecting modules together: the Quest 14 LO, the Quest 15 mixer and the Quest 11 audio amplifier
* Listening to WWV's ticks and time announcements on a receiver you built

## Parts list

| Qty | Part | Source | Notes |
|---|---|---|---|
| 1 | SA602AN + 8-pin socket | Kopski list, Jameco **1367795** | |
| 1 | 10 MHz module (Quest 14) | Jameco **27887** | The LO |
| 1 | LM386 module (Quest 11) | | Gain 200 (10 µF on pins 1–8) |
| 1 | 78L05 + 1 µF + 0.1 µF | Kopski list, Jameco **51182**, **33662**, **15270** | Powers the SA602 and the can from the 9 V battery |
| 2 | 0.001 µF ceramic | Kopski list, Jameco **15190** | Antenna and LO coupling |
| 2 | 0.1 µF ceramic | Kopski list, Jameco **15270** | Bypass, pin 2 |
| 1 | 0.022 µF film | Kopski list, Jameco **2280015** | Audio low-pass across pins 4–5 |
| 1 | 10 µF electrolytic | **Buy** (assortment) | Audio coupling to the LM386 |
| 1 | 1 kΩ, 68 Ω | Resistor kit | LO attenuator (as in Quest 15) |
| 1 | 1 kΩ trimmer (RF gain) | Kopski list, Jameco **253982** (buy one extra) | Optional, between the antenna and pin 1 |
| 1 | 9 V battery + snap | Jameco **109154** | |
| 1 | Antenna: 5–15 m of any insulated wire, outdoors or along a ceiling | **Buy** or scrounge | |
| 1 | Speaker or headphones | From Quest 11 | |
| 1 | Small perfboard | Jameco **2125051** | |

## Background

* In Quest 15 you mixed 10 MHz with 3.58 MHz and got 6.42 MHz. Now mix 10 MHz (your can) with WWV's 10 MHz:
  the difference is a few hundred Hz. That's **audio**. Pass it to the LM386 and you hear it.
* Your can isn't exactly 10 MHz (Quest 14 measured its error). WWV's carrier therefore comes out as a whistle at the
  difference frequency, and WWV's audio (ticks, tones and voice) comes out shifted by the same amount. If your can is
  within a few tens of Hz, the voice is easy to understand. If it's hundreds of Hz off, the ticks are clear but the voice
  sounds odd. (Quest 17 adds a way to fine-tune the LO.)
* The 0.022 µF across pins 4–5 works with the SA602's 1.5 kΩ output resistors to roll off audio above about 2–3 kHz,
  which cuts hiss.

## Circuit

![Schematic for Quest 16: Hear the atomic clock, a WWV receiver (SA602AN + LM386)](schematic.svg)

*Drawn with [schemdraw](https://schemdraw.readthedocs.io/) from [schematic.py](schematic.py). The text diagram below shows the same circuit.*

```
   9 V ──┬─────────────────────────────────────────────────────────► LM386 module +9 V
         │
         └─► 78L05 ── +5 V ──┬── SA602 pin 8 (0.1 µF to 0 V right at the pin)
                              └── 10 MHz can pin 14

   Antenna ── [1 kΩ trimmer: ends to antenna and 0 V, wiper ↓] ── 0.001 µF ── pin 1 (IN_A)
                                                     pin 2 (IN_B) ── 0.1 µF ── 0 V

   10 MHz can pin 8 ── 1 kΩ ──┬── 0.001 µF ── pin 6 (LO in)          pin 7: open
                             68 Ω
                              │                                       pin 3: 0 V
                             0 V
   pin 4 (OUT_A) ──┬── (+)10 µF ──► LM386 module input (its volume control)
                0.022 µF
   pin 5 (OUT_B) ──┘
```

## Breadboard layout

<!-- BEGIN generated:breadboard -->
![Breadboard layout for Quest 16: WWV receiver (breadboard trial)](breadboard.svg)

*Fritzing-style layout drawn from [breadboard.py](breadboard.py). A script checked it against the circuit: every lead lands on the right net. To make it in Fritzing, see [How to use these drawings](../beginner_side_quests.md#how-to-use-the-schematics-simulations-and-breadboard-drawings).*

<details><summary>Placement table (part by part)</summary>

| Part | Value / type | Holes |
|---|---|---|
| U2 | 78L05 | OUT → h3, GND → h4, IN → h5 |
| C5 | 1 µF | + lead → T+6, − lead → T-6 |
| U3 | 10 MHz | pin 1 at f8, notch to the left (pins 8–14 along row e) |
| RL1 | 1 kΩ | lead 1 → b14, lead 2 → b19 |
| RL2 | 68 Ω | lead 1 → a19, lead 2 → T-19 |
| CLO | 0.001 µF | lead 1 → c19, lead 2 → c26 |
| U1 | SA602AN | pin 1 at f24, notch to the left (pins 5–8 along row e) |
| CB | 0.1 µF | lead 1 → T+23, lead 2 → T-23 |
| C2 | 0.1 µF | lead 1 → j25, lead 2 → B-25 |
| VR | 1 kΩ RF gain | lead 1 → h18, wiper → h19, lead 3 → h20 |
| CIN | 0.001 µF | lead 1 → g19, lead 2 → g24 |
| CLP | 0.022 µF | lead 1 → h27, lead 2 → d27 |
| CO | 10 µF | + lead → i27, − lead → i31 |
| wire | black jumper | T-36 ↔ B-36 |
| wire | red jumper | j5 ↔ B+5 |
| wire | black jumper | j4 ↔ B-4 |
| wire | red jumper | f3 ↔ T+3 |
| wire | red jumper | a8 ↔ T+8 |
| wire | black jumper | j14 ↔ B-14 |
| wire | red jumper | a24 ↔ T+24 |
| wire | black jumper | j26 ↔ B-26 |
| wire | black jumper | j20 ↔ B-20 |
| BAT+ | 9 V battery + (red) | B+1 |
| BAT- | 9 V battery − (black) | B-1 |
| ANT | antenna wire | j18 |
| MODIN | LM386 module IN | j31 |
| MOD+ | LM386 module +9 V | B+35 |
| MOD- | LM386 module 0 V | B-35 |

</details>
<!-- END generated:breadboard -->

## Instructions

1. Build on the breadboard first, then solder onto perfboard once it works. Keep leads short, especially around pins 6 and 7
   (the LO), and keep the LO wiring away from the antenna wiring (pin 1). Leakage from the LO back to the antenna causes hum
   and noise.
2. **Power check:** 5 V at SA602 pin 8 and can pin 14; about 4.5 V at the LM386 output (pin 5) with no signal.
3. Connect the antenna, the LM386 and the speaker. Turn the volume up. You should hear hiss, and maybe some
   crackle (atmospheric noise). Touching pin 1 should make it louder.
4. Listen at a time when WWV on 10 MHz comes in well (usually daytime in North America; check your SDR first). You'll hear:
   * a whistle (the carrier difference),
   * **ticks every second**, a double tick at the start of each minute, and a 500 or 600 Hz tone during parts of each minute,
   * the **voice time announcement** just before each minute.
5. If it's very loud or distorted, turn the RF gain trimmer down.
6. Compare with your SDR tuned to WWV. Same ticks, at the same moment?

## Record your results

| Measurement | Value |
|---|---|
| DC on SA602 pins 1, 2, 4, 5, 6 | |
| Pitch of the whistle (if your meter's Hz range can measure it at the LM386 output) | |
| Was the voice understandable? | |
| Best time of day for 10 MHz at your location | |

## Troubleshooting

* Loud hum: the LO is reaching the antenna or the audio wiring, or there's a ground loop. Shorten wires; run from the
  battery only (no USB or mains supply).
* Only hiss: check the LO level at pin 6 (it should be a few hundred mV p-p), and check the band conditions with your SDR.
* Squealing: the LM386 is oscillating. See Quest 11's troubleshooting, and keep the LM386 input wiring short.
* An AM broadcast station underneath: direct-conversion receivers can detect strong AM stations directly. A simple tuned
  input circuit fixes it (Quest 17).

## Going further

* Replace the 10 MHz can with the SA602's own oscillator and a 10 MHz crystal plus a trimmer capacitor, so you can tune
  the LO onto WWV exactly (Quest 17 shows how).
* Use the 5 MHz or 15 MHz WWV signals: you'd need a 5 MHz or 15 MHz LO.

## References

* [NXP SA602A datasheet](../bibliography.md#sa602a) (Rev. 3): https://www.eg.bucknell.edu/~dkelley/eceg497/Datasheet_SA602A.pdf
* [G3OOU](../bibliography.md#g3oou), "Direct conversion receiver / product detector" (NE602 design notes, including layout advice): https://qsl.net/g3oou/dcreceiver.html
* [NIST WWV](../bibliography.md#nist-wwv) (broadcast format, what the ticks and tones mean): https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv
* [TI LM386 datasheet](../bibliography.md#lm386): https://www.ti.com/lit/ds/symlink/lm386.pdf
* [**AoE3**](../bibliography.md#aoe3) Chapter 1 (the AM radio example); [**AoE 2nd ed.**](../bibliography.md#aoe-2nd-ed) Chapter 13 (receivers and mixers).
* [**Experimental Methods in RF Design**](../bibliography.md#experimental-methods-in-rf-design) (ARRL): direct-conversion receivers: https://www.arrl.org/shop/Experimental-Methods-in-RF-Design/
* [**ARRL Handbook**](../bibliography.md#arrl-handbook), receivers chapter: https://www.arrl.org/arrl-handbook-reference
* [SolderSmoke blog](../bibliography.md#soldersmoke) (homebrew radio, many SA602 projects): https://soldersmoke.blogspot.com/
* YouTube: [Charlie Morris ZL2CTM](../bibliography.md#charlie-morris-zl2ctm): https://www.youtube.com/@CharlieMorrisZL2CTM
* YouTube: NE602 direct-conversion receivers: https://www.youtube.com/results?search_query=ne602+direct+conversion+receiver
