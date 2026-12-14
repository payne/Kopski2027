# Concepts

The ideas behind Bob Kopski's Hobby Spectrum Analyzer (HSA) and the 17 beginner side quests, in roughly the order
you'll meet them. Each card says what the idea is and where it shows up, then **Learn more** points you to:

- ***AoE3***: Horowitz & Hill, *The Art of Electronics*, 3rd ed. (the book Ray suggested). ***LAoE***: its lab companion, *Learning the Art of Electronics*.
- **LIEC**: Tony Kuphaldt's free online textbook, [*Lessons in Electric Circuits*](https://www.ibiblio.org/kuphaldt/electricCircuits/): Vol. I DC, II AC, III Semiconductors, IV Digital, V Reference, VI Experiments. Links go to the exact chapter or section.
- **Practise**: the side quest where you try it with your own hands.
- **Kopski**: where it appears in the 1996 articles (Part 1 = Sept, Part 2 = Oct, Part 3 = Nov).

Full details of every source are on the **Bibliography** page (☰ menu). Test yourself with the **Quiz** tab above.

## Bench skills and safety

### Breadboards

A solderless breadboard has rows of five holes joined underneath by a metal clip, plus long power rails down
each side (on many boards the rails are split in the middle). Parts whose leads sit in the same five-hole row are
connected. Every side quest is tried on a breadboard first, so a mistake costs nothing.

