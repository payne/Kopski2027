# Kopski Hobby Spectrum Analyzer (HSA): 12-Month Build Plan

A beginner's step-by-step plan for building Bob Kopski's (K3NHI) *100 MHz Hobby Spectrum Analyzer*
with the HBQRP club in 2027. Parts are listed in [PARTS_MANIFEST.md](PARTS_MANIFEST.md).

## 0. The source articles

The design ran in *Electronics Now* in three parts. All three issues are free on World Radio History:

| Part | Issue | What it covers | PDF |
|---|---|---|---|
| 1 | Sept 1996, p. 29 (PDF page 29 of `Part1_Page29_Kopski_Spectrum_Analyzer_EN-1996-09.pdf`) | How it works, block diagram, **all schematics and parts lists** | https://www.worldradiohistory.com/Archive-Radio-Electronics/90s/1996/EN-1996-09.pdf |
| 2 | Oct 1996, p. 55 (**PDF page 49** of `Part2_Page55_Kopski_Spectrum_Analyzer_EN-1996-10.pdf`) | Building and bench-testing each board | https://www.worldradiohistory.com/Archive-Radio-Electronics/90s/1996/EN-1996-10.pdf |
| 3 | Nov 1996, p. 50 (PDF page 44 of `Part3_Page50_Kopski_Spectrum_Analyzer_EN-1996-11.pdf`) | Testing the boards together, the cabinet, final alignment, how to use it | https://www.worldradiohistory.com/Archive-Radio-Electronics/90s/1996/EN-1996-11.pdf |

> **You need Part 1.** The October article tells you how to *build* each board, but the schematics
> and parts lists are in September. All three issues are in this folder.

A builder's log with photos: Randy's Bench, https://randysbench.wordpress.com/2014/10/26/100mhz-hobby-spectrum-analyzer/

## 1. Does Ray's order make sense?

**Yes. It matches the article, but your notes seem to be missing one board, the log amplifier.**

The HSA has **four boards** (Part 1, Fig. 1):

```
 8xAA (12 V) ──► [1 DC/DC converter & regulators] ──► +5 V, V+ (5–7 V), +33 V to everything
                                                │
 [2 Sweep generator] ── LO sweep (4–30 V) ──►  [3 RF module] ── beat signal ──► [4 Log amplifier] ──► scope Y input
        │                                       NE602 #1: up-converter, LO swept 145–245 MHz
        └── trigger pulse ──► scope trigger     145 MHz band-pass filter
                                                NE602 #2: 2nd converter, fixed LO at 145 MHz
                                                preamp (2× 2N3906) + 10 MHz comb (calibrator)
```

| Ray's step (your notes) | Board in the article | Comment |
|---|---|---|
| 1. DC power | DC/DC converter & regulators (Fig. 3/6) | Right first step. Every other board needs it to be tested, and it is the simplest. |
| 2. Sweep generator | Sweep circuit (Fig. 4/8) | It is tested on its own. The RF module needs its sweep voltage before it can do anything useful. |
| 3. RF with NE602 | RF circuit module (Fig. 2/9) | Has **two** NE602s (mixer/oscillators), so buy two per builder plus spares. |
| 4. RF amplifier | Most likely the **preamplifier** (Fig. 10) and/or the **log amplifier** (Fig. 5/7) | Strictly speaking, neither one is an "RF" amplifier. They amplify the low-frequency beat (0 to ~100 kHz) after the second mixer. The log amplifier is a whole board and is missing from the notes. **Ask Ray whether step 4 means the log amp.** |

The article builds the boards in a different order: **DC/DC → log amp → sweep → RF module.**
Both orders work, because each board is tested on its own with a bench supply before anything is
connected together. Ray's order follows the signal from the oscillator to the display, which is a good
way to learn. This plan uses Ray's order with the log amp added as step 4b.

Also from your notes: "Janeco" is almost certainly **Jameco Electronics** (jameco.com). The
original Signetics NE602 is discontinued. Look for **NE602AN / SA602AN / SA612AN** in the 8-pin DIP
package (the "N" suffix means DIP). These are drop-in equivalents.

## 2. Tools and test equipment

The article's alignment list (Part 1, p. 29), plus what a beginner needs:

