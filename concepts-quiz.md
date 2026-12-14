# Concepts Quiz

Questions on the ideas in **Concepts**, the beginner side quests and Kopski's three articles. Pick an answer and press
**Check**, or answer several and press **Grade quiz** at the bottom. Your answers are saved in this browser. Each
explanation links back to the concept card and the side quest where you can try it.

## Bench skills and safety

### To measure the current through an LED, how do you connect the multimeter?
Added: 2026-12-13T18:23:49-06:00

- [ ] Across the LED (in parallel), on a voltage range
- [x] In series: break the circuit and put the meter in the gap, with the red lead in the current jack
- [ ] Across the battery, on a current range
- [ ] Across the resistor, on the resistance range

Current flows *through* a part, so the meter has to be in its path. Putting a meter set to current across a supply
is a short circuit. See [Using a multimeter](concepts.md#using-a-multimeter) and [Side quest 1](beginner_side_quest_1/README.md).

### When should you measure a resistance in a circuit?
Added: 2026-12-13T18:23:49-06:00

- [ ] While the circuit is powered, so you see the real value
- [x] With the power off (and ideally one lead of the part lifted)
- [ ] Only with the meter on a current range
- [ ] Never: resistance can only be read from the colour bands

An ohmmeter supplies its own small current; outside voltages upset the reading. See [Using a multimeter](concepts.md#using-a-multimeter).

### In a typical breadboard, which holes are connected together?
Added: 2026-12-13T18:23:49-06:00

- [ ] Every hole in the same long column
- [x] The five holes in a short row, plus each long power rail
- [ ] Every hole on the board
- [ ] No holes: you must add wires between all of them

See [Breadboards](concepts.md#breadboards) and [Side quest 1](beginner_side_quest_1/README.md).

### You power a new board from a bench supply for the first time. What should you do?
Added: 2026-12-13T18:23:49-06:00

- [ ] Set the supply to 12 V, then connect the board
- [x] Start at 0 V and raise the voltage slowly while watching the current
- [ ] Connect the batteries; bench supplies are only for later tests
- [ ] Turn the current limit to maximum so nothing limits the board

Every board test in Kopski's Part 2 does this: a short shows up as high current before anything burns. See
[Smoke test](concepts.md#smoke-test-raise-the-supply-slowly).

### Which are good ways to protect CMOS chips from static? (Select all.)
Added: 2026-12-13T18:23:49-06:00

- [x] Touch grounded metal before handling them
- [x] Keep them in their conductive foam until you need them
- [x] Fit them into sockets last, after soldering
- [ ] Rub them on your sleeve to clean the pins

See [Static electricity and CMOS chips](concepts.md#static-electricity-and-cmos-chips).

### What does a good solder joint look like?
Added: 2026-12-13T18:23:49-06:00

- [ ] A dull grey ball sitting on top of the pad
- [x] Shiny and smoothly flowed onto both the pad and the lead, like a small volcano
- [ ] As much solder as the pad will hold
- [ ] Any shape, as long as the lead doesn't move

A dull, balled joint is "cold" and may not conduct. See [Soldering](concepts.md#soldering) and [Side quest 4](beginner_side_quest_4/README.md).

## DC circuits

### A red LED (about 2 V) runs from 5 V through a 330 Ω resistor. Roughly what current flows?
Added: 2026-12-13T18:23:49-06:00

- [ ] 1.5 mA
- [x] 9 mA
- [ ] 15 mA
- [ ] 150 mA

The resistor has about 5 − 2 = 3 V across it, and I = V / R = 3 / 330 ≈ 9 mA. See [Ohm's law](concepts.md#ohm-s-law).

### Why does an LED always need a series resistor?
Added: 2026-12-13T18:23:49-06:00

- [ ] To make it brighter
- [x] An LED has almost no resistance of its own to limit the current, so it would draw too much and burn out
- [ ] To change its colour
- [ ] Only blue LEDs need one

See [Ohm's law](concepts.md#ohm-s-law) and [Side quest 1](beginner_side_quest_1/README.md).

### What are the colour bands of a 10 kΩ, 5 % resistor?
Added: 2026-12-13T18:23:49-06:00

- [ ] Black-brown-orange-gold
- [x] Brown-black-orange-gold
- [ ] Brown-black-red-gold
- [ ] Orange-black-brown-gold

1, 0, × 1000, ± 5 %. Brown-black-**red** would be 1 kΩ. See [Resistor colour code](concepts.md#resistor-colour-code).

### A 10 kΩ / 10 kΩ divider is fed from 12 V. What is its output with nothing connected?
Added: 2026-12-13T18:23:49-06:00

- [ ] 12 V
- [x] 6 V
- [ ] 4 V
- [ ] 0.6 V

Vout = Vin × R2 / (R1 + R2) = 12 × 10 / 20 = 6 V. See [Voltage divider](concepts.md#voltage-divider) and [Side quest 2](beginner_side_quest_2/README.md).

### You connect a 10 kΩ load to that 10 kΩ / 10 kΩ divider. What happens to its output?
Added: 2026-12-13T18:23:49-06:00

- [ ] It stays at 6 V
- [x] It sags to 4 V
- [ ] It rises to 8 V
- [ ] It drops to 0 V

The load is in parallel with the bottom resistor (10 k ∥ 10 k = 5 k), so Vout = 12 × 5 / 15 = 4 V. The divider's
Thévenin resistance is 5 kΩ; the rule of thumb is a load at least 10× that. See
[Loading and Thévenin's equivalent](concepts.md#loading-and-th-venin-s-equivalent).

### Two 1 kΩ resistors are connected in parallel. What is the total resistance?
Added: 2026-12-13T18:23:49-06:00

- [ ] 2 kΩ
- [ ] 1 kΩ
- [x] 500 Ω
- [ ] 250 Ω

Two equal resistors in parallel make half the value. In series they would make 2 kΩ. See [Series and parallel](concepts.md#series-and-parallel).

### A resistor has 5 V across it and 50 mA through it. What power does it dissipate, and is a ¼ W part OK?
Added: 2026-12-13T18:23:49-06:00

- [ ] 25 mW, fine
- [x] 250 mW: right at the ¼ W limit, so use a ½ W part
- [ ] 2.5 W, far too much
- [ ] 10 mW, fine

P = V × I = 5 × 0.05 = 0.25 W. Leave a margin. See [Power](concepts.md#power).

### What does Kirchhoff's voltage law (KVL) say?
Added: 2026-12-13T18:23:49-06:00

- [ ] The current into a node equals the current out
- [x] The voltages around any closed loop add up to zero
- [ ] Voltage equals current times resistance
- [ ] Power equals voltage times current

The current rule is KCL. See [Kirchhoff's laws](concepts.md#kirchhoff-s-laws).

### Wired with only two of its three pins (one end and the wiper), a potentiometer acts as…
Added: 2026-12-13T18:23:49-06:00

- [ ] A voltage divider
- [x] A variable resistor
- [ ] A capacitor
- [ ] A switch

With all three pins it is a divider. See [Potentiometers and trimmers](concepts.md#potentiometers-and-trimmers) and [Side quest 2](beginner_side_quest_2/README.md).

## Capacitors, inductors and time

### A ceramic capacitor is marked 104. What is its value?
Added: 2026-12-13T18:23:49-06:00

- [ ] 104 pF
- [ ] 10 nF
- [x] 0.1 µF (100 nF)
- [ ] 104 µF

10 followed by 4 zeros, in picofarads: 100 000 pF = 100 nF = 0.1 µF. See [Capacitor codes and polarity](concepts.md#capacitor-codes-and-polarity).

### On an electrolytic capacitor, what does the stripe usually mark?
Added: 2026-12-13T18:23:49-06:00

- [ ] The positive lead
- [x] The negative lead
- [ ] The voltage rating
- [ ] Nothing: electrolytics aren't polarised

Fit it backwards and it can fail, sometimes violently. See [Capacitor codes and polarity](concepts.md#capacitor-codes-and-polarity) and [Side quest 5](beginner_side_quest_5/README.md).

### What is the time constant of 100 kΩ and 10 µF?
Added: 2026-12-13T18:23:49-06:00

- [ ] 0.1 s
- [x] 1 s
- [ ] 10 s
- [ ] 1 ms

τ = R × C = 100 000 × 0.000 01 = 1 s. See [RC time constant](concepts.md#rc-time-constant).

### After one time constant (τ), how far has a capacitor charged towards the supply voltage?
Added: 2026-12-13T18:23:49-06:00

- [ ] 37 %
- [ ] 50 %
- [x] About 63 %
- [ ] 100 %

It's basically full after about 5τ. The curve is exponential, not a straight line (compare Side quest 10's ramp).
See [RC time constant](concepts.md#rc-time-constant) and [Side quest 5](beginner_side_quest_5/README.md).

### Why does a relay coil need a diode across it?
Added: 2026-12-13T18:23:49-06:00

- [ ] To make the relay switch faster
- [x] To absorb the voltage spike (inductive kick) when the current is switched off
- [ ] To protect against reversed batteries
- [ ] To light up when the relay is on

See [Inductors and inductive kick](concepts.md#inductors-and-inductive-kick) and [Side quest 6](beginner_side_quest_6/README.md).

### An LC circuit resonates at f = 1 / (2π√(LC)). If you increase C, the resonant frequency…
Added: 2026-12-13T18:23:49-06:00

- [ ] Rises
- [x] Falls
- [ ] Stays the same
- [ ] Becomes zero

That's why a varactor whose capacitance *falls* with voltage makes the HSA's oscillator frequency *rise*. See
[LC resonance and tuned circuits](concepts.md#lc-resonance-and-tuned-circuits).

### As frequency rises, a capacitor's reactance…
Added: 2026-12-13T18:23:49-06:00

- [ ] Rises
- [x] Falls
- [ ] Stays the same
- [ ] Becomes infinite

X_C = 1 / (2πfC). A 0.001 µF capacitor is about 1 Ω at 145 MHz, so it makes a good RF bypass. See [Reactance and impedance](concepts.md#reactance-and-impedance).

## Diodes

### About how much voltage does a forward-biased silicon diode such as the 1N4148 drop?
Added: 2026-12-13T18:23:49-06:00

- [ ] 0.1 V
- [x] 0.6–0.7 V
- [ ] 2 V
- [ ] 5 V

Red LEDs drop about 2 V. See [The diode: a one-way valve](concepts.md#the-diode-a-one-way-valve) and [Side quest 3](beginner_side_quest_3/README.md).

### Increase a diode's current 10× and its forward voltage rises by about…
Added: 2026-12-13T18:23:49-06:00

- [ ] 10 times as much
- [ ] 0.6 V
- [x] 60 mV
- [ ] Nothing at all

This logarithmic behaviour is the idea behind log amplifiers. See [The diode law](concepts.md#the-diode-law-60-mv-per-decade).

### Which end of a diode is the cathode?
Added: 2026-12-13T18:23:49-06:00

- [x] The end with the stripe
- [ ] The end without the stripe
- [ ] The longer lead
- [ ] Either: diodes are symmetrical

Conventional current flows from anode to cathode. See [The diode: a one-way valve](concepts.md#the-diode-a-one-way-valve).

### What does a varactor (varicap) diode do in the HSA?
Added: 2026-12-13T18:23:49-06:00

- [ ] Rectifies the battery voltage
- [x] Acts as a voltage-controlled capacitor that tunes the first local oscillator
- [ ] Lights up when the comb is on
- [ ] Protects the input from overload

As the sweep goes from about 4 to 30 V, the MV209's capacitance falls and the LO sweeps from about 145 to 245 MHz.
See [Varactor (varicap) diode](concepts.md#varactor-varicap-diode).

### How does Board 1 make +33 V from a 12 V battery?
Added: 2026-12-13T18:23:49-06:00

- [ ] With a step-up transformer
- [x] With a diode–capacitor voltage multiplier (charge pump) driven by a ~65 kHz Schmitt oscillator
- [ ] By connecting three batteries in series
- [ ] With a 78L05 regulator

Q1 and Q2 regulate it. See [Voltage multipliers (charge pumps)](concepts.md#voltage-multipliers-charge-pumps) and
[The DC/DC converter and shielding](concepts.md#the-dc-dc-converter-and-shielding).

### A diode followed by a capacitor charges up to the peak of an AC signal. This is called a…
Added: 2026-12-13T18:23:49-06:00

- [ ] Clipper
- [x] Peak detector
- [ ] Mixer
- [ ] Varactor

See [Rectifiers and peak detectors](concepts.md#rectifiers-and-peak-detectors).

## Transistors

### A saturated (fully on) 2N3904 switch has about how much voltage from collector to emitter?
Added: 2026-12-13T18:23:49-06:00

- [x] 0.1–0.2 V
- [ ] 0.6 V
- [ ] Half the supply voltage
- [ ] The full supply voltage

See [The transistor as a switch](concepts.md#the-transistor-as-a-switch) and [Side quest 6](beginner_side_quest_6/README.md).

### A transistor has 50 µA of base current and β = 200 in the active region. What collector current flows?
Added: 2026-12-13T18:23:49-06:00

- [ ] 250 µA
- [ ] 4 mA
- [x] 10 mA
- [ ] 200 mA

I_C = β × I_B = 200 × 50 µA = 10 mA. But β varies a lot between transistors, so good circuits don't rely on it. See
[Current gain, hFE (β)](concepts.md#current-gain-hfe-).

### Why should a good amplifier design not depend on the transistor's β?
Added: 2026-12-13T18:23:49-06:00

- [ ] β is always exactly 100
- [x] β varies widely between transistors of the same type and with temperature
- [ ] β only matters for PNP transistors
- [ ] β is only defined when the transistor is off

See [Current gain, hFE (β)](concepts.md#current-gain-hfe-) and [Side quest 9](beginner_side_quest_9/README.md).

### A common-emitter stage has R_C = 4.7 kΩ and R_E = 470 Ω (no bypass capacitor). What is its voltage gain?
Added: 2026-12-13T18:23:49-06:00

- [ ] +1
- [x] About −10
- [ ] About −470
- [ ] About +100

Gain ≈ −R_C / R_E = −4700 / 470 = −10. The minus sign means the output is inverted. See [Common-emitter amplifier](concepts.md#common-emitter-amplifier).

### What does an emitter follower do?
Added: 2026-12-13T18:23:49-06:00

- [ ] Gives a voltage gain of about 100
- [x] Gives a voltage gain of about 1 but can drive a much heavier load
- [ ] Inverts the signal
- [ ] Turns AC into DC

See [Emitter follower](concepts.md#emitter-follower).

### Why does Side quest 10 put two diodes on the current source's base?
Added: 2026-12-13T18:23:49-06:00

- [ ] To make it oscillate
- [x] They set the base voltage and cancel the transistor's own ~0.6 V drop as temperature changes
- [ ] To protect against a reversed battery
- [ ] To light up when current flows

See [Current sources and current mirrors](concepts.md#current-sources-and-current-mirrors) and [Side quest 10](beginner_side_quest_10/README.md).

### Which kind of feedback makes oscillators and gives a Schmitt trigger its hysteresis?
Added: 2026-12-13T18:23:49-06:00

- [ ] Negative feedback
- [x] Positive feedback
- [ ] No feedback
- [ ] Inductive feedback

Negative feedback trades gain for stability and accuracy. See [Feedback](concepts.md#feedback).

## Power supplies

### A 78L05 regulator needs about how much more voltage in than out?
Added: 2026-12-13T18:23:49-06:00

- [ ] None: 5 V in, 5 V out
- [ ] 0.1 V
- [x] About 2 V
- [ ] At least 20 V

Below that it "drops out" and stops regulating. See [Linear regulators (78L05)](concepts.md#linear-regulators-78l05) and [Side quest 4](beginner_side_quest_4/README.md).

### Where should a decoupling (bypass) capacitor go?
Added: 2026-12-13T18:23:49-06:00

- [ ] Anywhere on the board
- [x] From the chip's supply pin to ground, as close to the pin as possible
- [ ] In series with the supply wire
- [ ] Across the battery only

See [Decoupling (bypass) capacitors](concepts.md#decoupling-bypass-capacitors).

### Why does Kopski cover the DC/DC board with an aluminium shield?
Added: 2026-12-13T18:23:49-06:00

- [ ] To keep it cool
- [x] Its switching circuit makes noise that must be kept out of the RF circuits
- [ ] To protect it from static
- [ ] It is only for looks

See [The DC/DC converter and shielding](concepts.md#the-dc-dc-converter-and-shielding).

## Oscillators and timing

### Each half of a two-transistor astable multivibrator lasts about…
Added: 2026-12-13T18:23:49-06:00

- [ ] R × C
- [x] 0.69 × R × C
- [ ] 5 × R × C
- [ ] 1 / (2πRC)

See [Astable multivibrator](concepts.md#astable-multivibrator) and [Side quest 7](beginner_side_quest_7/README.md).

### Why should the Side quest 7 blinker run from 5 V rather than 12 V?
Added: 2026-12-13T18:23:49-06:00

- [ ] The LEDs would be too bright
- [x] The bases are pulled below their emitters, and a 2N3904's base–emitter junction breaks down at about 6 V reverse
- [ ] The capacitors are rated for 5 V only
- [ ] It would blink too slowly

See [Astable multivibrator](concepts.md#astable-multivibrator).

### What is hysteresis in a Schmitt trigger?
Added: 2026-12-13T18:23:49-06:00

- [ ] A delay before the output changes
- [x] It switches at two different input thresholds, one going up and a lower one going down
- [ ] It amplifies by exactly 10
- [ ] It only works with crystals

See [Hysteresis and the Schmitt trigger](concepts.md#hysteresis-and-the-schmitt-trigger) and [Side quest 8](beginner_side_quest_8/README.md).

### What should you do with the unused inputs of a CMOS chip such as the CD40106?
Added: 2026-12-13T18:23:49-06:00

- [ ] Leave them unconnected
- [x] Connect each one to ground or to the supply
- [ ] Connect them to the output
- [ ] Cut the pins off

A floating CMOS input drifts and can make the whole chip misbehave. See [CMOS logic and unused inputs](concepts.md#cmos-logic-and-unused-inputs).

### Why use a CD4069**UB** rather than a 74HC04 in the 74C04 sockets?
Added: 2026-12-13T18:23:49-06:00

- [ ] It's cheaper
- [x] Unbuffered inverters have modest gain and work well as analog amplifiers and oscillators; buffered ones tend to oscillate unwantedly
- [ ] It runs on 12 V only
- [ ] The 74HC04 has a different pinout

See [Unbuffered inverters](concepts.md#unbuffered-inverters-the-ub-in-cd4069ub) and [Side quest 12](beginner_side_quest_12/README.md).

### Why is the ramp from a current source straight, while an RC charge is curved?
Added: 2026-12-13T18:23:49-06:00

- [ ] The current source uses a bigger capacitor
- [x] A constant current charges the capacitor at a constant rate; through a resistor the current falls as the capacitor charges
- [ ] Current sources only work at audio frequencies
- [ ] It isn't: both are curved

See [Integrator and ramp (sawtooth) generator](concepts.md#integrator-and-ramp-sawtooth-generator) and [Side quest 10](beginner_side_quest_10/README.md).

### Why are crystal oscillators so much more stable than RC oscillators?
Added: 2026-12-13T18:23:49-06:00

- [ ] They use more power
- [x] A quartz crystal vibrates at one exact frequency, like an LC circuit with an enormous Q
- [ ] They run from a regulated supply
- [ ] They have no capacitors

See [Quartz crystals](concepts.md#quartz-crystals) and [Side quest 13](beginner_side_quest_13/README.md).

### A 10 MHz oscillator is accurate to 50 ppm. How far off could it be?
Added: 2026-12-13T18:23:49-06:00

- [ ] ±50 Hz
- [x] ±500 Hz
- [ ] ±5 kHz
- [ ] ±50 kHz

50 parts per million of 10 000 000 Hz = 500 Hz. See [Packaged oscillators and ppm](concepts.md#packaged-oscillators-and-ppm) and [Side quest 14](beginner_side_quest_14/README.md).

### Which oscillator types appear in the side quests and the HSA? (Select all.)
Added: 2026-12-13T18:23:49-06:00

- [x] Pierce crystal oscillator (logic inverter)
- [x] Colpitts (the SA602's internal oscillator and Kopski's first LO)
- [x] Schmitt-trigger RC oscillator
- [ ] Magnetron

See [Pierce, Colpitts and VXO oscillators](concepts.md#pierce-colpitts-and-vxo-oscillators).

## Amplifiers and signals

### A voltage gain of 100 is how many decibels?
Added: 2026-12-13T18:23:49-06:00

- [ ] 10 dB
- [ ] 20 dB
- [x] 40 dB
- [ ] 100 dB

20 log₁₀(100) = 40 dB. ×10 = 20 dB, ×2 ≈ 6 dB. See [Gain and decibels](concepts.md#gain-and-decibels).

### How do you set an LM386 for a gain of 200?
Added: 2026-12-13T18:23:49-06:00

- [ ] Leave pins 1 and 8 open
- [x] Put a 10 µF capacitor between pins 1 and 8
- [ ] Use a 200 Ω resistor on the output
- [ ] Run it from 20 V

Open, its gain is 20. See [LM386 audio amplifier](concepts.md#lm386-audio-amplifier) and [Side quest 11](beginner_side_quest_11/README.md).

### What is the Zobel network (about 10 Ω + 0.047 µF) on the LM386's output for?
Added: 2026-12-13T18:23:49-06:00

- [ ] To set the gain
- [x] To stop the amplifier oscillating at high frequencies
- [ ] To filter out bass
- [ ] To protect the speaker from DC

See [LM386 audio amplifier](concepts.md#lm386-audio-amplifier).

### What is the period of a 10 MHz signal?
Added: 2026-12-13T18:23:49-06:00

- [ ] 10 µs
- [ ] 1 µs
- [x] 100 ns
- [ ] 10 ns

Period = 1 / frequency = 1 / 10 000 000 s. See [AC, frequency and period](concepts.md#ac-frequency-and-period).

### What does 0 dBm mean?
Added: 2026-12-13T18:23:49-06:00

- [ ] 0 volts
- [x] 1 milliwatt
- [ ] 1 watt
- [ ] No signal at all

−30 dBm = 1 µW, about the level of the HSA's comb. See [dBm](concepts.md#dbm).

### A 10 MHz square wave contains strong frequencies at…
Added: 2026-12-13T18:23:49-06:00

- [ ] 10 MHz only
- [x] 10 MHz and its odd harmonics: 30, 50, 70 MHz…
- [ ] 5 MHz and 20 MHz only
- [ ] Every frequency equally

A real oscillator's output also has weaker even harmonics, so the HSA's comb shows lines every 10 MHz. See
[Harmonics and Fourier](concepts.md#harmonics-and-fourier) and [Side quest 14](beginner_side_quest_14/README.md).

### Which filter passes one band of frequencies and blocks those above and below it?
Added: 2026-12-13T18:23:49-06:00

- [ ] Low-pass
- [ ] High-pass
- [x] Band-pass
- [ ] Band-stop

The HSA's 145 MHz filter is a double-tuned band-pass filter. See [Filters](concepts.md#filters).

## Radio and mixing

### A mixer is fed 50 MHz and 195 MHz. Which frequencies come out? (Select all.)
Added: 2026-12-13T18:23:49-06:00

- [x] 145 MHz
- [x] 245 MHz
- [ ] 97.5 MHz
- [ ] 9750 MHz

A mixer makes the sum and the difference. That's exactly how a 50 MHz signal reaches the HSA's 145 MHz IF. See
[Mixer](concepts.md#mixer) and [Side quest 15](beginner_side_quest_15/README.md).

### On an SA602, which pin is the supply (Vcc)?
Added: 2026-12-13T18:23:49-06:00

- [ ] Pin 1
- [ ] Pin 3
- [ ] Pin 6
- [x] Pin 8

Pins 1–2 RF in, 3 ground, 4–5 outputs, 6–7 oscillator, 8 supply. See [The SA602 / NE602](concepts.md#the-sa602-ne602).

### In a direct-conversion receiver, where is the LO set?
Added: 2026-12-13T18:23:49-06:00

- [ ] At twice the signal frequency
- [x] Right at (or very near) the signal frequency, so the difference is audio
- [ ] At 145 MHz always
- [ ] At 0 Hz

See [Direct-conversion receiver](concepts.md#direct-conversion-receiver) and [Side quest 16](beginner_side_quest_16/README.md).

### Which of these are WWV broadcast frequencies? (Select all.)
Added: 2026-12-13T18:23:49-06:00

- [x] 5 MHz
- [x] 10 MHz
- [x] 15 MHz
- [ ] 7.030 MHz

7.030 MHz is the 40 m QRP CW frequency of Side quest 17. See [WWV](concepts.md#wwv).

### Why did Kopski choose a first IF of 145 MHz, above the 0–100 MHz input range?
Added: 2026-12-13T18:23:49-06:00

- [ ] Because 145 MHz filters are the cheapest
- [x] So the image frequencies (290–390 MHz) are far outside the input band and easy to keep out
- [ ] Because the scope can display 145 MHz directly
- [ ] To make the comb lines line up

See [Up-conversion and images](concepts.md#up-conversion-and-images).

## The Kopski analyzer

### What does a spectrum analyzer display?
Added: 2026-12-13T18:23:49-06:00

- [ ] Voltage against time
- [x] Signal strength against frequency
- [ ] Current against voltage
- [ ] Resistance against temperature

An oscilloscope shows voltage against time. See [What a spectrum analyzer shows](concepts.md#what-a-spectrum-analyzer-shows).

### Which are the four boards of the HSA? (Select all.)
Added: 2026-12-13T18:23:49-06:00

- [x] DC/DC converter and regulators
- [x] Sweep generator
- [x] RF module
- [x] Log amplifier
- [ ] Digital display board

The HSA uses your oscilloscope as its display. See [The four boards](concepts.md#the-four-boards).

### What tunes the HSA's first local oscillator across the band?
Added: 2026-12-13T18:23:49-06:00

- [ ] A motor turning a variable capacitor
- [x] Board 2's sweep voltage (about 4–30 V) on the MV209 varactor
- [ ] The 10 MHz comb generator
- [ ] The log amplifier

See [Swept tuning](concepts.md#swept-tuning).

### Why does Board 2 bend its sweep voltage instead of making a straight ramp?
Added: 2026-12-13T18:23:49-06:00

- [ ] To save power
- [x] The varactor's frequency isn't linear with voltage, so the sweep is shaped to make each scope division the same number of MHz
- [ ] To make the trace look smoother
- [ ] Because the 33 V supply isn't regulated

See [Sweep shaping (piecewise-linear)](concepts.md#sweep-shaping-piecewise-linear).

### With the article's settings, what does 1 ms/div on the scope represent?
Added: 2026-12-13T18:23:49-06:00

- [ ] 1 MHz per division
- [x] 10 MHz per division
- [ ] 100 MHz per division
- [ ] 1 ms of signal

See [Swept tuning](concepts.md#swept-tuning).

### What is the comb generator for?
Added: 2026-12-13T18:23:49-06:00

- [ ] Powering the RF module
- [x] A built-in calibrator: lines every 10 MHz for frequency, and about −30 dBm for amplitude
- [ ] Removing noise from the display
- [ ] Triggering the scope

See [Comb generator](concepts.md#comb-generator).

### Why use a logarithmic amplifier for the display?
Added: 2026-12-13T18:23:49-06:00

- [ ] It's cheaper than a linear one
- [x] So strong and weak signals can be seen on the screen at the same time (the scale reads in dB)
- [ ] It removes all noise
- [ ] It makes the display brighter

The HSA aims for 100 mV per 10 dB. See [Logarithmic amplifier](concepts.md#logarithmic-amplifier).

### Where does the IF attenuator (S2) sit, and why?
Added: 2026-12-13T18:23:49-06:00

- [ ] At the scope input, to protect the scope
- [x] Before the second converter, because that is the first stage to overload on strong signals
- [ ] After the log amp, to set its slope
- [ ] On Board 1, to reduce battery drain

See [IF attenuator and overload](concepts.md#if-attenuator-and-overload).

### What sets the HSA's resolution (how close two signals can be and still show as two spikes)?
Added: 2026-12-13T18:23:49-06:00

- [ ] The battery voltage
- [x] The IF bandwidth (Kopski: about 100 kHz)
- [ ] The scope's vertical scale
- [ ] The length of the antenna

See [Resolution, dynamic range and noise floor](concepts.md#resolution-dynamic-range-and-noise-floor).

### Which test equipment does Kopski list for aligning the HSA? (Select all.)
Added: 2026-12-13T18:23:49-06:00

- [x] An oscilloscope
- [x] A digital voltmeter and an adjustable DC power supply
- [x] An audio or function generator (about 10 kHz)
- [x] A 145 MHz source for IF alignment
- [ ] A commercial spectrum analyzer

A 2 m handheld on low power works as the 145 MHz source. See [Alignment](concepts.md#alignment).
