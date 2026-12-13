"""Quest 6 breadboard: NPN low-side switch (top half), PNP high-side switch (bottom half)."""
from sqlib import Breadboard

bb = Breadboard("Quest 6: NPN switch (top), PNP switch (bottom)", columns=20)
bb.lead("SUP+", "T+1", "+5 V from Quest 4", "red", side="left")
bb.lead("SUP-", "T-1", "0 V", "black", side="left")
bb.wire("T+20", "B+20", "red")
bb.wire("T-19", "B-19", "black")
# NPN low-side: +5 V -> 330 -> LED -> collector; emitter -> 0 V
bb.resistor("R1", "T+2", "a2", 330)
bb.led("LED1", anode="b2", cathode="b6")
bb.transistor("Q1", e="e4", b="e5", c="e6", label="2N3904")
bb.wire("a4", "T-4", "black")
bb.resistor("R2", "d5", "d9", 10_000)
bb.lead("CTRL1", "a9", "control (yellow): move to + or − rail", "yellow", side="top")
# PNP high-side: emitter -> +5 V; collector -> 330 -> LED -> 0 V
bb.transistor("Q2", e="f4", b="f5", c="f6", label="2N3906")
bb.wire("j4", "B+4", "red")
bb.resistor("R3", "g5", "g9", 10_000)
bb.lead("CTRL2", "j9", "control (yellow): move to + or − rail", "yellow", side="bottom")
bb.resistor("R4", "h6", "h10", 330)
bb.led("LED2", anode="i10", cathode="i13")
bb.wire("j13", "B-13", "black")
bb.note("Transistor legs with the flat face toward you: E, B, C (left to right), for both the 2N3904 and the 2N3906.")
bb.note("The yellow 'control' wires are loose ends: plug each one into a + rail or a − rail hole and watch its LED.")

NETS = [
    ["SUP+", "R1.1", "Q2.E"],
    ["R1.2", "LED1.A"],
    ["LED1.K", "Q1.C"],
    ["Q1.B", "R2.1"],
    ["R2.2", "CTRL1"],
    ["SUP-", "Q1.E", "LED2.K"],
    ["Q2.B", "R3.1"],
    ["R3.2", "CTRL2"],
    ["Q2.C", "R4.1"],
    ["R4.2", "LED2.A"],
]
