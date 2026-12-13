"""Quest 16 breadboard trial: WWV receiver. Top rails = +5 V, bottom rails = +9 V and 0 V."""
from sqlib import Breadboard

bb = Breadboard("Quest 16: WWV receiver (breadboard trial)", columns=36)
bb.lead("BAT+", "B+1", "9 V battery + (red)", "red", side="left")
bb.lead("BAT-", "B-1", "9 V battery − (black)", "black", side="left")
bb.wire("T-36", "B-36", "black")                     # join the two − rails
# 78L05: flat face toward you, OUT GND IN. Its output feeds the top + rail (+5 V).
bb.regulator("U2", out="h3", gnd="h4", inp="h5")
bb.wire("j5", "B+5", "red")                          # IN from +9 V
bb.wire("j4", "B-4", "black")                        # GND
bb.wire("f3", "T+3", "red")                          # OUT to the top + rail = +5 V
bb.cap("C5", "T+6", "T-6", "1 µF", polar=True)
# 10 MHz can (DIP-14 footprint): pin 14 VCC, pin 7 GND, pin 8 OUT, pin 1 not connected
bb.ic("U3", 8, 14, "10 MHz")
bb.wire("a8", "T+8", "red")                          # pin 14 to +5 V
bb.wire("j14", "B-14", "black")                      # pin 7 to 0 V
bb.resistor("RL1", "b14", "b19", 1000)               # pin 8 (OUT) -> LO attenuator
bb.resistor("RL2", "a19", "T-19", 68)
bb.cap("CLO", "c19", "c26", "0.001 µF")              # -> SA602 pin 6
# SA602
bb.ic("U1", 24, 8, "SA602AN")                        # pin 1 f24, 2 f25, 3 f26, 4 f27; 8 e24, 7 e25, 6 e26, 5 e27
bb.wire("a24", "T+24", "red")                        # pin 8 to +5 V
bb.cap("CB", "T+23", "T-23", "0.1 µF")
bb.wire("j26", "B-26", "black")                      # pin 3
bb.cap("C2", "j25", "B-25", "0.1 µF")                # pin 2 bypass
# antenna and RF gain trimmer -> pin 1
bb.trimmer("VR", "h18", "h19", "h20", "1 kΩ RF gain")
bb.lead("ANT", "j18", "antenna wire", "white", side="bottom")
bb.wire("j20", "B-20", "black")
bb.cap("CIN", "g19", "g24", "0.001 µF")
# audio out
bb.cap("CLP", "h27", "d27", "0.022 µF")              # across pins 4 and 5
bb.cap("CO", "i27", "i31", "10 µF", polar=True)      # + on pin 4
bb.lead("MODIN", "j31", "LM386 module IN", "yellow", side="bottom")
bb.lead("MOD+", "B+35", "LM386 module +9 V", "red", side="right")
bb.lead("MOD-", "B-35", "LM386 module 0 V", "black", side="right")
bb.note("The top + rail is +5 V (from the 78L05); the bottom + rail is +9 V. Don't mix them up: the SA602 and the "
        "can must only see +5 V.")
bb.note("Keep leads short around SA602 pins 6 and 7 and the can. Pins 5 (via the 0.022 µF only) and 7 have nothing else on them.")

NETS = [
    ["BAT+", "U2.IN", "MOD+"],
    ["BAT-", "U2.GND", "C5.-", "CB.2", "U3.7", "RL2.2", "U1.3", "C2.2", "VR.3", "MOD-"],
    ["U2.OUT", "C5.+", "U3.14", "U1.8", "CB.1"],
    ["U3.8", "RL1.1"],
    ["RL1.2", "RL2.1", "CLO.1"],
    ["CLO.2", "U1.6"],
    ["ANT", "VR.1"],
    ["VR.W", "CIN.1"],
    ["CIN.2", "U1.1"],
    ["U1.2", "C2.1"],
    ["U1.4", "CLP.1", "CO.+"],
    ["U1.5", "CLP.2"],
    ["CO.-", "MODIN"],
]
