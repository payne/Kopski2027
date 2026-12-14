# Concepts

The ideas you need for the Kopski Hobby Spectrum Analyzer (HSA), roughly in the order the build meets them,
grouped by topic and by board. Each card says what the idea is, where it shows up in the analyzer, and which
side quest lets you try it. The numbers come from the 1996 articles, as summarised in the
Build plan (☰ menu).

## The big picture

### What a spectrum analyzer shows

An oscilloscope draws a signal's **voltage against time**. A spectrum analyzer draws its **strength against
frequency**: one spike for each frequency present. A clean 10 MHz sine wave is one spike at 10 MHz; a 10 MHz
square wave is a row of spikes at 10, 30, 50 MHz… (see *Harmonics*). The HSA covers about 0–100 MHz and uses
your oscilloscope as its screen.

### Swept superheterodyne

The HSA is a radio receiver that tunes itself across the band over and over, very fast. At each instant it
"listens" to one frequency and reports how strong it is. Moving the scope's dot left to right in step with
the tuning draws the spectrum. "Superheterodyne" means the receiver first *mixes* the input to a fixed
**intermediate frequency (IF)** where all the filtering is done (see *Mixer* and *IF*).

### The four boards

1. **DC/DC converter and regulators**: turns 8 AA cells (12 V) into +5 V, V+ (5–7 V) and +33 V.
2. **Sweep generator**: makes the ramp voltage that tunes the receiver, plus a trigger pulse for the scope.
3. **RF module**: two NE602 mixers, a 145 MHz filter, a preamplifier and a 10 MHz comb generator.
4. **Log amplifier**: turns the detected signal into a voltage that reads in decibels.

### X-Y and external trigger on the scope

The HSA's display is your oscilloscope. Its log-amp output goes to the scope's **Y (vertical)** input, and
the sweep board's **trigger** output starts each trace, so the left edge of the screen is always the start of
the sweep. With the article's settings, 1 ms/div on the scope equals 10 MHz/div of frequency.

## Basic electricity

### Voltage, current, resistance: Ohm's law

Voltage (V, volts) pushes; current (I, amps) flows; resistance (R, ohms Ω) resists. **V = I × R.**
A 330 Ω resistor with 3 V across it carries 3 / 330 ≈ 9 mA. You'll use this every day of the build: choosing
LED resistors, checking a board's supply current, finding a fault. *Side quest 1.*

### Power

**P = V × I** (watts). A ¼ W resistor with 5 V across 1 kΩ dissipates 5 × 0.005 = 25 mW: fine. Every test in
the article raises the supply slowly while watching the current, because too much current means too much
power somewhere, which means a fault.

### Voltage divider

Two resistors in series split a voltage in proportion to their values: Vout = Vin × R2 / (R1 + R2). A
**trimmer** (small adjustable resistor) is a divider you can tune with a screwdriver. The analyzer has 19 of
them for setting its sweep, gain and offsets. *Side quest 2.*

### Decibels (dB) and dBm

Decibels compare two power levels on a log scale: +10 dB = 10× the power, +20 dB = 100×, +3 dB ≈ 2×. **dBm**
means "dB relative to 1 milliwatt": 0 dBm = 1 mW, −30 dBm = 1 µW. Spectrum analyzers use dB because the
signals you care about range from huge to tiny. The HSA's 10 MHz comb is about −30 dBm (≈ 17 mV p-p).

### AC, frequency and period

Alternating current repeats. Its **frequency** (hertz, Hz) is how many times a second; its **period** is
1 / frequency. 10 MHz has a period of 100 ns. On a scope, count divisions for one cycle to get the period.

### RC time constant

A capacitor charging through a resistor reaches about 63 % of the way in **τ = R × C** seconds, and is
basically full after 5τ. 100 kΩ and 10 µF gives τ = 1 s. RC timing sets how fast oscillators run and
how quickly filters respond. *Side quest 5.*

## Parts you'll meet

### Resistors and the colour code

