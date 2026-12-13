"""Quest 2 in Falstad: a divider with a switchable load (left) and the LED dimmer (right)."""
from sqlib import Falstad

f = Falstad()
# left: divider R1/R2 with a load switched in by S1
f.source(2, 14, 2, 4, 12)
f.wire(2, 4, 8, 4)
f.resistor(8, 4, 8, 9, 10_000)      # R1
f.resistor(8, 9, 8, 14, 10_000)     # R2
f.wire(8, 14, 2, 14)
f.wire(8, 9, 12, 9)
f.switch(12, 9, 16, 9)              # click to add the load
f.resistor(16, 9, 16, 14, 10_000)   # R_L
f.wire(16, 14, 8, 14)
# right: LED dimmer, 680 ohm safety resistor + trimmer used as a variable resistor
f.source(22, 14, 22, 4, 12)
f.wire(22, 4, 26, 4)
f.resistor(26, 4, 30, 4, 680)
f.pot(30, 4, 34, 3, 10_000)         # wiper at (32, 7)
f.led(32, 7, 32, 14)
f.wire(32, 14, 22, 14)

NOTE = ("Left: hover over the junction of R1 and R2 to read V_out, then click the switch to connect the 10 kΩ load "
        "and watch V_out sag from 6 V to 4 V. Right: drag the trimmer's slider (on the right-hand side of the "
        "simulator) to dim the LED.")
