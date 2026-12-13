"""Quest 5 in Falstad: RC charging, tau = 10 s."""
from sqlib import Falstad

f = Falstad(timestep=0.005)
f.source(2, 12, 2, 4, 5)
f.wire(2, 4, 6, 4)
f.switch(6, 4, 10, 4)                 # click to close: charging starts
f.resistor(10, 4, 16, 4, 100_000)
f.cap(16, 4, 16, 12, 100e-6)
f.wire(16, 12, 2, 12)

NOTE = ("Click the switch to start charging, and hover over the capacitor to watch its voltage climb: 63% of 5 V "
        "(3.2 V) after one time constant, 10 seconds. To graph it, right-click the capacitor and choose "
        "**View in New Scope**.")
