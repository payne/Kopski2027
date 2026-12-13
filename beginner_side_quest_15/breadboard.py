"""Quest 15 breadboard: SA602AN mixer lab. The two signal sources are the Quest 13 and Quest 14 boards."""
from sqlib import Breadboard

bb = Breadboard("Quest 15: SA602AN mixer lab", columns=24)
bb.lead("SUP+", "T+1", "+5 V from Quest 4", "red", side="left")
bb.lead("SUP-", "B-1", "0 V", "black", side="left")
bb.wire("T-24", "B-24", "black")                     # join the two − rails
bb.ic("U1", 10, 8, "SA602AN")                        # pin 1 f10, 2 f11, 3 f12, 4 f13; 8 e10, 7 e11, 6 e12, 5 e13
bb.wire("a10", "T+10", "red")                        # pin 8 (VCC)
bb.cap("CB", "T+9", "T-9", "0.1 µF")
bb.wire("j12", "B-12", "black")                      # pin 3 (GND)
bb.cap("C2", "j11", "B-11", "0.1 µF")                # pin 2 bypass
# RF in (3.58 MHz): 4.7k / 100 ohm attenuator, 0.001 uF to pin 1
bb.lead("RF", "j2", "3.58 MHz from Quest 13 pin 4", "yellow", side="bottom")
bb.resistor("RA1", "h2", "h6", 4700)
bb.resistor("RA2", "j6", "B-6", 100)
bb.cap("CIN", "g6", "g10", "0.001 µF")
# LO in (10 MHz): 1k / 68 ohm attenuator, 0.001 uF to pin 6
bb.lead("LO", "a3", "10 MHz from Quest 14 pin 8", "orange", side="top")
bb.resistor("RL1", "b3", "b7", 1000)
bb.resistor("RL2", "a7", "T-7", 68)
bb.cap("CLO", "c7", "c12", "0.001 µF")
# output: pin 4 -> 0.001 uF -> antenna wire
bb.cap("COUT", "h13", "h17", "0.001 µF")
bb.lead("ANT", "j17", "30 cm wire to the SDR", "white", side="bottom")
bb.note("Pins 5 and 7 are left open. Connect the 0 V of the Quest 13 and Quest 14 boards to the black rail too.")

NETS = [
    ["SUP+", "U1.8", "CB.1"],
    ["SUP-", "CB.2", "U1.3", "C2.2", "RA2.2", "RL2.2"],
    ["RF", "RA1.1"],
    ["RA1.2", "RA2.1", "CIN.1"],
    ["CIN.2", "U1.1"],
    ["U1.2", "C2.1"],
    ["LO", "RL1.1"],
    ["RL1.2", "RL2.1", "CLO.1"],
    ["CLO.2", "U1.6"],
    ["U1.4", "COUT.1"],
    ["COUT.2", "ANT"],
]
