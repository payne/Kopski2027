"""Quest 10 in Falstad: Part A, the constant-current ramp, with a reset switch."""
from sqlib import Falstad

f = Falstad(timestep=0.002, voltage_range=12)
f.rail(6, 2, 12)
f.diode(6, 2, 6, 5)
f.diode(6, 5, 6, 8)
f.resistor(6, 8, 6, 14, 10_000)
f.ground(6, 14)
f.rail(10, 2, 12)
f.resistor(10, 2, 10, 7, 6800)    # R_E
f.pnp(6, 8, 10, 8)                # base (6, 8), emitter (10, 7), collector (10, 9)
f.cap(10, 9, 10, 14, 100e-6)
f.ground(10, 14)
# reset: 100 ohm across the capacitor through a switch
f.wire(10, 9, 14, 9)
f.switch(14, 9, 14, 11)
f.resistor(14, 11, 14, 14, 100)
f.ground(14, 14)

NOTE = ("Hover over the capacitor: its voltage climbs in a straight line, about 1 V per second, then stops near 11 V. "
        "Close the switch to reset it, open it to start again. Compare with Quest 5's curved RC charge.")
