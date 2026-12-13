"""Quest 2 breadboard: fixed divider with load (top half) and trimmer divider (bottom half)."""
from sqlib import Breadboard

bb = Breadboard("Quest 2: divider with load (top), trimmer divider (bottom)", columns=24)
bb.lead("BAT+", "T+1", "8×AA + (red)", "red", side="left")
bb.lead("BAT-", "T-1", "8×AA − (black)", "black", side="left")
# rails: join the top and bottom rails at the right-hand end
bb.wire("T+24", "B+24", "red")
bb.wire("T-23", "B-23", "black")
# Parts A/B: divider. Column 8 (top) is V_out.
bb.wire("T+4", "a4", "red")
bb.resistor("R1", "b4", "b8", 10_000)
bb.resistor("R2", "c8", "c12", 10_000)
bb.wire("a12", "T-12", "black")
bb.resistor("RL", "e8", "e12", 10_000)
# Part C: trimmer divider. Column 17 (bottom) is the wiper.
bb.trimmer("VR", "h16", "h17", "h18", "10 kΩ")
bb.wire("j16", "B+16", "red")
bb.wire("j18", "B-18", "black")
bb.lead("METER+", "i17", "meter + (wiper)", "red", side="bottom")
bb.note("Part A/B: measure V_out at column 8 (top half). R_L (the load) is added in Part B: leave it out for Part A.")
bb.note("Part C: meter + on the wiper (column 17), meter − on the black rail. Turn the screw and watch V_out change.")

NETS = [
    ["BAT+", "R1.1", "VR.1"],
    ["R1.2", "R2.1", "RL.1"],
    ["BAT-", "R2.2", "RL.2", "VR.3"],
    ["VR.W", "METER+"],
]
