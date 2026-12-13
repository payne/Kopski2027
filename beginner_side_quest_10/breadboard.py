"""Quest 10 breadboard: Part A, the PNP current source and capacitor."""
from sqlib import Breadboard

bb = Breadboard("Quest 10: constant-current ramp (Part A)", columns=18)
bb.lead("SUP+", "T+1", "+12 V", "red", side="left")
bb.lead("SUP-", "B-1", "0 V", "black", side="left")
bb.transistor("Q1", e="c10", b="c11", c="c12", label="2N3906")
bb.resistor("RE", "T+10", "a10", 6800)
bb.diode("D1", anode="T+5", cathode="a7")
bb.diode("D2", anode="b7", cathode="b11")
bb.resistor("R", "e11", "g11", 10_000)        # straddles the gap: base to 0 V
bb.wire("j11", "B-11", "black")
bb.cap("C", "e12", "h14", "100 µF", polar=True)   # + on the collector
bb.wire("j14", "B-14", "black")
bb.lead("RAMP", "d12", "RAMP: meter +", "red", side="right")
bb.note("Both diode bands point down the chain toward the transistor's base (column 11). Meter − goes on the black rail.")
bb.note("To reset the ramp to 0 V, briefly connect a 100 Ω resistor from column 12 (top half) to the black rail.")

NETS = [
    ["SUP+", "RE.1", "D1.A"],
    ["RE.2", "Q1.E"],
    ["D1.K", "D2.A"],
    ["D2.K", "Q1.B", "R.1"],
    ["Q1.C", "C.+", "RAMP"],
    ["SUP-", "R.2", "C.-"],
]
