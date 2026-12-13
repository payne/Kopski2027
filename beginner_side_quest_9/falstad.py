"""Quest 9 in Falstad: common-emitter amplifier driven by a 20 mV, 1 kHz sine wave."""
from sqlib import Falstad

f = Falstad(timestep=5e-6, voltage_range=12)
f.rail(8, 2, 12)
f.resistor(8, 2, 8, 9, 100_000)     # R1
f.resistor(8, 9, 8, 16, 15_000)     # R2
f.ground(8, 16)
f.rail(14, 2, 12)
f.resistor(14, 2, 14, 8, 5600)      # R_C
f.npn(11, 9, 14, 9)                 # collector (14, 8), emitter (14, 10)
f.wire(8, 9, 11, 9)
f.resistor(14, 10, 14, 16, 1000)    # R_E
f.ground(14, 16)
# Part C: emitter bypass capacitor, switched in
f.wire(14, 10, 18, 10)
f.switch(18, 10, 18, 13)
f.cap(18, 13, 18, 16, 100e-6)
f.ground(18, 16)
# input
f.ac_source(2, 16, 2, 9, 0.02, 1000)
f.ground(2, 16)
f.cap(2, 9, 6, 9, 0.1e-6)
f.wire(6, 9, 8, 9)
# output into a 100 k load
f.wire(14, 8, 22, 8)
f.cap(22, 8, 26, 8, 0.1e-6)
f.resistor(26, 8, 26, 16, 100_000)
f.ground(26, 16)

NOTE = ("The input is a 20 mV, 1 kHz sine wave standing in for Quest 8's tone. Right-click the input source and the "
        "100 kΩ load and choose **View in New Scope** to compare them. The gain is about R_C / R_E ≈ 5.6. "
        "Close the switch (Part C) and the gain jumps, to well over 100.")
