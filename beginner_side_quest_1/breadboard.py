"""Quest 1 breadboard layout. NETS is the intended circuit; the generator checks the layout against it."""
from sqlib import Breadboard

bb = Breadboard("Quest 1: battery, resistor, LED", columns=18)
bb.lead("BAT+", "T+2", "8×AA +\n(red)", "red", side="left")
bb.lead("BAT-", "T-2", "8×AA −\n(black)", "black", side="left")
bb.wire("T+6", "a6", "red")
bb.resistor("R", "b6", "b10", 1000)
bb.led("LED", anode="c10", cathode="c13")
bb.wire("a13", "T-13", "black")
bb.note("LED long lead (+, anode) goes in column 10, next to the resistor. Swap R for 680 Ω, 2.2 kΩ, 4.7 kΩ, 10 kΩ.")
bb.note("Current measurement (step 7): pull the LED's short lead out of c13 and put the meter between it and c13.")

NETS = [
    ["BAT+", "R.1"],
    ["R.2", "LED.A"],
    ["LED.K", "BAT-"],
]
