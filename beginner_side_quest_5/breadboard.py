"""Quest 5 breadboard: RC charging circuit."""
from sqlib import Breadboard

bb = Breadboard("Quest 5: RC charging (100 kΩ, 100 µF)", columns=18)
bb.lead("SUP+", "T+1", "+5 V from Quest 4", "red", side="left")
bb.lead("SUP-", "T-1", "0 V", "black", side="left")
bb.twolead("SW", "T+4", "a4", "jumper (the switch)", style="jumper")
bb.resistor("R", "b4", "b9", 100_000)
bb.cap("C", "c9", "c12", "100 µF", polar=True)       # + lead on column 9
bb.wire("a12", "T-12", "black")
bb.lead("METER+", "e9", "meter + (red probe)", "red", side="bottom")
bb.lead("METER-", "T-15", "meter − (black probe)", "black", side="top")
bb.note("Plug the orange jumper in to start charging; pull it out to stop. The electrolytic's + lead goes in column 9.")

NETS = [
    ["SUP+", "SW.1"],
    ["SW.2", "R.1"],
    ["R.2", "C.+", "METER+"],
    ["SUP-", "C.-", "METER-"],
]
