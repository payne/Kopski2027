"""Quest 7 in Falstad: astable multivibrator."""
from sqlib import Falstad

f = Falstad(timestep=1e-4)
f.npn(6, 12, 9, 12)           # Q1: base (6,12), collector (9,11), emitter (9,13)
f.npn(24, 12, 21, 12)         # Q2 (mirrored): base (24,12), collector (21,11), emitter (21,13)
f.ground(9, 13)
f.ground(21, 13)
f.rail(9, 2, 5)
f.resistor(9, 2, 9, 7, 330)   # R1
f.led(9, 7, 9, 11)            # LED1
f.rail(21, 2, 5)
f.resistor(21, 2, 21, 7, 330) # R4
f.led(21, 7, 21, 11)          # LED2
f.rail(4, 2, 5)
f.resistor(4, 2, 4, 12, 47_000)   # R3 to Q1 base
f.wire(4, 12, 6, 12)
f.rail(26, 2, 5)
f.resistor(26, 2, 26, 12, 47_000) # R2 to Q2 base
f.wire(26, 12, 24, 12)
# C1: Q1 collector -> Q2 base (starts with 1 V on it so the circuit doesn't sit balanced)
f.wire(9, 11, 12, 11)
f.wire(12, 11, 12, 16)
f.cap(12, 16, 18, 16, 10e-6, v0=1)
f.wire(18, 16, 24, 16)
f.wire(24, 16, 24, 12)
# C2: Q2 collector -> Q1 base
f.wire(21, 11, 16, 11)
f.wire(16, 11, 16, 20)
f.cap(16, 20, 10, 20, 10e-6)
f.wire(10, 20, 4, 20)
f.wire(4, 20, 4, 12)

NOTE = ("The LEDs take turns, about 0.3 s each. Hover over a transistor's base during the 'off' half: it goes "
        "several volts **below** 0 V. That's why the quest runs at 5 V, not 12 V.")
