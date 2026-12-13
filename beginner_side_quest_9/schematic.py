"""Quest 9 schematic: 2N3904 common-emitter amplifier with divider bias."""
import schemdraw
import schemdraw.elements as elm

schemdraw.use('svg')
schemdraw.config(bgcolor='white')  # readable in GitHub dark mode too
with schemdraw.Drawing(file='schematic.svg', show=False) as d:
    d.config(fontsize=12)
    top = 9
    d.add(elm.Vdd().at((3, top)).label('+12 V'))
    d.add(elm.Line().right(4).at((3, top)))
    d.add(elm.Resistor().down().at((3, top)).label('R1\n100 kΩ', loc='bottom'))
    b = d.add(elm.Dot())
    d.add(elm.Resistor().down().label('R2\n15 kΩ', loc='bottom'))
    gb = d.add(elm.Ground())
    d.add(elm.Resistor().down().at((7, top)).label('R_C\n5.6 kΩ', loc='bottom'))
    c = d.add(elm.Dot())
    q = d.add(elm.BjtNpn(circle=True).anchor('collector').label('2N3904', loc='right', ofst=(-0.2, -0.6)))
    d.add(elm.Line().left().at(q.base).tox(b.center))
    d.add(elm.Line().down(0.4).at(q.emitter))
    e = d.add(elm.Dot())
    d.add(elm.Resistor().down().toy(gb.start).label('R_E\n1 kΩ', loc='bottom'))
    d.add(elm.Ground())
    d.add(elm.Line().right(2).at(e.center).linestyle('--'))
    d.add(elm.Capacitor(polar=True).down().toy(gb.start).label('100 µF\n(Part C)', loc='bottom').linestyle('--'))
    d.add(elm.Ground())
    d.add(elm.Capacitor().left().at(b.center).label('0.1 µF'))
    d.add(elm.Dot(open=True).label('IN', loc='left'))
    d.add(elm.Capacitor().right().at(c.center).length(4).label('0.1 µF'))
    d.add(elm.Dot(open=True).label('OUT', loc='right'))
