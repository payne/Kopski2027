# Side Quest 14: 10 MHz marker (comb) generator, checked against WWV

**Difficulty:** ★★☆☆☆  **Time:** 2 hours  **Soldering:** recommended (you'll reuse it in Quests 15–16)
**Kopski connection:** this *is* the analyzer's **comb generator** (calibrator) in miniature: the same 10 MHz
oscillator can (Jameco #27887). In the finished analyzer it puts a "picket fence" of markers at 10, 20, 30 ... 100 MHz
across the screen so you can read frequencies. You'll see the same picket fence on your SDR, and check the can's accuracy
against the NIST atomic-clock station WWV.

[← Quest 13](../beginner_side_quest_13/README.md) · [All side quests](../beginner_side_quests.md) · [Quest 15 →](../beginner_side_quest_15/README.md)

## What you'll learn

* How to use a packaged crystal oscillator ("can")
* Why a square wave makes a **comb** of harmonics, and how Kopski uses them as frequency markers
* **Zero-beating** and frequency error in parts per million (ppm), using WWV as the reference

## Parts list

| Qty | Part | Source | Notes |
|---|---|---|---|
| 1 | 10.000 MHz CMOS oscillator, full can | Kopski list, Jameco **27887** | **Buy a second one** (only 32 in stock in Dec 2026) |
| 1 | 78L05 + capacitors, or your Quest 4 supply | Kopski list, Jameco **51182** | The can needs 5 V |
| 2 | 0.1 µF ceramic | Kopski list, Jameco **15270** | Bypass at the can; output coupling |
| 1 | 14-pin DIP socket (optional) | Kopski list, Jameco **112214** | The can fits a 14-pin DIP footprint (only 4 pins are present) |
| 1 | Small perfboard + 3-pin header | Jameco **2125051**, **2168211** | Makes a reusable "10 MHz module" |
| — | RTL-SDR from Quest 13, or a shortwave radio with SSB | | |

## Background

* **Full-can pinout** (looking at the pins, the sharp corner or dot marks pin 1): **pin 1** not connected (or
  enable on some makes), **pin 7** ground (and the metal case), **pin 8** output, **pin 14** +5 V.
  *Check the datasheet for your exact can before powering it.*
* The output is a 0–5 V square wave at 10 MHz. Its harmonics land at **20, 30, 40 ... 100 MHz and beyond**: a comb.
* **WWV** (Fort Collins, Colorado) transmits on 2.5, 5, 10, 15, 20 and 25 MHz, controlled by atomic clocks.
  It's the most accurate signal you can receive at home.
* A cheap can is accurate to about ±50–100 ppm. 100 ppm of 10 MHz is 1,000 Hz, which you can hear as a beat note
  against WWV.

## Instructions

### Part A: build

1. Wire: pin 14 → +5 V, pin 7 → 0 V, 0.1 µF from pin 14 to pin 7 *right at the can*. Pin 8 → 0.1 µF → a 10 cm wire.
2. Measure the supply current (about 10–30 mA) and, if your meter goes to 10 MHz, the frequency at pin 8.

### Part B: the comb

3. Put the SDR antenna near the wire. Tune to 10.000 MHz: a strong spike.
4. Tune to 20, 30, 40, 50 ... 100 MHz. Each harmonic is weaker. Note roughly how strong each is (the SDR shows dB).
5. **100.0 MHz** sits in the FM broadcast band, *between* stations (US FM channels end in odd tenths: 99.9, 100.1).
   You'll see your marker there, between two stations. This is exactly how the Kopski markers let you read a frequency
   off the screen: count the pickets.

### Part C: zero-beat against WWV

6. Move the can away from the SDR (or switch it off). Tune the SDR to WWV on **10.000 MHz**, mode AM. In daytime
   (or 5 MHz at night) you'll hear ticks every second and a voice announcing the time each minute.
7. Switch the can on, a metre or so from the SDR antenna. Zoom the waterfall in to show about ±2 kHz around 10 MHz.
   You'll see **two lines**: WWV's carrier and your can. In AM mode you hear a **whistle** whose pitch is the difference.
8. The difference in Hz ÷ 10 (MHz) = the can's error in **ppm**. Example: 400 Hz apart = 40 ppm.
9. Warm the can with your hand and watch the gap change.

## Record your results

| Measurement | Value |
|---|---|
| Supply current | |
| Harmonics visible on the SDR (up to what MHz?) | |
| Strength at 10 / 50 / 100 MHz (dB on SDR) | |
| Difference from WWV (Hz) | |
| Error (ppm) | |

## Troubleshooting

* No signal: check pins 7 and 14 (the can can be damaged by reversed power). Make sure you didn't use pin 1 as the output.
* Can't hear WWV: propagation varies. Try 5 MHz at night, 15 MHz at midday, or use a longer outdoor antenna.
* Two "WWV"s? You may also hear WWVH (Hawaii), a few milliseconds later and with a female voice.

## Going further

* Your SDR has its own error. The RTL-SDR Blog V4 uses a 1 ppm reference, so WWV checks the SDR too.
  In SDR++ you can enter a ppm correction once you've measured it.
* Read the Kopski comb generator circuit in Part 1. What does it add after the can, and why?

## References

* [**AoE3**](../bibliography.md#aoe3) Chapter 7: crystal oscillators and packaged oscillators (their stability in ppm).
* [NIST, Radio station WWV](../bibliography.md#nist-wwv): https://www.nist.gov/pml/time-and-frequency-division/time-distribution/radio-station-wwv
* [All About Circuits](../bibliography.md#all-about-circuits-textbook): Mixed-frequency AC signals (why square waves contain harmonics): https://www.allaboutcircuits.com/textbook/alternating-current/chpt-7/mixed-frequency-ac-signals/
* [**ARRL Handbook**](../bibliography.md#arrl-handbook), test equipment chapter (frequency markers and calibrators): https://www.arrl.org/arrl-handbook-reference
* [RTL-SDR quick-start guide](../bibliography.md#rtl-sdr-blog-v4) (ppm correction): https://www.rtl-sdr.com/qsg
* YouTube: [W2AEW](../bibliography.md#w2aew) harmonics of a square wave on a spectrum analyzer: https://www.youtube.com/results?search_query=w2aew+square+wave+harmonics+spectrum
* YouTube: receiving WWV: https://www.youtube.com/results?search_query=receive+wwv+10+mhz+sdr
* [Kopski Part 1](../bibliography.md#kopski-part-1) (comb generator): `Part1_Page29_Kopski_Spectrum_Analyzer_EN-1996-09.pdf`
