"""Quest 7 breadboard: astable multivibrator, built in the bottom half."""
from sqlib import Breadboard

bb = Breadboard("Quest 7: two-transistor blinker", columns=21)
bb.lead("SUP+", "B+1", "+5 V from Quest 4", "red", side="left")
bb.lead("SUP-", "B-1", "0 V", "black", side="left")
bb.transistor("Q1", e="f5", b="f6", c="f7", label="2N3904")
bb.transistor("Q2", e="f14", b="f15", c="f16", label="2N3904")
bb.wire("j5", "B-5", "black")
bb.wire("j14", "B-14", "black")
bb.cap("C1", "g7", "g15", "10 µF", polar=True)      # + on Q1 collector, − on Q2 base
bb.cap("C2", "h16", "h6", "10 µF", polar=True)      # + on Q2 collector, − on Q1 base
bb.resistor("R3", "i6", "i3", 47_000)
bb.wire("j3", "B+3", "red")
bb.resistor("R2", "i15", "i12", 47_000)
bb.wire("j12", "B+12", "red")
bb.led("LED1", anode="i9", cathode="i7")
bb.resistor("R1", "B+9", "j9", 330)
bb.led("LED2", anode="i18", cathode="i16")
bb.resistor("R4", "B+18", "j18", 330)
bb.note("Both electrolytics have their + lead on a collector (columns 7 and 16) and their − lead on the other transistor's base.")
bb.note("The two capacitors cross over each other in the air: that's the cross-coupling. Keep their leads from touching.")

NETS = [
    ["SUP+", "R1.1", "R4.1", "R3.2", "R2.2"],
    ["R1.2", "LED1.A"],
    ["LED1.K", "Q1.C", "C1.+"],
    ["Q1.B", "R3.1", "C2.-"],
    ["Q2.B", "R2.1", "C1.-"],
    ["Q2.C", "C2.+", "LED2.K"],
    ["LED2.A", "R4.2"],
    ["Q1.E", "Q2.E", "SUP-"],
]
