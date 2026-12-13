"""Quest 1 in the Falstad simulator: 12 V, 1 kΩ, red LED."""
from sqlib import Falstad

f = Falstad()
f.source(4, 14, 4, 6, 12)          # battery: − at bottom, + at top
f.wire(4, 6, 10, 6)
f.resistor(10, 6, 16, 6, 1000)
f.led(16, 6, 16, 14)               # anode at top
f.wire(16, 14, 4, 14)

NOTE = ("Hover over a part to see its voltage and current. Double-click the resistor to change its value "
        "(try 680 Ω and 10 kΩ) and watch the LED's current change.")
