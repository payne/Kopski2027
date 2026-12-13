"""Quest 13 breadboard: CD4069UB crystal oscillator."""
from sqlib import Breadboard

bb = Breadboard("Quest 13: CD4069UB 3.58 MHz crystal oscillator", columns=24)
bb.lead("SUP+", "T+1", "+5 V (or +12 V)", "red", side="left")
bb.lead("SUP-", "B-1", "0 V", "black", side="left")
bb.wire("T-24", "B-24", "black")                     # join the two − rails
bb.ic("U1", 10, 14, "CD4069UB")                      # pin 1 f10 ... pin 7 f16; pin 14 e10 ... pin 8 e16
bb.wire("a10", "T+10", "red")                        # pin 14
bb.wire("j16", "B-16", "black")                      # pin 7
bb.cap("CB", "T+9", "T-9", "0.1 µF")
bb.wire("a11", "T-11", "black")                      # pin 13 (unused input)
bb.wire("a13", "T-13", "black")                      # pin 11 (unused input)
bb.wire("a15", "T-15", "black")                      # pin 9 (unused input)
bb.wire("j14", "B-14", "black")                      # pin 5 (unused input)
bb.resistor("R1", "i10", "g11", 1_000_000)           # 1 MΩ, pin 1 <-> pin 2
bb.twolead("XTAL", "g10", "g6", "3.579545 MHz crystal", style="crystal")
bb.resistor("R2", "h11", "h6", 2200)                 # pin 2 -> node B (column 6)
bb.cap("CA", "j10", "B-10", "22 pF")
bb.cap("CC", "j6", "B-6", "22 pF")
bb.wire("j11", "j12", "green")                       # pin 2 -> pin 3 (buffer input)
bb.lead("ANT", "g13", "pin 4: 10 cm wire antenna", "white", side="bottom")
bb.note("Column 10 (bottom) is node A (pin 1); column 6 (bottom) is node B. Keep the crystal and 22 pF leads short.")

NETS = [
    ["SUP+", "U1.14", "CB.1"],
    ["SUP-", "U1.7", "CB.2", "U1.13", "U1.11", "U1.9", "U1.5", "CA.2", "CC.2"],
    ["U1.1", "R1.1", "XTAL.1", "CA.1"],
    ["U1.2", "R1.2", "R2.1", "U1.3"],
    ["R2.2", "XTAL.2", "CC.1"],
    ["U1.4", "ANT"],
]
