"""Quest 6 in Falstad: NPN low-side (left) and PNP high-side (right) LED switches."""
from sqlib import Falstad

f = Falstad()
# NPN low-side
f.rail(14, 2, 5)
f.resistor(14, 2, 14, 6, 330)
f.led(14, 6, 14, 10)
f.npn(11, 11, 14, 11)             # collector (14, 10), emitter (14, 12)
f.ground(14, 12)
f.resistor(6, 11, 11, 11, 10_000)
f.rail(2, 7, 5)
f.switch(2, 7, 6, 7)              # control: closed = +5 V
f.wire(6, 7, 6, 11)
f.resistor(6, 11, 6, 15, 100_000) # pull-down: switch open = 0 V
f.ground(6, 15)
# PNP high-side
f.rail(34, 2, 5)
f.wire(34, 2, 34, 4)
f.pnp(31, 5, 34, 5)               # emitter (34, 4), collector (34, 6)
f.resistor(34, 6, 34, 10, 330)
f.led(34, 10, 34, 14)
f.ground(34, 14)
f.resistor(26, 5, 31, 5, 10_000)
f.rail(22, 5, 5)
f.switch(22, 5, 26, 5)            # control: closed = +5 V
f.resistor(26, 5, 26, 9, 100_000) # pull-down
f.ground(26, 9)

NOTE = ("Click a switch to set its control to +5 V (closed) or 0 V (open). The 100 kΩ resistors only stand in "
        "for you moving the control wire between the rails. Hover over each transistor to see its base current.")