| Item | Needed for | Notes |
|---|---|---|
| Temperature-controlled soldering iron, fine conical/chisel tip | Everything | 25–60 W station. AoE3 App. L "Workbench Instruments and Tools" |
| Solder (63/37 or 60/40 rosin core, 0.020–0.031"), flux pen, solder wick, flux remover | Everything | The article says to clean flux and inspect with a loupe |
| Flush cutters, needle-nose pliers, wire strippers, tweezers, 10× loupe | Everything | |
| **DMM** (digital multimeter) | Every board | Measures voltage and current, and checks resistance and continuity |
| **Adjustable DC bench supply, 0–15 V**, with a current meter | Every board | The article raises the voltage slowly from 0 while watching the current. This is the most important habit in the whole build |
| **Oscilloscope** with triggered sweep and an external-trigger input | Boards 2, 4, 3; the finished HSA | It becomes the HSA's display. Any cheap one-channel scope works; two channels helps. The club may share one |
| **Audio/function generator** (~10 kHz sine, 1 mV to 1 V) | Log amp test | A cheap DDS module or a phone app plus an attenuator also works |
| **145 MHz signal source** | IF alignment (Part 3) | A 2 m ham handheld on low power, into a dummy load placed *near* the filter. The club's licensed hams can provide this |
| Hobby saw / shear, drill + #50 and #60 bits, 1/8" bit for countersinking, files | RF chassis (copper-clad), cabinet | |
| Plastic alignment tool (non-metallic screwdriver) | Trimmer capacitors | A metal screwdriver detunes the circuit |

## 3. Background reading, per phase

*The Art of Electronics* (AoE) chapter titles differ by edition. Check the index for the terms in **bold**.

- **AoE3** (3rd ed., 2015): Ch 1 Foundations · Ch 2 Bipolar Transistors · Ch 4 Operational Amplifiers ·
  Ch 6 Filters · Ch 7 Oscillators and Timers · Ch 8 Low-Noise Techniques · Ch 9 Voltage Regulation and Power
  Conversion · Ch 10 Digital Logic · Ch 12 Logic Interfacing · App. L Workbench Instruments · App. O The Oscilloscope.
- **AoE2** (2nd ed., 1989, the one most likely on Internet Archive): Ch 1 Foundations · Ch 2 Transistors ·
  Ch 4 Feedback and Op-Amps · Ch 5 Active Filters and Oscillators · Ch 6 Voltage Regulators and Power Circuits ·
  Ch 8 Digital Electronics · Ch 9 Digital Meets Analog · **Ch 13 High-Frequency and High-Speed Techniques**
  (RF amplifiers, **mixers**, **superheterodyne** receivers. AoE3 moved most of this material out of the main book).
- Companion lab book for beginners: *Learning the Art of Electronics* (Hayes & Horowitz, 2016). It works
  through AoE's ideas with hands-on breadboard labs and fits this project well.
- Free textbook: All About Circuits, https://www.allaboutcircuits.com/textbook/
- Free soldering guide: Adafruit, https://learn.adafruit.com/adafruit-guide-excellent-soldering
- Free oscilloscope and RF videos: W2AEW's YouTube channel, https://www.youtube.com/@w2aew
  (beginner-friendly, ham-radio oriented. Search there for "oscilloscope basics" and "mixer").
- Free overview of spectrum analyzers: Keysight Application Note 150, *Spectrum Analysis Basics* (search the title).
- Wikipedia overviews: [Superheterodyne receiver](https://en.wikipedia.org/wiki/Superheterodyne_receiver),
  [Spectrum analyzer](https://en.wikipedia.org/wiki/Spectrum_analyzer).

---

## 4. Step-by-step plan (12 monthly meetings)

Each step lists what to **learn**, **build**, and **test**, and the "done" check. "Between meetings"
means homework you can do at your own bench.

### Meeting 1: Kickoff, tools, ordering parts, learning to solder
- **Learn:** Read Part 1 (Sept) all the way through, even if most of it doesn't make sense yet. Learn the
  resistor color code and capacitor markings (e.g. "102" = 1000 pF = 0.001 µF). Ohm's law, voltage dividers.
  AoE Ch 1, opening sections (voltage, current, resistors, **voltage dividers**).
- **Build:** A practice kit or a scrap of perfboard: solder 20 resistors and remove 5 with wick.
- **Do:** Order parts as a group (see the manifest). Order **spares**: 2× ICs, extra trimmers, extra 1N4148s.
- **Done when:** Your joints are shiny and concave (like a volcano, not a ball), and you can read a resistor's value from its bands.

### Meeting 2: Board 1, DC/DC converter & regulators (build)
*Part 1 Fig. 3 (schematic) and parts list p. 32 · Part 2 Fig. 6 (layout) p. 56*
- **Learn:** What this board does. It turns 12 V from the batteries into three voltages:
  - **+5 V** from a 78L05 regulator (IC2) powers the sweep, log amp and comb generator.
  - **V+** (5–7 V, adjustable) from a second 78L05 (IC3) powers the RF module.
  - **+33 V** from a **diode–capacitor voltage multiplier** (charge pump) powers the varactor tuning
    sweep. A 74C14 Schmitt-trigger oscillator at ~65 kHz drives it, and Q1/Q2 regulate it.
  - Reading: AoE3 Ch 9 (**linear regulators**, **three-terminal regulators**, **charge pumps / voltage multipliers**);
    AoE2 Ch 6 and the Ch 1 diode sections (**rectifiers**, **voltage multipliers**); AoE3 §1.6 (**diodes**); index: **Schmitt trigger**. Free: [Voltage multiplier](https://en.wikipedia.org/wiki/Voltage_multiplier),
    [Schmitt trigger](https://en.wikipedia.org/wiki/Schmitt_trigger).
  - *Your note on switching supplies:* this board is a **switching** circuit (the multiplier) together
    with **linear** regulators (78L05s). That's why the article covers it with an aluminum shield,
    to keep its switching noise out of the RF circuits.
- **Build:** First cut the copper strips at every "X" on Fig. 6. Then add the extra ground foil, then the IC sockets,
  then the parts and jumpers, then the cables. Clean off the flux and inspect with a loupe.
- **Done when:** It is built and you have checked every joint. Don't power it up yet.

### Meeting 3: Board 1 test, plus learning the meter and power supply
*Part 2 p. 55–56*
- **Learn:** How to measure current *in series*. Why to raise the voltage slowly from 0 V
  (you can see a short before anything burns). AoE3 App. L.
- **Test (from the article):** Set R4 and R7 to mid-range. Power switch on, comb switch off. Raise the supply slowly to 12 V.
  - Expect **7–8 mA**. LED1 is dim, LED2 is bright.
  - Turning R7 should move V+ from 5 V to about 7 V or more.
  - Turning R4 should move the high voltage from ~25 V to 40 V. **Set it to 33.0 V.**
  - Change the supply between 10 and 13 V: the 33 V output should stay within ±0.5 V.
  - The comb connector should read 5 V with the COMB switch on.
- **Done when:** All of the above pass. Write your measurements in a notebook. You'll compare against them later.

### Meeting 4: Board 2, sweep generator (build)
*Part 1 Fig. 4 and parts list p. 34 · Part 2 Fig. 8*
- **Learn:** This board is the HSA's "tuning knob turned by a robot." It makes:
  - a slow ramp (~11 ms) plus a fast reset (~0.6 ms), using a CMOS inverter as an **integrator** (IC1-a) and two
    inverters as a **comparator with hysteresis** (IC1-b/c);
  - a **trigger pulse** for the scope;
  - a "curvy" high-voltage (4–30 V) sweep. Q3 is powered from the 33 V supply, and the shaping is a
    **piecewise-linear** network (Q4–Q7 and trimmers R24–R27). The bend is needed because the varactor's
    frequency is not linear with voltage;
  - the **LO boost** signal, which evens out the response below 30 MHz.
  - Reading: AoE Ch 4 (op-amp **integrator**, **comparator**, **hysteresis**). The inverter here acts as a
    crude op-amp. AoE3 Ch 7 (**relaxation oscillators**, **ramp/sawtooth** generators). AoE Ch 2
    (**transistor switch**, **emitter follower**, **common-emitter** amplifier).
- **Build:** Fig. 8 has more strip cuts than the other boards. Mark them with a marker before cutting. This board has
  **11 trimmer pots**, so double-check that each one goes in the right place.
- **Done when:** It is built and inspected.

### Meeting 5: Board 2 test, plus learning the oscilloscope
*Part 2 p. 58*
- **Learn:** Scope basics: volts/div, time/div, triggering, external trigger, AC vs DC coupling. AoE3 App. O
  "The Oscilloscope". W2AEW's scope videos.
- **Test:** Set all trimmers to mid-range, except R35, which goes fully CCW. At 5 V the board should draw **~2.5 mA**.
  - IC1-a pin 2: an uneven triangle wave, **1.3 V → 3.7 V**, ~11 ms ramp / ~0.6 ms reset (adjust R1).
  - IC1-d pin 8: a **5 V pulse ~0.6 ms wide every ~11 ms**.
  - Now power the board from Board 1 (to get the +33 V): total **11–12 mA at 12 V**.
  - Shape the sweep output at 5 V/div, 1 ms/div. Set R7 so the sweep starts at ~4 V. Set R10 so it reaches ~9 V at
    5 ms. Then set R24, R26 and R27 for the slope changes at 5, 7 and 9 ms (see the article).
- **Done when:** The scope shows a smooth curve that rises faster as it goes. Final tuning happens in Meeting 12.

### Meeting 6: Board 3, RF module part A: copper-clad chassis and mechanical work
*Part 1 Fig. 2 and parts list p. 30 · Part 2 Fig. 9 p. 59*
- **Learn:** Why RF circuits are built on a solid copper **ground plane** with **shields**: short leads, a low-inductance
  ground, and less pickup. This is "Manhattan / ugly" style building, which QRP hams use a lot. AoE3 Ch 8 / AoE2 Ch 7
  (**grounding**, **shielding**). Free: [Ground plane](https://en.wikipedia.org/wiki/Ground_plane).
- **Build:** Cut the 1⅞" × 5.0" double-sided copper-clad board and the four 0.5"-tall shield walls. Drill the #60 holes for the IC
  and connector pins, and countersink the copper around them (except ground pins and IC **pin 3**, which is ground).
  Drill the slide-switch knobs. Wrap and solder the copper foil around the board edges.
- **Done when:** The chassis is drilled and the switches and ICs fit. Don't solder the shields yet.

### Meeting 7: Board 3, RF module part B: NE602 mixers, oscillators and filter
- **Learn:** This is the heart of the analyzer. It is a **double-conversion superheterodyne receiver**:
  - **NE602 #1 (IC1)** is a mixer with a built-in oscillator. Its **varactor-tuned Colpitts** oscillator (D1 = MV209)
    sweeps from **145 to 245 MHz** as the sweep voltage goes from 4 to 30 V. An input at frequency *f* mixes up to a
    **145 MHz first IF**. For example, 50 MHz + 195 MHz LO → 145 MHz.
  - A **double-tuned 145 MHz band-pass filter** (L3/L4 and trimmers), then the **20 dB IF attenuator** (S2).
  - **NE602 #2 (IC2)** has its oscillator fixed at **145 MHz** (L6, C27). Whatever passes the filter produces a
    *zero beat*, a low-frequency (0–100 kHz) signal, while the sweep goes by.
  - **Air-core coils you wind yourself**: L2/L6 are 5 turns of #30 wire, 3/32" i.d. L3/L4 are 5 turns of #20 wire, ¼" i.d.
    L4 is tapped 1 turn above ground. Spreading or squeezing the turns tunes them.
  - Reading: AoE2 Ch 13 (**mixers**, **superheterodyne**, **LC oscillators**); AoE3 Ch 7 (**LC oscillators**,
    **Colpitts**) and Ch 6 (**LC filters**, **resonance**). Free: NE602/SA602A datasheet and NXP application note
    AN1982 *Applying the oscillator of the SA602 in low-power mixer applications* (search "SA602A datasheet NXP");
    [Colpitts oscillator](https://en.wikipedia.org/wiki/Colpitts_oscillator), [Varicap](https://en.wikipedia.org/wiki/Varicap),
    [Gilbert cell](https://en.wikipedia.org/wiki/Gilbert_cell) (the mixer circuit inside the NE602).
- **Build:** Solder pads (small squares of PC board soldered onto the chassis), then the ICs (pin 3 soldered on both sides),
  then the small parts with the **shortest possible leads**. The "cold" (screw) end of each trimmer cap goes to ground.
- **Done when:** All of Fig. 2 is installed except the preamp and comb subassemblies.

### Meeting 8: Board 3, RF module part C: comb generator, then first power-up
*Part 2 Fig. 11, p. 60*
- **Learn:** A 10 MHz **square wave** contains strong harmonics at 10, 20, 30 … 100 MHz. That makes a picket fence of
  known frequencies, which is perfect for calibrating the frequency axis. AoE3 Ch 1 (**Fourier / harmonics**);
  free: [Harmonic](https://en.wikipedia.org/wiki/Harmonic).
- **Build:** Cut a scrap of perfboard and build the comb generator (a 10 MHz CMOS crystal oscillator can). Check for a 5 V, 10 MHz
  square wave on the scope. Install it on the chassis with copper foil "L" grounds.
- **Test:** With the input switch in the middle position, the HSA's input BNC should show ~**17 mV p-p** of 10 MHz (≈ −30 dBm).
  Power the RF module at 5 V: expect **4–5 mA**. Pins 1 and 2 of each NE602 should be **~1.4 V** and matched.
  Then tack-solder the shields.
- **Done when:** The comb works and the NE602 DC voltages check out.

### Meeting 9: Step 4a, preamplifier (Ray's "RF amplifier"?)
*Part 1 preamp parts list p. 31 · Part 2 Fig. 10*
- **Learn:** A **differential pair** of PNP transistors (2× 2N3906) turns NE602 #2's balanced output into one
  signal. AoE Ch 2 (**differential amplifier**, **long-tailed pair**).
- **Build** it on a scrap of perfboard and install it under the RF chassis. Put the copper-foil cover over L6.
- **Test:** RF module at 5 V now draws **8–9 mA**. Q1/Q2 collectors read **~2.25 V**.

### Meeting 10: Step 4b, log amplifier (missing from the notes?)
*Part 1 Fig. 5 and parts list p. 34 · Part 2 Fig. 7, p. 56–57*
- **Learn:** The log amp makes the scope's vertical axis read in **decibels**: every 10 dB increase in input adds 100 mV
  of output. It is clever. Seven **unbuffered CMOS inverters** (74C04 / CD4069UB) are biased as linear amplifiers
  of ~10 dB each, and their outputs are added together as stages saturate one after another
  (a *piecewise-linear synthesized log amp*). Q1/Q2 act as detectors. There is also a "baseline clipper."
  - Reading: AoE (index: **logarithmic amplifier**, **decibels**, **CMOS inverter as linear amplifier**);
    AoE3 Ch 1 (**dB**), Ch 10/12 (CMOS logic). Free: [Logarithmic amplifier](https://en.wikipedia.org/wiki/Logarithmic_amplifier).
  - ⚠️ Use **74C04 or CD4069UB** (the "UB" means *unbuffered*). **Do not use 74HC04 or 74HCT04**: those are buffered and
    won't work properly as linear amplifiers.
- **Test (article):** At 5 V, ~7 mA (it varies a lot with voltage). IC bias points ≈ **2.5 ± 0.2 V**. On the scope: 25–30 mV p-p of
  noise and no oscillation. 1 mV of 10 kHz in → ~3 V p-p at IC2 pin 6 and ~250 mV at the output. 1 V in → ~1.6 V out
  (compressed: that's the "log" action). If hum swamps the noise test, power the log amp from Board 1 running on batteries.

### Meeting 11: Bench interconnect, then the cabinet
*Part 3 (Nov) p. 50 onward*
- **Test on the bench:** Connect all four boards with their cables. At 12 V: **26–31 mA** total, plus 5–8 mA with the comb on.
  Log amp output → scope (AC, 0.1 V/div, 1 ms/div). Trigger output → scope's external trigger. You should see a noisy baseline,
  and when you turn the comb on, "a mess of vertical lines." 🎉
- **Build the cabinet** (an aluminum box about 3×5×5⅞ in.): stack the boards on 6-32 screws, put the aluminum shield between
  the DC/DC board and the log amp, mount 4 phono jacks on the rear, and fit the front panel with the BNC and 4 switches. The front panel is the hardest
  mechanical job.

### Meeting 12: Alignment, calibration, and first use
*Part 3, "Final Alignment"*
- **Align the IF:** Let a 145 MHz source radiate near the band-pass filter. Tune C27 (the 2nd LO) and the filter trimmers for the biggest signal.
- **Frequency axis:** Use the comb lines (every 10 MHz) to fine-tune the sweep trimmers until 1 ms/div equals 10 MHz/div.
- **Amplitude:** Set the log amp slope to 100 mV per 10 dB using the −30 dBm comb. Set V+ for the best compromise.
  The prototype used ~5.7 V.
- **Use it:** Connect a short wire antenna and look at the FM broadcast band (88–108 MHz), and at a handheld radio's harmonics.
- **Further reading:** ARRL Handbook (spectrum analyzer chapter); W. Hayward et al., *Experimental Methods in RF Design* (ARRL);
  Randy's Bench add-ons (tracking generator) https://randysbench.wordpress.com/2020/07/10/mc3356-spectrum-analyser-project-addons/

---

## 5. Habits that will save you

1. **Raise the supply slowly from 0 V and watch the current.** Every test in the article does this. If the current is much
   higher than expected, stop. Something is shorted or backwards.
2. **Sockets first, ICs last.** Check pin 1 orientation, and touch something grounded before handling CMOS chips
   (74C04, 74C14). Static can damage them.
3. **Check polarity** on the battery snap, the tantalum and electrolytic capacitors, the diodes, and the LEDs.
4. **Keep RF leads short** (in the RF module, under ¼" where possible).
5. **Write your measurements in a notebook** at every test. Alignment is much easier when you know what "normal" looked like.
6. **Solder safely**: use a fume extractor or fan, wash your hands after handling leaded solder, and wear safety glasses when clipping leads.
   Nothing in the HSA runs above 33 V DC, and it doesn't plug into the wall.
