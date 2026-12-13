"""Quest 2 schematics: (A/B) fixed divider with optional load, (C) trimmer as a divider, (D) LED dimmer."""
import schemdraw
import schemdraw.elements as elm

schemdraw.use('svg')
schemdraw.config(bgcolor='white')  # readable in GitHub dark mode too
with schemdraw.Drawing(file='schematic.svg', show=False) as d:
    d.config(fontsize=12)
    # Part A/B: fixed divider and load
    d.add(elm.Label().at((1.5, 9.2)).label('Parts A and B: divider and load', fontsize=13))
    d.add(elm.Vdd().at((0, 7.5)).label('+12 V'))
    d.add(elm.Resistor().down().label('R1\n10 kΩ', loc='bottom'))
    vo = d.add(elm.Dot())
    d.add(elm.Resistor().down().label('R2\n10 kΩ', loc='bottom'))
    d.add(elm.Ground().label('0 V', loc='right'))
    d.add(elm.Line().right(2).at(vo.center))
    ld = d.add(elm.Dot())
    d.add(elm.Line().right(1).label('V_out', loc='right'))
    d.add(elm.Resistor().down().at(ld.center).label('R_L load\n(Part B)', loc='bottom').linestyle('--'))
    d.add(elm.Ground())
    # Part C: trimmer as a divider
    d.add(elm.Label().at((7.8, 9.2)).label('Part C: trimmer divider', fontsize=13))
    d.add(elm.Vdd().at((7, 7.5)).label('+12 V'))
    d.add(elm.Line().down(1))
    pot = d.add(elm.Potentiometer().down().label('10 kΩ\ntrimmer', loc='bottom'))
    d.add(elm.Line().down(1))
    d.add(elm.Ground())
    d.add(elm.Line().right(1.5).at(pot.tap).label('wiper → V_out', loc='right'))
    # Part D: LED dimmer
    d.add(elm.Label().at((14.3, 9.2)).label('Part D: LED dimmer', fontsize=13))
    d.add(elm.Vdd().at((14, 7.5)).label('+12 V'))
    d.add(elm.Resistor().down().label('680 Ω\n(safety)', loc='bottom'))
    pot2 = d.add(elm.Potentiometer().down().label('10 kΩ\ntrimmer', loc='bottom'))
    d.add(elm.Line().right(1).at(pot2.tap))
    d.add(elm.Line().down().toy(pot2.end))
    d.add(elm.Dot())
    d.add(elm.LED().down().label('red LED', loc='bottom'))
    d.add(elm.Ground())
    d.add(elm.Label().at((pot2.end[0] - 0.2, pot2.end[1] - 0.2)).label('this end: leave open,\nor tie it to the wiper', fontsize=10, halign='right'))