Resistors are marked with coloured bands (e.g. brown-black-orange = 10 kΩ). Check every one with your
meter before you solder it: a wrong value is the most common beginner fault. The HSA also uses a few **1 %
metal-film** resistors (60.4, 249, 49.9 Ω) in the input attenuator.

### Capacitors and their codes

Capacitors store charge. Small ceramics are marked with a three-digit code: **104** = 10 × 10⁴ pF = 0.1 µF;
**471** = 470 pF. **Electrolytic** and **tantalum** capacitors are polarised: the + lead must go to the more
positive side, or they can fail. *Side quest 5.*

### Diodes

A diode lets current flow one way. A silicon diode (1N4148) drops about 0.6–0.7 V when conducting. Diodes
protect against reversed batteries, and in the log amp they help with detection. *Side quest 3.*

### Varactor diode

A diode whose capacitance changes with the reverse voltage across it. The HSA's **MV209** varactor tunes
the first local oscillator: as the sweep voltage rises from 4 to 30 V, the capacitance falls and the
oscillator frequency rises from 145 to 245 MHz.

### Bipolar transistors (NPN and PNP)

A small base current controls a much larger collector current. Used as a **switch** (fully on or off) or an
**amplifier** (partly on). The HSA is full of 2N3904 (NPN) and 2N3906 (PNP). *Side quests 6 and 9.*

### CMOS logic and Schmitt triggers

CMOS chips (CD4069UB, CD40106 / 74C14) are made of inverters: output high when the input is low. A
**Schmitt trigger** has two switching thresholds (hysteresis), so with one resistor and one capacitor it
makes a clean oscillator. Never leave a CMOS input unconnected. Use the **unbuffered** CD4069**UB** where the
article calls for a 74C04. *Side quests 8 and 12.*

### Crystal oscillator

A quartz crystal vibrates at one very exact frequency. The HSA's comb generator uses a ready-made 10.000 MHz
oscillator "can" that needs only 5 V and ground. *Side quests 13 and 14.*

## Board 1: power

### Linear regulator

A three-pin chip such as the **78L05** turns a higher, unsteady voltage into a steady 5 V by burning off the
difference as heat. It needs a little more input than output (about 2 V of "headroom") and small capacitors
on its pins to stay stable. *Side quest 4.*

### DC/DC converter (charge pump)

The varactor needs up to 30 V, but the batteries give 12 V. Board 1 uses a 74C14 Schmitt-trigger oscillator at
about 65 kHz to drive a **diode–capacitor voltage multiplier** (a charge pump) that pumps the voltage up to
about +33 V; Q1 and Q2 regulate it. Anything that switches makes noise, which is why the article puts an
aluminium shield over this board.

### Decoupling (bypass) capacitors

A 0.1 µF capacitor from each chip's supply pin to ground, as close to the pin as possible. It supplies the
quick bursts of current the chip needs and stops noise travelling along the supply wires. Missing decoupling
causes strange oscillations.

## Board 2: sweep

### Ramp (sawtooth) generator

Charge a capacitor with a **steady current** and its voltage rises in a straight line (a ramp). When it reaches
the top, empty the capacitor quickly and start again: a sawtooth. Board 2 makes a slow ramp (~11 ms) and a fast
reset (~0.6 ms) using a CMOS inverter as an **integrator** and two more as a **comparator with hysteresis**.
The reset also produces the scope's trigger pulse. *Side quest 10 builds a simpler ramp with a transistor
current source.*

### Integrator and current source

Both make a straight ramp rather than the curved charge of a plain resistor and capacitor. A **current source**
(a transistor circuit) pushes the same current whatever the capacitor's voltage. An **integrator** (an
amplifier with a capacitor in its feedback path; Board 2 uses a CMOS inverter as a crude one) does the same
job by holding one end of the resistor at a fixed voltage. *Side quest 10.*

### Sweep linearity and the LO boost

