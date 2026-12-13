"""Quest 8 breadboard: CD40106 flasher + tone, with the Part C beeper diode in place."""
from sqlib import Breadboard

bb = Breadboard("Quest 8: CD40106 flasher, tone and beeper", columns=26)
bb.lead("SUP+", "T+1", "+12 V", "red", side="left")
bb.lead("SUP-", "B-1", "0 V", "black", side="left")
bb.wire("T-25", "B-25", "black")                          # join the two − rails
bb.ic("U1", 10, 14, "CD40106")                            # pin 1 at f10 ... pin 7 at f16; pin 14 at e10
bb.wire("a10", "T+10", "red")                             # pin 14 to +12 V
bb.wire("j16", "B-16", "black")                           # pin 7 to 0 V
bb.cap("CB", "T+8", "T-8", "0.1 µF")                      # supply bypass, close to the chip
# unused inputs to 0 V
bb.wire("a11", "T-11", "black")                           # pin 13
bb.wire("a13", "T-13", "black")                           # pin 11
bb.wire("a15", "T-15", "black")                           # pin 9
bb.wire("j14", "B-14", "black")                           # pin 5
# flasher: pins 1-2
bb.resistor("R1", "g10", "i11", 100_000)                  # pin 1 <-> pin 2
bb.cap("C1", "j10", "B-10", "4.7 µF", polar=True)         # + on pin 1
bb.wire("h11", "h5", "green")                             # pin 2 out to the LED area
bb.resistor("R2", "i5", "i2", 2200)
bb.led("LED", anode="j2", cathode="B-2")
# tone: pins 3-4
bb.resistor("R3", "g12", "i13", 47_000)                   # pin 3 <-> pin 4
bb.cap("C2", "j12", "B-12", "0.022 µF")
bb.twolead("PZ", "j13", "B-13", "piezo", style="piezo")
# Part C beeper diode: anode on pin 2, band on pin 3
bb.diode("D1", anode="g11", cathode="h12")
bb.note("Part A: build the flasher with pin 3 tied to 0 V. Part B: remove that tie and add R3, C2 and the piezo. "
        "Part C: add D1 (band toward pin 3), as drawn here.")
bb.note("The +12 V supply is on the top + rail only; the bottom + rail is not used.")

NETS = [
    ["SUP+", "U1.14", "CB.1"],
    ["SUP-", "U1.7", "CB.2", "U1.13", "U1.11", "U1.9", "U1.5", "C1.-", "LED.K", "C2.2", "PZ.2"],
    ["U1.1", "R1.1", "C1.+"],
    ["U1.2", "R1.2", "R2.1", "D1.A"],
    ["R2.2", "LED.A"],
    ["U1.3", "R3.1", "C2.1", "D1.K"],
    ["U1.4", "R3.2", "PZ.1"],
]
