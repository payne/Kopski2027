"""Quest 7 schematic: two-transistor astable multivibrator ('blinky')."""
import schemdraw
import schemdraw.elements as elm

schemdraw.use('svg')
schemdraw.config(bgcolor='white')  # readable in GitHub dark mode too
with schemdraw.Drawing(file='schematic.svg', show=False) as d:
    d.config(fontsize=12)
    top, gy = 10, 0.4
    q1 = d.add(elm.BjtNpn(circle=True).right().reverse().at((4, 2)).anchor('base')
               .label('Q1\n2N3904', loc='left', ofst=(0.6, 0)))
    q2 = d.add(elm.BjtNpn(circle=True).right().at((10, 2)).anchor('base')
               .label('Q2\n2N3904', loc='right', ofst=(0.6, 0)))
    x1, x2 = q1.collector[0], q2.collector[0]
    d.add(elm.Line().at((x1, top)).tox(x2))
    d.add(elm.Vdd().at((7, top)).label('+5 V'))
    # collector chains
    d.add(elm.Resistor().down().at((x1, top)).length(2.2).label('R1\n330 Ω', loc='top'))
    d.add(elm.LED().down().length(2).label('LED1', loc='top'))
    d.add(elm.Line().down().toy(4.5))
    c1 = d.add(elm.Dot())
    d.add(elm.Line().down().toy(q1.collector))
    d.add(elm.Resistor().down().at((x2, top)).length(2.2).label('R4\n330 Ω', loc='bottom'))
    d.add(elm.LED().down().length(2).label('LED2', loc='bottom'))
    d.add(elm.Line().down().toy(4.5))
    c2 = d.add(elm.Dot())
    d.add(elm.Line().down().toy(q2.collector))
    # base resistors
    d.add(elm.Dot().at((5.5, top)))
    d.add(elm.Resistor().down().length(3).label('R3\n47 kΩ', loc='bottom'))
    d.add(elm.Line().down().toy(3.0))
    b1 = d.add(elm.Dot())
    d.add(elm.Line().down().toy(q1.base))
    d.add(elm.Line().left().tox(q1.base))
    d.add(elm.Dot().at((8.5, top)))
    d.add(elm.Resistor().down().length(3).label('R2\n47 kΩ', loc='top'))
    d.add(elm.Line().down().toy(3.0))
    b2 = d.add(elm.Dot())
    d.add(elm.Line().down().toy(q2.base))
    d.add(elm.Line().right().tox(q2.base))
    # cross-coupling capacitors: + on the collector side
    d.add(elm.Capacitor(polar=True).at(c1.center).to(b2.center).label('C1 10 µF', loc='top', ofst=0.15))
    d.add(elm.Capacitor(polar=True).at(c2.center).to(b1.center).label('C2 10 µF', loc='bottom', ofst=0.15))
    # emitters to 0 V
    d.add(elm.Line().down().at(q1.emitter).toy(gy))
    d.add(elm.Line().right().tox(x2))
    d.add(elm.Line().up().toy(q2.emitter))
    d.add(elm.Ground().at((7, gy)).label('0 V', loc='right'))
