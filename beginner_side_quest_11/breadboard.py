"""Quest 11 breadboard: LM386 amplifier, breadboard trial before soldering the module."""
from sqlib import Breadboard

bb = Breadboard("Quest 11: LM386 audio amplifier", columns=26)
bb.lead("SUP+", "T+1", "+9 V (battery red)", "red", side="left")
bb.lead("SUP-", "B-1", "0 V (battery black)", "black", side="left")
bb.wire("T-26", "B-26", "black")                     # join the two − rails
bb.ic("U1", 10, 8, "LM386")                          # pin 1 f10, 2 f11, 3 f12, 4 f13; 8 e10, 7 e11, 6 e12, 5 e13
bb.wire("a12", "T+12", "red")                        # pin 6 (VS) to +9 V
bb.cap("C1", "T+7", "T-7", "100 µF", polar=True)     # supply decoupling
bb.cap("C2", "T+8", "T-8", "0.1 µF")
bb.wire("j11", "B-11", "black")                      # pin 2 (−IN) to 0 V
bb.wire("j13", "B-13", "black")                      # pin 4 (GND) to 0 V
bb.wire("g10", "g8", "blue")                         # pin 1 out to column 8 (bottom)
bb.wire("d10", "d8", "blue")                         # pin 8 out to column 8 (top)
bb.cap("C3", "h8", "c8", "10 µF (gain 200)", polar=True)     # + to pin 1, − to pin 8; leave out for gain 20
bb.trimmer("VR", "g4", "g5", "g6", "10 kΩ volume")
bb.lead("IN", "j4", "IN (signal)", "yellow", side="bottom")
bb.wire("i5", "i12", "green")                        # wiper to pin 3 (+IN)
bb.wire("j6", "B-6", "black")                        # trimmer end to 0 V
bb.cap("C4", "b13", "b17", "220 µF", polar=True)     # + on pin 5 (OUT)
bb.resistor("RZ", "c13", "c15", 10)
bb.cap("CZ", "a15", "T-15", "0.047 µF")
bb.lead("SPK+", "a17", "speaker", "orange", side="top")
bb.lead("SPK-", "T-25", "speaker (other lead)", "black", side="right")
bb.note("Start at gain 20: leave C3 out. Then add C3 for gain 200: the two blue wires bring pins 1 and 8 out to column 8, and C3 straddles the gap there (+ lead in the bottom half, on pin 1).")
bb.note("Pin 7 is not connected. Electrolytics: C1 + on the + rail, C3 + on pin 1, C4 + on pin 5.")

NETS = [
    ["SUP+", "U1.6", "C1.+", "C2.1"],
    ["SUP-", "C1.-", "C2.2", "U1.2", "U1.4", "VR.3", "CZ.2", "SPK-"],
    ["IN", "VR.1"],
    ["VR.W", "U1.3"],
    ["U1.1", "C3.+"],
    ["U1.8", "C3.-"],
    ["U1.5", "C4.+", "RZ.1"],
    ["RZ.2", "CZ.1"],
    ["C4.-", "SPK+"],
]
