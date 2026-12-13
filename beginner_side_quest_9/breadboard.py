"""Quest 9 breadboard: common-emitter amplifier (Part C bypass capacitor shown)."""
from sqlib import Breadboard

bb = Breadboard("Quest 9: common-emitter amplifier", columns=20)
bb.lead("SUP+", "T+1", "+12 V", "red", side="left")
bb.lead("SUP-", "B-1", "0 V", "black", side="left")
bb.transistor("Q1", e="c10", b="c11", c="c12", label="2N3904")
bb.resistor("R1", "T+8", "a11", 100_000)      # +12 V to the base (diagonal)
bb.resistor("RC", "T+15", "a12", 5600)        # +12 V to the collector (diagonal)
bb.resistor("R2", "e11", "g11", 15_000)       # base to 0 V, straddles the centre gap
bb.wire("j11", "B-11", "black")
bb.resistor("RE", "e10", "g10", 1000)         # emitter to 0 V, straddles the gap
bb.wire("j10", "B-10", "black")
bb.cap("CE", "d10", "h8", "100 µF (Part C)", polar=True)   # + on the emitter
bb.wire("j8", "B-8", "black")
bb.cap("CIN", "b6", "b11", "0.1 µF")
bb.lead("IN", "a6", "IN (from Quest 8 tone)", "yellow", side="top")
bb.cap("COUT", "b12", "b17", "0.1 µF")
bb.lead("OUT", "a17", "OUT (meter / scope / piezo)", "white", side="top")
bb.note("R2, RE and CE (the 100 µF) straddle the centre gap: their lower ends are in bottom-half columns 8, 10 and "
        "11, which the black wires tie to 0 V.")
bb.note("Leave the 100 µF out for Parts A and B; add it (+ lead up, on the emitter) for Part C.")

NETS = [
    ["SUP+", "R1.1", "RC.1"],
    ["R1.2", "R2.1", "Q1.B", "CIN.2"],
    ["CIN.1", "IN"],
    ["RC.2", "Q1.C", "COUT.1"],
    ["COUT.2", "OUT"],
    ["Q1.E", "RE.1", "CE.+"],
    ["SUP-", "R2.2", "RE.2", "CE.-"],
]
