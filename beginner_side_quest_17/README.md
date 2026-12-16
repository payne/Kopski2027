# Side Quest 17: A 40-metre QRP CW receiver (SA602AN crystal VXO + LM386)

**Difficulty:** ★★★★☆  **Time:** one or two evenings  **Soldering:** yes
**Kopski connection:** uses the SA602's **internal oscillator** (the RF module's SA602s use theirs too), a trimmer
capacitor from the Kopski list (#134818), and #30 magnet wire from the Kopski list to wind a coil. It's also a real
ham-radio receiver: tuned to **7.030 MHz, the 40 m QRP CW calling frequency**, so you can listen to the low-power Morse
code that clubs like HBQRP love.

[← Quest 16](../beginner_side_quest_16/README.md) · [All side quests](../beginner_side_quests.md)

## What you'll learn

* The SA602's built-in **Colpitts crystal oscillator**, and how a trimmer capacitor "pulls" a crystal a little (a VXO)
* Winding a toroidal inductor and making a **tuned input circuit** (LC resonance) to keep out unwanted stations
* Putting it all together into a receiver you can use

## Parts list

| Qty | Part | Source | Notes |
|---|---|---|---|
| 1 | SA602AN + 8-pin socket | Kopski list, Jameco **1367795** | |
| 1 | **7.030 MHz crystal, HC-49** | **Buy**: QRP suppliers, e.g. https://kitsandparts.com/ or https://www.qrp-labs.com/ ; or Digi-Key/Mouser if stocked | Any crystal in the 40 m CW segment (7.000–7.125 MHz) works |
| 1 | 3.5–13 pF ceramic trimmer | Kopski list, Jameco **134818** (buy one extra) | Tuning (VXO) |
| 1 | 22 pF NP0 ceramic | **Buy** (ceramic assortment) | In parallel with the trimmer |
| 2 | 220 pF NP0 ceramic or silver mica | **Buy** | Oscillator feedback capacitors (see below) |
| 1 | 22 kΩ | Resistor kit | Optional, pin 7 to 0 V (helps the oscillator start) |
| 1 | **T37-2 or T50-2 toroid core** (red, iron powder) | **Buy**: https://kitsandparts.com/ | For the input coil |
| — | #30 enameled (magnet) wire | Kopski list, Jameco **2119363** | Plenty in the group's spool |
| 1 | 3.5–13 pF trimmer plus a 330 pF NP0 capacitor in parallel (about 335–345 pF) | Kopski list **134818**; **buy** the 330 pF | Input tuning (check the value with the toroid calculator) |
| 1 | 1 kΩ trimmer (RF gain) | Kopski list, Jameco **253982** | |
| — | 78L05, 0.001 µF, 0.1 µF, 0.022 µF, 10 µF, 9 V battery | As in Quest 16 | |
| 1 | LM386 module (Quest 11) and speaker or headphones | | Headphones are much better for weak CW |
| 1 | Antenna: a 40 m dipole, or at least 10 m of wire up high | Borrow from the club, or **buy** wire | |

## Background

* **Direct conversion for CW (Morse):** a CW transmitter sends an unmodulated carrier switched on and off. Mix it with an
  LO 600–800 Hz away and you hear a 600–800 Hz tone that keys on and off: dits and dahs.
* A fixed crystal LO only hears a few kHz around its frequency. Pulling the crystal with a series trimmer capacitor moves it
  a few hundred Hz to perhaps 1–2 kHz: a **VXO** (variable crystal oscillator). That's enough to sit on 7.030 MHz and tune
  across the QRP calling frequency.
* **SA602 Colpitts crystal oscillator:** a capacitor divider (pin 6 to pin 7, and pin 7 to 0 V) provides feedback, and the
  crystal (with a series capacitor) runs from pin 6 to 0 V. G3OOU's notes (references) give starting values of about
  150 pF for the feedback capacitors at 9 MHz and about 47 pF in series with the crystal. Scaled to 7 MHz, **220 pF** is a
  good start for each feedback capacitor. These are starting values: expect to experiment, and ask Ray.
* **The tuned input** (an inductor and capacitor resonating at 7.03 MHz) lets 40 m signals through and blocks strong
  AM broadcast stations, which a direct-conversion receiver otherwise picks up directly.

## Circuit

![Schematic for Quest 17: A 40-metre QRP CW receiver (SA602AN crystal VXO + LM386)](schematic.svg)

*Drawn with [schemdraw](https://schemdraw.readthedocs.io/) from [schematic.py](schematic.py). The text diagram below shows the same circuit.*

```
  OSCILLATOR (SA602 internal, crystal VXO)

  pin 6 ──┬── 220 pF ──┬── pin 7 ── 22 kΩ (optional) ── 0 V
          │            │
          │          220 pF
          │            │
          │           0 V
          └── crystal 7.030 MHz ──┬── 22 pF ──────────┬── 0 V
                                  └── 3.5–13 pF trim ─┘

  INPUT (tuned circuit on a toroid)

  Antenna ── 1 kΩ trimmer (RF gain) ── 3–4 turn link winding ─┐   (on the same toroid)
                                                       0 V ───┘
               main winding (about 19–20 turns on a T37-2: see the calculator)
               in parallel with 330 pF + the 3.5–13 pF trimmer, one end to 0 V
               3–4 turn output link ── 0.001 µF ── pin 1;  pin 2 ── 0.1 µF ── 0 V

  OUTPUT, POWER: exactly as Quest 16 (0.022 µF across pins 4–5, pin 4 → 10 µF → LM386; pin 3 → 0 V;
  pin 8 → 78L05 +5 V with 0.1 µF at the pin).
```

**Winding the toroid:** use https://toroids.info/ (or the AL value printed in the core's datasheet: about 4.0 nH per
turn² for a T37-2) to choose the turns. For example, about 19 turns on a T37-2 gives roughly 1.5 µH, which resonates at
7.03 MHz with about 340 pF. Each pass through the hole counts as one turn. Scrape the enamel off the wire ends (or burn it
off with a hot solder blob) before soldering.

## Instructions

1. **Oscillator first.** Build only the SA602 with its oscillator and power. Listen on your SDR at 7.030 MHz (CW mode):
   you should see a clean carrier. Turn the crystal trimmer and note how far it moves. If it doesn't start, add the
   22 kΩ, or change the feedback capacitors (try 150 pF or 330 pF).
2. **Audio next.** Add the 0.022 µF, the 10 µF and the LM386 module. With headphones on, touch pin 1: you should hear hiss.
3. **Antenna, no tuned circuit yet.** Connect the antenna through 0.001 µF to pin 1. In the evening you may hear CW and also
   AM broadcast stations mixed in.
4. **Add the tuned input.** Wind the toroid, add its capacitors, and adjust the input trimmer for the loudest band noise
   (hiss rises when the input is tuned to 7 MHz). The broadcast stations should fade.
5. **Listen.** Check the HBQRP and QRP ARCI schedules for activity, or listen in the evening or at weekends. Slowly tune the
   crystal trimmer across 7.030 MHz. Signals sound like tones of different pitches. You can check what you're hearing by
   tuning your SDR to the same frequency.

## Record your results

| Measurement | Value |
|---|---|
| Oscillator frequency, trimmer at both ends (SDR) | |
| Tuning range (Hz) | |
| Toroid: core, turns, measured or calculated µH | |
| Input capacitance for resonance | |
| Stations heard (time, call sign if you can copy it) | |

## Troubleshooting

* Oscillator won't start: check the crystal is a fundamental-mode 7 MHz crystal; add the 22 kΩ; try different feedback
  capacitors. Keep pin 6/7 wiring short.
* Loud hum or "microphonic" ringing when you tap the board: the LO is leaking into the antenna circuit or the audio. Shield or
  separate them; run from the battery only.
* Broadcast stations still audible: tune the input circuit better, or add a second tuned circuit (see EMRFD).

## Going further

* Get your ham licence and add a transmitter: many classic QRP transceivers start with exactly this receiver.
* Replace the crystal with an LC oscillator (the datasheet's Colpitts L/C tank) to tune the whole CW segment.
* Learn Morse code. The ARRL and the club can point you to practice resources.

## References

* [NXP SA602A datasheet](../bibliography.md#sa602a) (Rev. 3, Fig. 6 oscillator circuits): https://www.eg.bucknell.edu/~dkelley/eceg497/Datasheet_SA602A.pdf
* [G3OOU](../bibliography.md#g3oou), direct conversion receiver (NE602 starting values and layout advice): https://qsl.net/g3oou/dcreceiver.html
* [Toroid calculator and core data](../bibliography.md#toroids-info): https://toroids.info/
* [Toroid cores, crystals and small parts for hams](../bibliography.md#kits-and-parts): https://kitsandparts.com/
* [QRP ARCI](../bibliography.md#qrp-arci) (7.030 MHz QRP calling frequency, QRP operating events): https://www.qrparci.org/
* [ARRL band plan](../bibliography.md#arrl-band-plan): https://www.arrl.org/band-plan ; getting licensed: https://www.arrl.org/getting-licensed
* [**Experimental Methods in RF Design**](../bibliography.md#experimental-methods-in-rf-design) (ARRL): oscillators, VXOs, direct-conversion receivers, winding toroids:
  https://www.arrl.org/shop/Experimental-Methods-in-RF-Design/
* [**ARRL Handbook**](../bibliography.md#arrl-handbook), oscillators and receivers chapters: https://www.arrl.org/arrl-handbook-reference
* [**AoE3**](../bibliography.md#aoe3) Chapter 7 (crystal oscillators); Chapter 1 (LC resonance and tuned circuits).
* [SolderSmoke blog](../bibliography.md#soldersmoke): https://soldersmoke.blogspot.com/
* YouTube: [Charlie Morris ZL2CTM](../bibliography.md#charlie-morris-zl2ctm) (SA612 receivers, VXOs): https://www.youtube.com/@CharlieMorrisZL2CTM
* YouTube: [W2AEW](../bibliography.md#w2aew), winding toroids and LC resonance: https://www.youtube.com/results?search_query=w2aew+toroid+inductor
* YouTube: 40 m direct-conversion receiver builds: https://www.youtube.com/results?search_query=40m+direct+conversion+receiver+sa612+lm386
