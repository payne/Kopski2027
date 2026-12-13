"""Quest 10 schematic: PNP current source charging a capacitor (Part A) plus the automatic reset (Part B)."""
import schemdraw
import schemdraw.elements as elm
import schemdraw.logic as logic

schemdraw.use('svg')
schemdraw.config(bgcolor='white')  # readable in GitHub dark mode too
with schemdraw.Drawing(file='schematic.svg', show=False) as d:
    d.config(fontsize=12)
    top = 10
    d.add(elm.Label().at((2, 11.8)).label('Part A: constant-current ramp', fontsize=13))
    d.add(elm.Line().at((0, top)).right(4))
    d.add(elm.Vdd().at((2, top)).label('+12 V'))
    d.add(elm.Diode().down().at((0, top)).length(1.6).label('1N4148', loc='bottom'))
    d.add(elm.Diode().down().length(1.6).label('1N4148', loc='bottom'))
    bnode = d.add(elm.Dot())
    d.add(elm.Resistor().down().toy(3.2).label('10 kΩ', loc='bottom'))
    d.add(elm.Ground())
    d.add(elm.Resistor().down().at((4, top)).length(2.5).label('R_E\n6.8 kΩ', loc='bottom'))
    q = d.add(elm.BjtPnp(circle=True).right().anchor('emitter').label('2N3906', loc='right', ofst=(0.2, 0)))
    d.add(elm.Line().left().at(q.base).tox(bnode.center))
    d.add(elm.Line().down(0.8).at(q.collector))
    ramp = d.add(elm.Dot())
    d.add(elm.Capacitor(polar=True).down().toy(3.2).label('100 µF', loc='bottom'))
    d.add(elm.Ground())
    d.add(elm.Line().right(3).at(ramp.center))
    rr = d.add(elm.Dot(open=True).label('RAMP\n(meter +)', loc='top'))
    # Part B: added to Part A
    y = ramp.center[1]
    d.add(elm.Label().at((12.5, 11.8)).label('Part B: automatic reset (add to Part A)', fontsize=13))
    d.add(elm.Line().right(2).at(rr.center))
    g1 = d.add(logic.SchmittNot().right().anchor('in1').label('pin 1→2', loc='bottom', fontsize=10))
    d.add(elm.Line().right(0.6).at(g1.out))
    g2 = d.add(logic.SchmittNot().right().anchor('in1').label('pin 3→4', loc='bottom', fontsize=10))
    d.add(elm.Line().right(0.8).at(g2.out))
    p4 = d.add(elm.Dot())
    d.add(elm.Resistor().right().label('4.7 kΩ'))
    q2 = d.add(elm.BjtNpn(circle=True).right().anchor('base').label('2N3904', loc='right', ofst=(0.2, 0)))
    d.add(elm.Ground().at(q2.emitter))
    d.add(elm.Resistor().up().at(q2.collector).toy(8.6).label('100 Ω', loc='bottom'))
    d.add(elm.Line().left().tox(rr.center[0] + 1))
    d.add(elm.Line().down().toy(y))
    d.add(elm.Dot())
    d.add(elm.Line().down(1.2).at(p4.center))
    sp = d.add(elm.Speaker().right().anchor('in1').label('piezo', loc='right'))
    d.add(elm.Line().left(0.4).at(sp.in2))
    d.add(elm.Ground())
    d.add(elm.Label().at((12.5, 1.6)).label(
        'CD40106: pin 14 → +12 V, pin 7 → 0 V, 0.1 µF bypass,\nunused inputs 5, 9, 11, 13 → 0 V', fontsize=10))
