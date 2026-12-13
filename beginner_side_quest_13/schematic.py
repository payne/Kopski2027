"""Quest 13 schematic: CD4069UB Pierce crystal oscillator at 3.579545 MHz, with a buffer."""
import schemdraw
import schemdraw.elements as elm
import schemdraw.logic as logic

schemdraw.use('svg')
schemdraw.config(bgcolor='white')  # readable in GitHub dark mode too
with schemdraw.Drawing(file='schematic.svg', show=False) as d:
    d.config(fontsize=12)
    g1 = d.add(logic.Not().right().at((3, 4)).anchor('in1').label('pin 1 → 2', loc='bottom', fontsize=10))
    # 1 M feedback resistor across the inverter
    d.add(elm.Line().left(1).at(g1.in1))
    a = d.add(elm.Dot())
    d.add(elm.Line().up(1.5))
    d.add(elm.Resistor().right().tox(g1.out[0] + 1).label('1 MΩ'))
    d.add(elm.Line().down().toy(g1.out))
    out2 = d.add(elm.Dot())
    d.add(elm.Line().left().tox(g1.out))
    # 2.2 k to node B
    d.add(elm.Resistor().right().at(out2.center).label('2.2 kΩ'))
    b = d.add(elm.Dot())
    # crystal between A and B, below
    d.add(elm.Line().down(2).at(a.center))
    xa = d.add(elm.Dot())
    d.add(elm.Crystal().right().tox(b.center).label('3.579545 MHz crystal'))
    xb = d.add(elm.Dot())
    d.add(elm.Line().up().toy(b.center))
    d.add(elm.Capacitor().down().at(xa.center).label('22 pF', loc='bottom'))
    d.add(elm.Ground())
    d.add(elm.Capacitor().down().at(xb.center).label('22 pF', loc='bottom'))
    d.add(elm.Ground())
    d.add(elm.Label().at((a.center[0] - 0.4, a.center[1] + 0.3)).label('A', fontsize=12))
    d.add(elm.Label().at((b.center[0] + 0.3, b.center[1] + 0.3)).label('B', fontsize=12))
    # buffer: pin 2 -> pin 3, output pin 4
    d.add(elm.Line().up(2.5).at(out2.center))
    d.add(elm.Line().right(3.5))
    g2 = d.add(logic.Not().right().anchor('in1').label('pin 3 → 4\n(buffer)', loc='bottom', fontsize=10))
    d.add(elm.Line().right(1).at(g2.out))
    d.add(elm.Antenna().label('10 cm wire\n"antenna"', loc='right'))
    d.add(elm.Label().at((6.5, -3.2)).label(
        'CD4069UB: pin 14 → +5 V (or +12 V), pin 7 → 0 V, 0.1 µF bypass,\nunused inputs 5, 9, 11, 13 → 0 V', fontsize=10))
