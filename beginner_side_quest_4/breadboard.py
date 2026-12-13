"""Quest 4 breadboard trial (step 2: 'try it on the breadboard first'). Top rails become the +5 V output."""
from sqlib import Breadboard

bb = Breadboard("Quest 4: 78L05 5 V supply (breadboard trial)", columns=28)
bb.lead("BATSW", "a2", "battery + (through the switch)", "red", side="top")
bb.lead("BAT-", "T-1", "battery − (black)", "black", side="left")
bb.diode("D1", anode="b2", cathode="b6")                 # band toward column 6
bb.cap("C1", "a6", "T-6", "1 µF tant.", polar=True)      # + lead on the raw (column 6) side
bb.regulator("U1", out="e10", gnd="e11", inp="e12")      # flat face toward you
bb.wire("d6", "d12", "orange")                           # raw +12 V to the regulator input
bb.wire("a11", "T-11", "black")                          # regulator ground
bb.wire("a10", "T+10", "red")                            # +5 V out onto the top + rail
bb.cap("C2", "T+13", "T-13", "0.1 µF")
bb.cap("C3", "T+17", "T-17", "4.7 µF", polar=True)
bb.resistor("R1", "T+22", "a22", 1000)
bb.led("LED", anode="b22", cathode="b25")
bb.wire("a25", "T-25", "black")
bb.note("The top + rail is now +5 V and the top − rail is 0 V. Measure 5 V between them before soldering.")
bb.note("78L05 legs with the flat face toward you: OUT, GND, IN (left to right). The 1N4148's band goes toward column 6.")

NETS = [
    ["BATSW", "D1.A"],
    ["D1.K", "C1.+", "U1.IN"],
    ["BAT-", "C1.-", "U1.GND", "C2.2", "C3.-", "LED.K"],
    ["U1.OUT", "C2.1", "C3.+", "R1.1"],
    ["R1.2", "LED.A"],
]