**Learn more:** *LAoE* Ch. 1 · LIEC [Vol. I Ch. 5: Building simple resistor circuits](https://www.ibiblio.org/kuphaldt/electricCircuits/DC/DC_5.html#xtocid87437) · Practise: [Side quest 1](beginner_side_quest_1/README.md)

### Using a multimeter

Voltage is measured **across** a part (meter in parallel). Current is measured **through** it: break the circuit
and put the meter in series, with the red lead in the current jack. Resistance is measured with the power **off**.
The classic beginner mistake is leaving the leads in the current jack and then touching them across a supply: that
is a short circuit through the meter's fuse.

**Learn more:** *AoE3* Appendix L (workbench instruments) · LIEC [Vol. VI Ch. 2: Voltmeter usage](https://www.ibiblio.org/kuphaldt/electricCircuits/Exper/EXP_2.html#xtocid94190), [Ammeter usage](https://www.ibiblio.org/kuphaldt/electricCircuits/Exper/EXP_2.html#xtocid94193), [Ohmmeter usage](https://www.ibiblio.org/kuphaldt/electricCircuits/Exper/EXP_2.html#xtocid94191) · LIEC [Vol. I Ch. 8: DC metering circuits](https://www.ibiblio.org/kuphaldt/electricCircuits/DC/DC_8.html) · Practise: [Side quest 1](beginner_side_quest_1/README.md)

### A meter changes what it measures

A voltmeter draws a tiny current, and an ammeter adds a little resistance. Usually that doesn't matter, but on a
high-resistance divider or a sensitive RF node it can. The same goes for scope probes.

**Learn more:** LIEC [Vol. I Ch. 8: Voltmeter impact on measured circuit](https://www.ibiblio.org/kuphaldt/electricCircuits/DC/DC_8.html#xtocid87702) · Practise: [Side quest 2](beginner_side_quest_2/README.md)

### Soldering

Heat the joint (pad and lead together), then feed solder into the joint, not onto the iron. A good joint is
shiny and shaped like a small volcano; a dull, balled-up joint is "cold". Clean off flux and inspect every joint
with a magnifier, as Kopski asks.

**Learn more:** *AoE3* Appendix L · Bookmarks: Adafruit and SparkFun soldering guides · Practise: [Side quest 4](beginner_side_quest_4/README.md) (first soldering) · Kopski: Part 2, construction of every board

### Static electricity and CMOS chips

CMOS chips (CD4069UB, CD40106, 74C14, 74C04) can be damaged by a static spark you can't even feel. Touch a grounded
metal object before handling them, keep them in their foam until needed, and put them in sockets last.

**Learn more:** LIEC [Vol. III Ch. 9: ElectroStatic Discharge](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_9.html#xtocid90810) · Practise: [Side quest 8](beginner_side_quest_8/README.md)

### Smoke test: raise the supply slowly

Power every new board from an adjustable bench supply, starting at 0 V and watching the current meter. If the
current is far above what's expected, stop before anything burns. Kopski gives an expected current for each board
(Board 1: about 7–8 mA at 12 V).

**Learn more:** *AoE3* Appendix L · Kopski: Part 2, every board test · Build plan: "Habits that will save you"

### Troubleshooting

Predict, then measure. Write down the voltage you expect at each point, measure it, and look where the two first
disagree. Most faults are wrong part values, solder bridges, parts in backwards, or a missing ground.

**Learn more:** LIEC [Vol. V Ch. 8: Troubleshooting, theory and practice](https://www.ibiblio.org/kuphaldt/electricCircuits/Ref/REF_8.html) · Practise: every side quest's Troubleshooting section, especially [Side quest 9](beginner_side_quest_9/README.md)

## DC circuits

### Voltage, current and resistance

**Voltage** (volts, V) is electrical "pressure" between two points. **Current** (amperes, A) is the flow of
charge. **Resistance** (ohms, Ω) opposes the flow. Voltage is always measured *between* two points; current is
the same everywhere along a single path.

**Learn more:** *AoE3* Ch. 1 · LIEC [Vol. I Ch. 1: Voltage and current](https://www.ibiblio.org/kuphaldt/electricCircuits/DC/DC_1.html#xtocid87073), [Resistance](https://www.ibiblio.org/kuphaldt/electricCircuits/DC/DC_1.html#xtocid87074) · Practise: [Side quest 1](beginner_side_quest_1/README.md)

### Ohm's law

**V = I × R**, so I = V / R and R = V / I. An LED running from 5 V with a 330 Ω resistor: the resistor sees about
5 − 2 = 3 V, so I ≈ 3 / 330 ≈ 9 mA. An LED always needs a series resistor, because a diode has almost no resistance of
its own to limit the current.

**Learn more:** *AoE3* Ch. 1 (Ohm's law) · *LAoE* Ch. 1 · LIEC [Vol. I Ch. 2: How voltage, current, and resistance relate](https://www.ibiblio.org/kuphaldt/electricCircuits/DC/DC_2.html#xtocid87160) · LIEC [Vol. VI Ch. 2: Ohm's Law experiment](https://www.ibiblio.org/kuphaldt/electricCircuits/Exper/EXP_2.html#xtocid94194) · Practise: [Side quest 1](beginner_side_quest_1/README.md)

### Power

**P = V × I** (watts), which also equals I² × R and V² / R. A ¼ W resistor is fine as long as it dissipates well
under 250 mW. A 78L05 regulator burns off (input − 5 V) × current as heat.

**Learn more:** *AoE3* Ch. 1 · LIEC [Vol. I Ch. 2: Power in electric circuits](https://www.ibiblio.org/kuphaldt/electricCircuits/DC/DC_2.html#xtocid87162), [Calculating electric power](https://www.ibiblio.org/kuphaldt/electricCircuits/DC/DC_2.html#xtocid87163) · Practise: [Side quest 1](beginner_side_quest_1/README.md), [Side quest 4](beginner_side_quest_4/README.md)

### Series and parallel

In **series**, resistances add and the same current flows through each. In **parallel**, every part has the same
voltage, and the combined resistance is smaller than the smallest one (two equal resistors in parallel = half).

**Learn more:** *AoE3* Ch. 1 · LIEC [Vol. I Ch. 5: Series and parallel circuits](https://www.ibiblio.org/kuphaldt/electricCircuits/DC/DC_5.html) · Practise: [Side quest 1](beginner_side_quest_1/README.md), [Side quest 2](beginner_side_quest_2/README.md)

### Kirchhoff's laws

**KVL:** the voltages around any closed loop add up to zero. **KCL:** the currents into any node equal the currents
out. Together with Ohm's law, they let you work out any DC voltage in the analyzer on paper.

**Learn more:** *AoE3* Ch. 1 · LIEC [Vol. I Ch. 6: Kirchhoff's Voltage Law](https://www.ibiblio.org/kuphaldt/electricCircuits/DC/DC_6.html#xtocid87521), [Kirchhoff's Current Law](https://www.ibiblio.org/kuphaldt/electricCircuits/DC/DC_6.html#xtocid87523)

### Voltage divider

Two resistors in series split a voltage: **Vout = Vin × R2 / (R1 + R2)**. Dividers set bias voltages, scale
signals, and (as an attenuator) cut a signal by a known number of dB.

**Learn more:** *AoE3* Ch. 1 (voltage dividers) · *LAoE* Ch. 1 · LIEC [Vol. I Ch. 6: Voltage divider circuits](https://www.ibiblio.org/kuphaldt/electricCircuits/DC/DC_6.html#xtocid87520) · Practise: [Side quest 2](beginner_side_quest_2/README.md) · Kopski: the input attenuator (Part 1 Fig. 2)

### Loading and Thévenin's equivalent

Connect a load to a divider and its output sags, because the divider has an internal resistance: R1 and R2 in
parallel (its **Thévenin resistance**). Rule of thumb: make the load at least 10× bigger than that. AoE calls this
one of the most important ideas in electronics; it is the same idea as input and output impedance.

**Learn more:** *AoE3* Ch. 1 (Thévenin's equivalent circuit) · *LAoE* Ch. 1 · LIEC [Vol. I Ch. 10: DC network analysis](https://www.ibiblio.org/kuphaldt/electricCircuits/DC/DC_10.html) · Practise: [Side quest 2](beginner_side_quest_2/README.md)

### Resistor colour code

Bands give two digits, a multiplier and a tolerance: brown-black-orange-gold = 1, 0, ×1000, ±5 % = 10 kΩ. Always
check with a meter before soldering. The HSA also uses a few 1 % metal-film resistors, which have five bands.

**Learn more:** LIEC [Vol. V Ch. 2: Resistor colour codes](https://www.ibiblio.org/kuphaldt/electricCircuits/Ref/REF_2.html#xtocid93130) · LIEC [Vol. I Ch. 2: Resistors](https://www.ibiblio.org/kuphaldt/electricCircuits/DC/DC_2.html#xtocid87164) · Practise: [Side quest 1](beginner_side_quest_1/README.md)

### Potentiometers and trimmers

A potentiometer is a resistor with a sliding contact (the wiper): used with all three pins it is an adjustable
divider; with two pins it is a variable resistor. A **trimmer** is a small one you set with a screwdriver and leave
alone. The analyzer has 19 of them.

**Learn more:** *AoE3* Ch. 1 · Practise: [Side quest 2](beginner_side_quest_2/README.md) · Kopski: Board 2 has 11 trimmers (Part 1 Fig. 4)

## Capacitors, inductors and time

### Capacitors

A capacitor stores charge: **Q = C × V**. It blocks steady DC but passes changing signals, which is why it is used
for **coupling** (passing a signal between stages without its DC level) and **bypassing** (shorting noise to ground).
Units: µF (microfarads), nF, pF (picofarads).

**Learn more:** *AoE3* Ch. 1 (capacitors) · *LAoE* Ch. 2 · LIEC [Vol. I Ch. 13: Capacitors](https://www.ibiblio.org/kuphaldt/electricCircuits/DC/DC_13.html) · Practise: [Side quest 5](beginner_side_quest_5/README.md)

### Capacitor codes and polarity

Small ceramics use three digits in picofarads: **104** = 10 × 10⁴ pF = 100 nF = 0.1 µF, **471** = 470 pF.
**Electrolytic** and **tantalum** capacitors are polarised: the + lead must go to the more positive side, or they can
fail, sometimes violently. The stripe on an electrolytic marks the **negative** lead.

**Learn more:** LIEC [Vol. I Ch. 13: Practical considerations](https://www.ibiblio.org/kuphaldt/electricCircuits/DC/DC_13.html#xtocid88154) · Practise: [Side quest 5](beginner_side_quest_5/README.md)

### RC time constant

Charging a capacitor through a resistor is **exponential**: it reaches about 63 % of the way in **τ = R × C**
seconds and is basically full after 5τ. 100 kΩ × 10 µF = 1 s. RC timing sets oscillator speeds and filter
corner frequencies.

**Learn more:** *AoE3* Ch. 1 (RC circuits: V(t) = V(1 − e^(−t/RC))) · *LAoE* Ch. 2 · LIEC [Vol. I Ch. 16: Capacitor transient response](https://www.ibiblio.org/kuphaldt/electricCircuits/DC/DC_16.html#xtocid88421), [Voltage and current calculations](https://www.ibiblio.org/kuphaldt/electricCircuits/DC/DC_16.html#xtocid88423) · Practise: [Side quest 5](beginner_side_quest_5/README.md)

### Inductors and inductive kick

An inductor (a coil) resists changes in current. Switch off the current through a coil and it produces a large
voltage spike (inductive kick), which is why a relay coil needs a diode across it. In RF circuits, small coils set
tuned frequencies and ferrite beads block RF on supply wires.

**Learn more:** *AoE3* Ch. 1 (inductors, inductive kick) · LIEC [Vol. I Ch. 15: Inductors](https://www.ibiblio.org/kuphaldt/electricCircuits/DC/DC_15.html) · LIEC [Vol. III Ch. 3: Inductor commutating circuits](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_3.html#xtocid90278) · Practise: [Side quest 6](beginner_side_quest_6/README.md), [Side quest 17](beginner_side_quest_17/README.md) (winding a toroid)

### LC resonance and tuned circuits

A coil and a capacitor together **resonate** at f = 1 / (2π√(LC)). A tuned circuit passes (or rejects) a narrow
band around that frequency. This is how radios select one station, and how the HSA's 145 MHz filter and oscillators
work.

**Learn more:** *AoE3* Ch. 1 (LC circuits and resonance) · LIEC [Vol. II Ch. 6: Resonance](https://www.ibiblio.org/kuphaldt/electricCircuits/AC/AC_6.html), [Simple parallel (tank circuit) resonance](https://www.ibiblio.org/kuphaldt/electricCircuits/AC/AC_6.html#xtocid89121) · Practise: [Side quest 17](beginner_side_quest_17/README.md) · Kopski: L3/L4 band-pass filter (Part 1 Fig. 2)

### Q and bandwidth

**Q** measures how sharp a tuned circuit is: bandwidth ≈ centre frequency / Q. Higher Q = narrower = more selective,
but harder to tune.

**Learn more:** LIEC [Vol. II Ch. 6: Q and bandwidth of a resonant circuit](https://www.ibiblio.org/kuphaldt/electricCircuits/AC/AC_6.html#xtocid89125)

### Reactance and impedance

Capacitors and inductors "resist" AC in a frequency-dependent way called **reactance**: X_C = 1 / (2πfC) falls as
frequency rises; X_L = 2πfL rises. **Impedance** (Z) combines resistance and reactance. A 0.001 µF bypass capacitor
is about 1 Ω at 145 MHz: a near-short for RF.

**Learn more:** *AoE3* Ch. 1 (impedance and reactance) · LIEC [Vol. II Ch. 3–5: Reactance and impedance](https://www.ibiblio.org/kuphaldt/electricCircuits/AC/AC_3.html)

## Diodes

### The diode: a one-way valve

Current flows from anode to cathode (the end with the stripe) when the anode is about **0.6–0.7 V** more positive
(forward bias). Reverse it and almost nothing flows. The meter's diode-test setting shows the forward drop.

**Learn more:** *AoE3* Ch. 1 (diodes and diode circuits) · *LAoE* Ch. 3 · LIEC [Vol. III Ch. 3: Introduction](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_3.html#xtocid90270), [Meter check of a diode](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_3.html#xtocid90271) · Practise: [Side quest 3](beginner_side_quest_3/README.md)

### The diode law: 60 mV per decade

A diode's voltage rises only about **60 mV for every 10× increase in current** (the Shockley / Ebers–Moll equation).
That logarithmic behaviour is why diodes and transistor junctions appear in log amplifiers and in temperature
compensation.

**Learn more:** *AoE3* Ch. 1 and Ch. 2 (Ebers–Moll) · Practise: [Side quest 3](beginner_side_quest_3/README.md) · Kopski: Board 4 log amplifier

### Reverse-polarity protection

A series diode lets current through only if the battery is connected the right way round, at the cost of about
0.7 V. Your Side quest 4 bench supply is protected this way.

**Learn more:** LIEC [Vol. III Ch. 3: Diode ratings](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_3.html#xtocid90272) · Practise: [Side quest 3](beginner_side_quest_3/README.md), [Side quest 4](beginner_side_quest_4/README.md)

### Rectifiers and peak detectors

A diode followed by a capacitor charges to the peak of an AC signal: a **peak detector**. It turns an AC signal into
a DC level that shows how strong it was. This is the basic idea behind every "detector" in a radio, including the
HSA's.

**Learn more:** LIEC [Vol. III Ch. 3: Rectifier circuits](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_3.html#xtocid90273), [Peak detector](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_3.html#xtocid90274) · LIEC [Vol. VI Ch. 5: Rectifier/filter circuit](https://www.ibiblio.org/kuphaldt/electricCircuits/Exper/EXP_5.html#xtocid94465)

### Clippers

Diodes can limit how far a signal swings, by conducting once it passes about 0.6 V. Kopski's log amp has a "baseline
clipper" to tidy the bottom of the trace.

**Learn more:** LIEC [Vol. III Ch. 3: Clipper circuits](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_3.html#xtocid90275) · Kopski: Board 4 (Part 1 Fig. 5)

### Voltage multipliers (charge pumps)

Diodes and capacitors driven by a square wave can "pump" charge up to a voltage higher than the supply. Board 1 uses a
diode–capacitor multiplier driven at about 65 kHz to make +33 V from 12 V for the varactor sweep.

**Learn more:** *AoE3* Ch. 9 (charge pumps) · LIEC [Vol. III Ch. 3: Voltage multipliers](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_3.html#xtocid90277) · Kopski: Board 1 (Part 1 Fig. 3)

### LEDs

A light-emitting diode drops about 1.8–2 V (red) to 3 V (blue/white) and must have a series resistor. The long lead is
the anode (+). Kopski uses two LEDs as indicators on Board 1.

**Learn more:** LIEC [Vol. III Ch. 3: Light-emitting diodes](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_3.html#xtocid902716) · Practise: [Side quest 1](beginner_side_quest_1/README.md)

### Varactor (varicap) diode

A reverse-biased diode acts as a capacitor whose value falls as the reverse voltage rises. That makes an electrically
tuned oscillator. The HSA's **MV209** tunes the first local oscillator from about 145 to 245 MHz as the sweep goes
from about 4 to 30 V.

**Learn more:** LIEC [Vol. III Ch. 3: Varicap or varactor diodes](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_3.html#xtocid902720) · Kopski: D1 in the RF module (Part 1 Fig. 2)

## Transistors

### The bipolar transistor (BJT)

A small current into the **base** controls a much bigger current from **collector** to **emitter**. NPN (2N3904)
turns on when the base is about 0.6 V above the emitter; PNP (2N3906) when it's 0.6 V below. The HSA uses both all
over.

**Learn more:** *AoE3* Ch. 2 (bipolar transistors) · *LAoE* Ch. 4 · LIEC [Vol. III Ch. 4: Introduction](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_4.html#xtocid90360), [Meter check of a transistor](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_4.html#xtocid90362) · Practise: [Side quest 6](beginner_side_quest_6/README.md)

### The transistor as a switch

Give the base plenty of current and the transistor **saturates**: fully on, with only about 0.1–0.2 V from collector
to emitter. No base current: **cut off**. A PNP makes a "high-side" switch between the supply and the load.

**Learn more:** *AoE3* Ch. 2 (the transistor switch) · LIEC [Vol. III Ch. 4: The transistor as a switch](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_4.html#xtocid90361) · LIEC [Vol. VI Ch. 5: Transistor as a switch](https://www.ibiblio.org/kuphaldt/electricCircuits/Exper/EXP_5.html#xtocid94467) · Practise: [Side quest 6](beginner_side_quest_6/README.md), [Side quest 10](beginner_side_quest_10/README.md) (ramp reset)

### Current gain, hFE (β)

In the active region, collector current ≈ β × base current, with β typically 100–300 for a 2N3904. β varies a lot
from one transistor to the next and with temperature, so **good circuits are designed not to depend on it**.

**Learn more:** *AoE3* Ch. 2 · LIEC [Vol. III Ch. 4: Active mode operation](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_4.html#xtocid90363) · Practise: [Side quest 6](beginner_side_quest_6/README.md)

### Darlington pair

Two transistors where the first drives the base of the second: the gains multiply (β₁ × β₂), so a touch of a finger
can switch it. The cost is about 1.2 V of base-emitter drop.

**Learn more:** *AoE3* Ch. 2 (Darlington connection) · Practise: [Side quest 6](beginner_side_quest_6/README.md)

### Emitter follower

The emitter "follows" the base about 0.6 V lower. Voltage gain is about 1, but it can drive a much heavier load: it
turns a high-impedance source into a low-impedance one.

**Learn more:** *AoE3* Ch. 2 (emitter follower) · LIEC [Vol. III Ch. 4: The common-collector amplifier](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_4.html#xtocid90365) · LIEC [Vol. VI Ch. 5: Voltage follower](https://www.ibiblio.org/kuphaldt/electricCircuits/Exper/EXP_5.html#xtocid944610)

### Biasing

To amplify, a transistor must sit "half on" (in the active region) with no signal. A divider on the base sets the base
voltage; the emitter is 0.6 V lower; the emitter resistor then sets the current. Work out every DC voltage on paper
first, then measure: the best troubleshooting habit there is.

**Learn more:** *AoE3* Ch. 2 (biasing, emitter degeneration) · LIEC [Vol. III Ch. 4: Biasing techniques](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_4.html#xtocid90368), [Biasing calculations](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_4.html#xtocid90369) · Practise: [Side quest 9](beginner_side_quest_9/README.md)

### Common-emitter amplifier

The basic one-transistor amplifier: signal into the base, amplified and inverted at the collector. Voltage gain ≈
**−R_C / R_E**. A bypass capacitor across R_E raises the gain at signal frequencies, up to a limit set by the
transistor's own r_e ≈ 25 mV / I_C.

**Learn more:** *AoE3* Ch. 2 (common-emitter amplifier) · *LAoE* Ch. 4–5 · LIEC [Vol. III Ch. 4: The common-emitter amplifier](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_4.html#xtocid90364) · LIEC [Vol. VI Ch. 5: Common-emitter amplifier](https://www.ibiblio.org/kuphaldt/electricCircuits/Exper/EXP_5.html#xtocid944611) · Practise: [Side quest 9](beginner_side_quest_9/README.md) · Kopski: log-amp stages (Board 4), preamp (Part 2 Fig. 10)

### Coupling capacitors

A capacitor between two stages passes the signal but blocks each stage's DC bias from upsetting the other. Its
reactance must be small at the lowest frequency you care about.

**Learn more:** *AoE3* Ch. 1–2 · LIEC [Vol. III Ch. 4: Input and output coupling](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_4.html#xtocid903614) · Practise: [Side quest 9](beginner_side_quest_9/README.md), [Side quest 11](beginner_side_quest_11/README.md)

### Current sources and current mirrors

A transistor with a fixed base voltage and an emitter resistor pushes a nearly constant current, whatever the voltage
on its collector. Two diodes on the base cancel the transistor's own 0.6 V drop as temperature changes. A current
mirror copies one current to another branch.

**Learn more:** *AoE3* Ch. 2 (current sources, current mirrors) · *LAoE* Ch. 5 · LIEC [Vol. III Ch. 4: Current mirrors](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_4.html#xtocid903617) · LIEC [Vol. VI Ch. 5: Current mirror](https://www.ibiblio.org/kuphaldt/electricCircuits/Exper/EXP_5.html#xtocid944613) · Practise: [Side quest 10](beginner_side_quest_10/README.md)

### Feedback

**Negative feedback** feeds part of the output back to oppose the input: it trades gain for stability, accuracy and
predictability. **Positive feedback** reinforces the input: it makes oscillators and gives switches hysteresis.

**Learn more:** *AoE3* Ch. 2 and Ch. 4 · LIEC [Vol. III Ch. 4: Feedback](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_4.html#xtocid903615) · LIEC [Vol. III Ch. 8: Negative feedback](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_8.html#xtocid90723), [Positive feedback](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_8.html#xtocid907211) · Practise: [Side quest 7](beginner_side_quest_7/README.md), [Side quest 9](beginner_side_quest_9/README.md)

## Power supplies

### Batteries

The HSA runs from 8 AA cells: 8 × 1.5 V = 12 V. Battery power keeps mains hum out of the log amp, which makes it easier
to see small signals.

**Learn more:** LIEC [Vol. I Ch. 11: Batteries and power systems](https://www.ibiblio.org/kuphaldt/electricCircuits/DC/DC_11.html) · Kopski: Part 3 (battery box)

### Linear regulators (78L05)

A three-terminal regulator holds its output steady (5.0 V for a 78L05) as the input and load change. It needs about
2 V more in than out, and small capacitors on its input and output pins to stay stable. It wastes the difference as
heat. Board 1 has two: one for +5 V, one (adjustable with R7) for V+.

**Learn more:** *AoE3* Ch. 9 (three-terminal regulators) · LIEC [Vol. III Ch. 9: Linear power supplies](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_9.html#xtocid90817) · LIEC [Vol. VI Ch. 5: Voltage regulator](https://www.ibiblio.org/kuphaldt/electricCircuits/Exper/EXP_5.html#xtocid94466) · Practise: [Side quest 4](beginner_side_quest_4/README.md) · Kopski: Board 1 (Part 1 Fig. 3)

### Load testing

A good supply keeps its voltage as you draw current. Test it with resistor loads and measure: a big sag means a
problem (too little input headroom, a weak battery, or a faulty regulator).

**Learn more:** *AoE3* Ch. 9 · Practise: [Side quest 4](beginner_side_quest_4/README.md) · Kopski: Board 1 test, Part 2 (the 33 V output must stay within ±0.5 V as the input changes from 10 to 13 V)

### Decoupling (bypass) capacitors

A 0.1 µF (or, for RF, 0.001 µF) capacitor from each chip's supply pin to ground, as close to the pin as possible. It
supplies quick bursts of current and stops noise travelling along the supply wires. Missing bypass capacitors cause
mysterious oscillations.

**Learn more:** *AoE3* Ch. 1 and Ch. 9 · Practise: [Side quest 4](beginner_side_quest_4/README.md), [Side quest 11](beginner_side_quest_11/README.md) · Kopski: the many 0.001 µF capacitors on the RF module

### The DC/DC converter and shielding

Board 1 combines a **switching** circuit (the 74C14 oscillator and voltage multiplier) with **linear** regulators.
Q1 and Q2 regulate the +33 V by controlling the drive to the multiplier. Anything that switches makes noise, so the
article covers this board with an aluminium shield to keep that noise out of the RF circuits.

**Learn more:** *AoE3* Ch. 9 · LIEC [Vol. III Ch. 9: Power supply types](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_9.html#xtocid90815) · Kopski: Board 1 (Part 1 Fig. 3, Part 2 Fig. 6)

## Oscillators and timing

### What makes an oscillator

An amplifier plus **positive feedback** that arrives back in step (in phase) with enough gain keeps itself going.
Something (an RC network, an LC tank or a crystal) decides the frequency.

**Learn more:** *AoE3* Ch. 7 (oscillators and timers) · LIEC [Vol. III Ch. 9: Oscillator circuits](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_9.html#xtocid90819) · LIEC [Vol. VI Ch. 5: Audio oscillator](https://www.ibiblio.org/kuphaldt/electricCircuits/Exper/EXP_5.html#xtocid944617)

### Astable multivibrator

Two transistor switches cross-coupled through two capacitors: each turns the other off for about **0.69 × R × C**,
so it flips back and forth for ever. Keep the supply low (5 V): the bases are pulled below their emitters, and a
2N3904's base–emitter junction breaks down at about 6 V reverse.

**Learn more:** *AoE3* Ch. 2 and Ch. 7 · *LAoE* Ch. 4–5 · LIEC [Vol. IV Ch. 10: Multivibrators](https://www.ibiblio.org/kuphaldt/electricCircuits/Digital/DIGI_10.html) · Practise: [Side quest 7](beginner_side_quest_7/README.md)

### Hysteresis and the Schmitt trigger

A Schmitt trigger switches high at one input voltage and back low at a *different*, lower one. That gap
(hysteresis) stops it chattering on slow or noisy signals. With one resistor and one capacitor, a Schmitt inverter
becomes an oscillator.

**Learn more:** *AoE3* Ch. 4 and Ch. 7 (Schmitt trigger, relaxation oscillators) · LIEC [Vol. III Ch. 8: Positive feedback](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_8.html#xtocid907211) · Practise: [Side quest 8](beginner_side_quest_8/README.md) · Kopski: 74C14 oscillator on Board 1, comparator on Board 2

### CMOS logic and unused inputs

CMOS chips such as the CD4069UB and CD40106 contain inverters (NOT gates): input low → output high. Pin 1 is next to
the notch or dot, and pins count anticlockwise seen from the top. **Never leave a CMOS input unconnected**: a floating
input drifts, wastes current and can make the whole chip misbehave.

**Learn more:** *AoE3* Ch. 10 (CMOS inverters) · LIEC [Vol. IV Ch. 3: The NOT gate](https://www.ibiblio.org/kuphaldt/electricCircuits/Digital/DIGI_3.html#xtocid91601), [CMOS gate circuitry](https://www.ibiblio.org/kuphaldt/electricCircuits/Digital/DIGI_3.html#xtocid916014), [DIP gate packaging](https://www.ibiblio.org/kuphaldt/electricCircuits/Digital/DIGI_3.html#xtocid916024) · Practise: [Side quest 8](beginner_side_quest_8/README.md), [Side quest 12](beginner_side_quest_12/README.md)

### Unbuffered inverters (the UB in CD4069UB)

An unbuffered inverter is one simple stage, so it has modest gain and behaves well as an analog amplifier when
biased with a feedback resistor. That is what crystal oscillators and Kopski's sweep integrator need. Buffered gates
(74HC04) have so much gain they tend to oscillate where you don't want them to. Use CD4069**UB** in the 74C04
sockets.

**Learn more:** *AoE3* Ch. 7 and Ch. 10 · Practise: [Side quest 12](beginner_side_quest_12/README.md), [Side quest 13](beginner_side_quest_13/README.md) · Kopski: Board 2 and Board 4 (74C04)

### Integrator and ramp (sawtooth) generator

Charge a capacitor with a **constant** current and its voltage rises in a straight line. An integrator (an inverting
amplifier with a capacitor as feedback) does this; so does a transistor current source. Reset the capacitor quickly at
the top and you have a sawtooth: Board 2 makes an ~11 ms ramp and ~0.6 ms reset, and the reset triggers the scope.

**Learn more:** *AoE3* Ch. 4 and Ch. 7 (integrators, ramp generators) · LIEC [Vol. III Ch. 8: Differentiator and integrator circuits](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_8.html#xtocid907210) · LIEC [Vol. VI Ch. 6: Integrator](https://www.ibiblio.org/kuphaldt/electricCircuits/Exper/EXP_6.html#xtocid94585), [555 ramp generator](https://www.ibiblio.org/kuphaldt/electricCircuits/Exper/EXP_6.html#xtocid94587) · Practise: [Side quest 10](beginner_side_quest_10/README.md) · Kopski: Board 2 (Part 1 Fig. 4)

### Comparator

A circuit that answers one question: is input A above input B? Its output snaps fully high or low. Add positive
feedback for hysteresis. Board 2 uses two inverters as a comparator with hysteresis to decide when the ramp resets.

**Learn more:** *AoE3* Ch. 4 · LIEC [Vol. VI Ch. 6: Voltage comparator](https://www.ibiblio.org/kuphaldt/electricCircuits/Exper/EXP_6.html#xtocid94581) · Kopski: Board 2

### Quartz crystals

A quartz crystal vibrates mechanically at one very exact frequency and behaves like an LC circuit with an enormous Q.
Crystal oscillators are typically accurate to tens of parts per million (ppm), far better than RC or LC oscillators.

**Learn more:** *AoE3* Ch. 7 (quartz crystals) · Practise: [Side quest 13](beginner_side_quest_13/README.md)

### Pierce, Colpitts and VXO oscillators

The **Pierce** oscillator (an inverter, a crystal and two capacitors) is the standard logic-gate crystal oscillator.
The **Colpitts** uses a capacitive divider for feedback: the SA602's internal oscillator is a Colpitts, and so is
Kopski's varactor-tuned first LO. A **VXO** "pulls" a crystal's frequency slightly with a trimmer capacitor.

**Learn more:** *AoE3* Ch. 7 (CMOS Pierce oscillator) · Practise: [Side quest 13](beginner_side_quest_13/README.md) (Pierce), [Side quest 17](beginner_side_quest_17/README.md) (Colpitts VXO) · Kopski: first LO (Part 1 Fig. 2)

### Packaged oscillators and ppm

A crystal oscillator "can" contains crystal and circuit: give it 5 V and ground and it outputs a square wave. Accuracy
is quoted in **ppm**: 50 ppm at 10 MHz = ±500 Hz. You can measure yours by zero-beating against WWV.

**Learn more:** *AoE3* Ch. 7 (packaged oscillators, stability) · Practise: [Side quest 14](beginner_side_quest_14/README.md) · Kopski: comb generator (Part 2 Fig. 11)

## Amplifiers

### Gain and decibels

Gain is output ÷ input. In decibels: voltage gain (dB) = 20 log₁₀(V_out / V_in); power gain (dB) = 10 log₁₀(P_out / P_in).
×10 in voltage = 20 dB; ×100 = 40 dB; ×2 ≈ 6 dB.

**Learn more:** *AoE3* Ch. 1 (decibels) · LIEC [Vol. III Ch. 1: Amplifiers and active devices](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_1.html)

### LM386 audio amplifier

A small IC power amplifier for speakers. From its datasheet: gain 20 with pins 1 and 8 open, 200 with 10 µF between
them; a large output coupling capacitor; and a **Zobel network** (about 10 Ω + 0.047 µF) on the output to stop it
oscillating. It's the "ears" of Side quests 16 and 17.

**Learn more:** *AoE3* Ch. 2 (push-pull output stages) · LIEC [Vol. VI Ch. 6: Class B audio amplifier](https://www.ibiblio.org/kuphaldt/electricCircuits/Exper/EXP_6.html#xtocid94589) · Practise: [Side quest 11](beginner_side_quest_11/README.md)

### Input and output impedance

A stage "sees" the next stage as a load (its input impedance) and drives it through its own output impedance. Signals
pass well from a low output impedance into a high input impedance: the same rule as loading a divider.

**Learn more:** *AoE3* Ch. 1–2 · LIEC [Vol. III Ch. 4: Amplifier impedances](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_4.html#xtocid903616) · Practise: [Side quest 2](beginner_side_quest_2/README.md)

## Signals and spectra

### AC, frequency and period

An AC signal repeats. **Frequency** (hertz, Hz) is how many times per second; **period** = 1 / frequency. 10 MHz has
a 100 ns period. On a scope, measure one cycle's width in divisions × the time/div setting.

**Learn more:** *AoE3* Ch. 1 (signals) · LIEC [Vol. II Ch. 1: What is alternating current?](https://www.ibiblio.org/kuphaldt/electricCircuits/AC/AC_1.html#xtocid88670), [AC waveforms](https://www.ibiblio.org/kuphaldt/electricCircuits/AC/AC_1.html#xtocid88671)

### Peak, peak-to-peak and RMS

A sine wave of 1 V peak swings 2 V peak-to-peak and has an RMS value of 0.707 V (the DC voltage that would heat a
resistor equally). Scopes show peak-to-peak; meters usually show RMS.

**Learn more:** LIEC [Vol. II Ch. 1: Measurements of AC magnitude](https://www.ibiblio.org/kuphaldt/electricCircuits/AC/AC_1.html#xtocid88672)

### dBm

Power relative to 1 milliwatt: 0 dBm = 1 mW, −30 dBm = 1 µW, −80 dBm = 10 pW. In a 50 Ω system, 0 dBm ≈ 0.224 V RMS.
Kopski quotes the HSA's sensitivity as better than −80 dBm (about 22 µV RMS on a 50 Ω line), and its comb as about
−30 dBm.

**Learn more:** *AoE3* Ch. 1 (decibels) · Kopski: Part 1 introduction; Part 3 amplitude calibration

### Harmonics and Fourier

Any repeating waveform is a sum of sine waves: the fundamental plus **harmonics** at whole-number multiples. A square
wave has strong odd harmonics; a narrow pulse has all of them. That is exactly what a spectrum analyzer displays.

**Learn more:** *AoE3* Ch. 1 · LIEC [Vol. II Ch. 7: Mixed-frequency AC signals](https://www.ibiblio.org/kuphaldt/electricCircuits/AC/AC_7.html), [Square wave signals](https://www.ibiblio.org/kuphaldt/electricCircuits/AC/AC_7.html#xtocid89211), [More on spectrum analysis](https://www.ibiblio.org/kuphaldt/electricCircuits/AC/AC_7.html#xtocid89213) · Practise: [Side quest 13](beginner_side_quest_13/README.md), [Side quest 14](beginner_side_quest_14/README.md)

### Comb generator

A 10 MHz square-wave oscillator makes a "picket fence" of spikes at 10, 20, 30 … 100 MHz. The HSA uses it as a
built-in ruler for frequency (one line every 10 MHz) and amplitude (about −30 dBm).

**Learn more:** Practise: [Side quest 14](beginner_side_quest_14/README.md) · Kopski: comb generator subassembly (Part 1 Fig. 2, Part 2 Fig. 11); alignment in Part 3

### Filters

**Low-pass** passes low frequencies, **high-pass** high ones, **band-pass** one band, **band-stop** rejects one
band. A simple RC filter's corner frequency is f = 1 / (2πRC). The HSA's double-tuned 145 MHz band-pass filter decides
which slice of spectrum gets through.

**Learn more:** *AoE3* Ch. 1 and Ch. 6 (filters) · LIEC [Vol. II Ch. 8: Filters](https://www.ibiblio.org/kuphaldt/electricCircuits/AC/AC_8.html), [Band-pass filters](https://www.ibiblio.org/kuphaldt/electricCircuits/AC/AC_8.html#xtocid89303), [Resonant filters](https://www.ibiblio.org/kuphaldt/electricCircuits/AC/AC_8.html#xtocid89305) · Kopski: L3/L4 filter (Part 1 Fig. 2)

### Carrier and modulation

A radio transmitter sends a **carrier** (a steady RF sine wave). Changing it carries information: switching it on and
off (CW Morse, or Side quest 12's tone) or varying its strength (AM).

**Learn more:** *AoE3* Ch. 1 (the AM radio example) · LIEC [Vol. II Ch. 1: Principles of radio](https://www.ibiblio.org/kuphaldt/electricCircuits/AC/AC_1.html#xtocid88675) · Practise: [Side quest 12](beginner_side_quest_12/README.md)

### Software-defined radio (SDR)

An RTL-SDR dongle and a program such as SDR++ show a slice of the radio spectrum as a moving graph and waterfall: a
spectrum analyzer on your laptop. Use it to see the carriers and harmonics from the side quests before the HSA works.

**Learn more:** Bookmarks: RTL-SDR quick-start guide, SDR++ · Practise: [Side quest 13](beginner_side_quest_13/README.md) to [Side quest 17](beginner_side_quest_17/README.md)

## Radio and mixing

### Mixer

A mixer multiplies two signals. Out come the **sum and difference** frequencies: f₁ + f₂ and |f₁ − f₂|. 50 MHz mixed
with 195 MHz gives 245 MHz and 145 MHz. A mixer is how a radio moves a signal to a different frequency.

**Learn more:** *AoE3* Ch. 1 (frequency translation in the AM radio example) · LIEC [Vol. II Ch. 7: Mixed-frequency AC signals](https://www.ibiblio.org/kuphaldt/electricCircuits/AC/AC_7.html) · Practise: [Side quest 15](beginner_side_quest_15/README.md)

### The SA602 / NE602

An 8-pin chip with a double-balanced mixer and an oscillator transistor: RF in on pins 1–2, ground on pin 3, outputs on
pins 4–5, oscillator on pins 6–7, supply (4.5–8 V) on pin 8. An external LO needs at least 200 mV p-p into pin 6
through a capacitor. The HSA uses two.

**Learn more:** Bookmarks: SA602A datasheet · Practise: [Side quest 15](beginner_side_quest_15/README.md), [Side quest 16](beginner_side_quest_16/README.md), [Side quest 17](beginner_side_quest_17/README.md) · Kopski: IC1 and IC2 on the RF module (Part 1 Fig. 2)

### Local oscillator (LO)

The oscillator that feeds a mixer. Tune the LO and you tune the receiver. In the HSA, the first LO is **swept** from
about 145 to 245 MHz by the varactor; the second LO is **fixed** at 145 MHz.

**Learn more:** *AoE3* Ch. 7 · Practise: [Side quest 15](beginner_side_quest_15/README.md) · Kopski: Part 1 Fig. 2

### Direct-conversion receiver

Set the LO right on the signal's frequency and the difference frequency is **audio**: the receiver turns RF straight
into sound. Simple and sensitive, and a great first receiver.

**Learn more:** *AoE* 2nd ed. Ch. 13 (receivers and mixers) · Bookmarks: G3OOU's direct-conversion receiver · Practise: [Side quest 16](beginner_side_quest_16/README.md), [Side quest 17](beginner_side_quest_17/README.md)

### Superheterodyne and IF

A **superhet** mixes every incoming signal to one fixed **intermediate frequency (IF)**, where a single good filter
does the selecting. The HSA is a double-conversion superhet: first IF 145 MHz, then down to near 0 Hz.

**Learn more:** *AoE3* Ch. 1 (AM radio) · *Experimental Methods in RF Design* · LIEC [Vol. III Ch. 9: Radio circuits](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_9.html#xtocid908112) · Kopski: Part 1, theory of operation

### Up-conversion and images

The HSA's first IF (145 MHz) is **above** the whole 0–100 MHz input range. An input at f lands on the IF when the LO is
at 145 + f MHz. The other input that would also reach the IF (the **image**, at LO + 145 MHz = 290–390 MHz) is far
outside the band, so it is easy to keep out.

**Learn more:** *Experimental Methods in RF Design* · Kopski: Part 1 ("the 195 MHz point of the sweep mixes with the 50 MHz signal")

### Zero beat

When two signals are at the same frequency, their difference is 0 Hz. As the HSA's sweep passes a signal, the second
mixer's output sweeps from zero up to a few hundred kHz: a short burst of "beat". In Side quest 14 you zero-beat your
10 MHz oscillator against WWV to measure its error.

**Learn more:** Practise: [Side quest 14](beginner_side_quest_14/README.md), [Side quest 16](beginner_side_quest_16/README.md) · Kopski: Part 1 (heterodyne output from zero beat to low hundreds of kHz)

### WWV

NIST's time station broadcasts on 2.5, 5, 10, 15 and 20 MHz from Colorado, with carriers held to an atomic clock. A
free, exact frequency reference for checking your oscillators.

**Learn more:** Bookmarks: NIST radio station WWV · Practise: [Side quest 14](beginner_side_quest_14/README.md), [Side quest 16](beginner_side_quest_16/README.md)

## The Kopski analyzer

### What a spectrum analyzer shows

An oscilloscope shows **voltage against time**. A spectrum analyzer shows **strength against frequency**: one spike
for each frequency present. The HSA covers low MHz to 100 MHz, uses your scope as its screen, and cost under $100 in
1996. Kopski was inspired by radio-control model planes, whose transmitters he wanted to check.

**Learn more:** LIEC [Vol. II Ch. 7: More on spectrum analysis](https://www.ibiblio.org/kuphaldt/electricCircuits/AC/AC_7.html#xtocid89213) · Bookmarks: W2AEW spectrum analyzer basics · Kopski: Part 1 introduction

### The four boards

1. **DC/DC converter and regulators**: 12 V in; +5 V, V+ (5–7 V) and +33 V out.
2. **Sweep generator**: the tuning ramp, the scope trigger and the LO boost.
3. **RF module**: two SA602s, the varactor-tuned first LO, the 145 MHz filter, and the preamp and comb generator subassemblies.
4. **Log amplifier**: turns the beat into a voltage that reads in dB.

**Learn more:** Build plan (☰ menu), section 1 · Kopski: Part 1 Fig. 1 (block diagram)

### Swept tuning

Board 2's ramp drives the varactor, so the receiver tunes across the band about every 11 ms. The same ramp's reset
triggers the scope, so the scope's left edge is always the start of the sweep: the horizontal axis becomes a tuning
dial. With the article's settings, 1 ms/div = 10 MHz/div.

**Learn more:** *AoE3* Ch. 7 · Practise: [Side quest 10](beginner_side_quest_10/README.md) · Kopski: Part 1 Fig. 4, Part 3 alignment

### Sweep shaping (piecewise-linear)

A varactor's frequency doesn't change evenly with voltage, so Board 2 bends the 4–30 V sweep on purpose with a
**piecewise-linear** network (Q4–Q7 and trimmers R24–R27): straight segments that together approximate the curve
needed. Then every scope division is the same number of MHz. The "LO boost" evens out the response below 30 MHz.

**Learn more:** *AoE3* Ch. 2 (transistor circuits) · Kopski: Board 2 (Part 1 Fig. 4); trimmer settings in Part 3

### IF attenuator and overload

Too strong a signal overloads a mixer and creates false spikes. The second converter overloads first, so Kopski puts a
switchable 20 dB **IF attenuator** (S2) just before it. There is also a −20 dB position on the input switch (S1).

**Learn more:** Kopski: Part 1 (RF module description), Part 3 (using the HSA)

### 50 Ω, Hi-Z and transmission lines

Most RF gear is built for **50 Ω** cables and loads; a cable that isn't terminated in its characteristic impedance
reflects signals. The HSA's input switch S1 selects Hi-Z (like a scope probe), 50 Ω (a terminated input), or −20 dB.

**Learn more:** LIEC [Vol. II Ch. 14: Transmission lines](https://www.ibiblio.org/kuphaldt/electricCircuits/AC/AC_14.html), [A 50-ohm cable?](https://www.ibiblio.org/kuphaldt/electricCircuits/AC/AC_14.html#xtocid89840), [Characteristic impedance](https://www.ibiblio.org/kuphaldt/electricCircuits/AC/AC_14.html#xtocid89842) · Kopski: input attenuator (Part 1 Fig. 2)

### RF layout and ground planes

At 100+ MHz every wire is also an inductor and an antenna. The RF module is built on double-sided copper-clad board,
with short leads, lots of ground and ferrite beads, unlike the perfboard used for the low-frequency boards.

**Learn more:** LIEC [Vol. III Ch. 4: BJT quirks](https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_4.html#xtocid903619) · *Experimental Methods in RF Design* · Kopski: Part 2 (RF module construction)

### Preamplifier

Two 2N3906 transistors after the second mixer boost the low-frequency beat before the log amp. Ray's notes call this
step the "RF amplifier", but it amplifies signals from 0 to a few hundred kHz.

**Learn more:** Practise: [Side quest 9](beginner_side_quest_9/README.md) · Kopski: preamplifier subassembly (Part 2 Fig. 10)

### Logarithmic amplifier

Its output rises by the same amount for every **10×** increase in input, so the screen shows strong and weak signals
at the same time. Board 4 builds this from several stages of about 10 dB gain whose outputs add as they saturate one
after another (a **piecewise-linear synthesized log amp**). Q1/Q2 act as detectors. Target: **100 mV per 10 dB**.

**Learn more:** *AoE3* Ch. 1 (decibels) and Ch. 2 · Practise: [Side quest 3](beginner_side_quest_3/README.md) (the diode's log law), [Side quest 9](beginner_side_quest_9/README.md) (gain stages) · Kopski: Board 4 (Part 1 Fig. 5, Part 2 Fig. 7)

### Resolution, dynamic range and noise floor

**Resolution** is how close two signals can be and still show as separate spikes; it is set by the IF bandwidth
(Kopski: about 100 kHz is adequate). **Dynamic range** is the span from the largest to the smallest signal shown at once
(over 50 dB). The **noise floor** is the grassy baseline; the weakest signal you can see sits just above it.

**Learn more:** Bookmarks: W2AEW spectrum analyzer basics · Kopski: Part 1 introduction and theory

### The scope as the display

Log-amp output → the scope's **Y** (vertical) input; sweep-board trigger → the scope's **external trigger**. Kopski
starts with AC coupling, 0.1 V/div and 1 ms/div. A stable display needs the scope to trigger on the HSA's pulse.

**Learn more:** Bookmarks: W2AEW (oscilloscope videos) · Kopski: Part 3 (hooking up and using the HSA)

### Alignment

Tuning the trimmers so the instrument reads correctly: peak the 145 MHz filter and the second LO with a 145 MHz source
(a 2 m handheld on low power, near the filter); set the sweep so the comb lines fall every 10 MHz; set the log-amp
slope to 100 mV per 10 dB with the −30 dBm comb.

**Learn more:** Build plan, meeting 12 · Kopski: Part 3
