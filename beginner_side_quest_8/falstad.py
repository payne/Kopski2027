"""Quest 8 in Falstad: Schmitt-trigger flasher and tone, with a switch to add the beeper diode."""
from sqlib import Falstad

VDD, LOW, HIGH = 12, 4.7, 7.1      # rough CD40106 thresholds at 12 V
f = Falstad(timestep=5e-6, voltage_range=12)
# flasher
f.schmitt_inverter(6, 6, 10, 6, VDD, LOW, HIGH)
f.wire(10, 6, 10, 3)
f.resistor(10, 3, 6, 3, 100_000)
f.wire(6, 3, 6, 6)
f.cap(6, 6, 6, 10, 4.7e-6)
f.ground(6, 10)
f.resistor(10, 6, 14, 6, 2200)
f.led(14, 6, 14, 10)
f.ground(14, 10)
# tone
f.schmitt_inverter(6, 20, 10, 20, VDD, LOW, HIGH)
f.wire(10, 20, 10, 17)
f.resistor(10, 17, 6, 17, 47_000)
f.wire(6, 17, 6, 20)
f.cap(6, 20, 6, 24, 0.022e-6)
f.ground(6, 24)
# beeper diode (Part C), switched in by clicking the switch
f.wire(10, 6, 10, 9)
f.diode(10, 9, 10, 13)
f.switch(10, 13, 5, 13)
f.wire(5, 13, 3, 13)
f.wire(3, 13, 3, 20)
f.wire(3, 20, 6, 20)

NOTE = ("The simulator's Schmitt inverter is ideal, with thresholds set to roughly a CD40106's at 12 V (4.7 V and "
        "7.1 V). It has no piezo, so right-click the lower inverter and choose **View in New Scope** to see the "
        "tone. Click the switch to add the beeper diode (Part C). Slide **Simulation Speed** to the right if the "
        "flasher is slow.")