A varactor's frequency doesn't change evenly with voltage, so Board 2 bends the 4–30 V sweep on purpose with a
**piecewise-linear** network (Q4–Q7 and trimmers R24–R27) so that each scope division is the same number of
MHz. A separate "LO boost" signal evens out the response below 30 MHz.

## Board 3: RF module

### Mixer

A mixer multiplies two signals. Out come their **sum and difference frequencies**: 50 MHz mixed with 195 MHz
gives 245 MHz and 145 MHz. The **NE602 / SA602AN** is a mixer and oscillator in one 8-pin chip, and the HSA uses
two of them. *Side quest 15.*

### Local oscillator (LO)

The oscillator that feeds a mixer. In the HSA, the first LO is *swept* from 145 to 245 MHz (by the varactor);
the second LO is fixed at 145 MHz.

### Intermediate frequency (IF) and up-conversion

The HSA's first IF is **145 MHz**, above the whole 0–100 MHz input range. That's called *up-conversion*: when
the LO is at 145 + f MHz, an input at f MHz lands at 145 MHz (e.g. 50 MHz + 195 MHz LO → 145 MHz difference).
Because the IF is above the input band, the receiver doesn't get confused by images.

### Band-pass filter

Lets one band of frequencies through and blocks the rest. Board 3 has a **double-tuned 145 MHz band-pass
filter** (two coils with trimmer capacitors) after the first mixer. It decides how narrow a slice of
spectrum the HSA "hears" at each instant, which sets the resolution.

### Zero beat

When the 145 MHz IF signal meets the second LO (also 145 MHz) in the second mixer, their difference is close to
0 Hz. As the sweep passes a signal, this difference sweeps through 0 to about 100 kHz: a short burst of
low-frequency "beat". The log amp turns that burst into a spike on the screen. *Side quest 16 is a receiver
built the same way.*

### Harmonics and the comb generator

A square wave contains its fundamental plus odd harmonics; a narrow pulse train contains *all* harmonics.
The HSA's 10 MHz comb generator makes a "picket fence" of spikes at 10, 20, 30 … 100 MHz: a built-in ruler for
calibrating the frequency axis. *Side quest 14.*

### Ground plane and RF layout

At 100+ MHz, every wire is also an inductor and an antenna. Board 3 is built on double-sided copper-clad board
with short leads and lots of ground, unlike the perfboard used for the low-frequency boards.

### Input impedance: 50 Ω and Hi-Z

Most RF gear is designed for **50 Ω** cables and loads. The HSA's input switch selects Hi-Z (high impedance,
like a scope probe), 50 Ω, or a −20 dB attenuator, so it can safely look at both small and larger signals.

## Board 4: log amplifier

### Logarithmic amplifier

An amplifier whose output rises by the same amount for every **10×** (10 dB) increase in input, so the screen
can show both a strong signal and a weak one at the same time. The HSA aims for **100 mV per 10 dB**.

### Piecewise-linear log amp

Board 4 builds a log response from several gain stages of about 10 dB each. As the input grows, the stages
saturate one after another and their outputs are added together, approximating a log curve with straight
segments. Q1 and Q2 act as detectors; a "baseline clipper" cleans up the bottom of the trace.

### Detector

Turns the AC burst (the zero beat) into a DC level that shows how strong it was. That level becomes the
height of the spike on the scope.

## Testing and alignment

### Smoke test: raise the supply slowly

Every board in the article is first powered from an adjustable bench supply starting at 0 V while you watch the
current. If the current is much higher than expected, stop and look for a fault before anything burns.

### Alignment

Tuning the trimmers so the instrument reads correctly: peak the 145 MHz filter and the second LO with a 145 MHz
source (a 2 m handheld on low power works), set the sweep so 1 ms/div = 10 MHz/div using the comb lines, and
set the log-amp slope to 100 mV per 10 dB using the −30 dBm comb.

### Resolution and noise floor

**Resolution** is how close two signals can be and still show as separate spikes; it is set by the IF filter.
The **noise floor** is the grassy baseline at the bottom of the screen: the weakest signal you can see is a
little above it.
