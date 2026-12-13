"""Quest 6 schematics: NPN low-side switch and PNP high-side switch."""
import schemdraw
import schemdraw.elements as elm

schemdraw.use('svg')
schemdraw.config(bgcolor='white')  # readable in GitHub dark mode too
with schemdraw.Drawing(file='schematic.svg', show=False) as d:
    d.config(fontsize=12)
    # NPN low-side
    d.add(elm.Label().at((1.5, 9.5)).label('NPN low-side switch', fontsize=13))
    d.add(elm.Vdd().at((3, 8)).label('+5 V'))
    d.add(elm.Resistor().down().label('330 Ω', loc='bottom'))
    d.add(elm.LED().down().label('LED', loc='bottom'))
    q1 = d.add(elm.BjtNpn(circle=True).right().anchor('collector').label('2N3904', loc='right', ofst=(0.1, 0)))
    d.add(elm.Ground().at(q1.emitter).label('0 V', loc='right', ofst=0.3))
    d.add(elm.Resistor().left().at(q1.base).label('10 kΩ'))
    d.add(elm.Dot(open=True).label('control', loc='left'))
    d.add(elm.Label().at((1.2, -0.9)).label('control = +5 V → LED on\ncontrol = 0 V → LED off', fontsize=11))
    # PNP high-side
    d.add(elm.Label().at((9.5, 9.5)).label('PNP high-side switch', fontsize=13))
    d.add(elm.Vdd().at((11, 8)).label('+5 V'))
    d.add(elm.Line().down(0.5))
    q2 = d.add(elm.BjtPnp(circle=True).right().anchor('emitter').label('2N3906', loc='right', ofst=(0.1, 0)))
    d.add(elm.Resistor().left().at(q2.base).label('10 kΩ'))
    d.add(elm.Dot(open=True).label('control', loc='left'))
    d.add(elm.Resistor().down().at(q2.collector).label('330 Ω', loc='bottom'))
    d.add(elm.LED().down().label('LED', loc='bottom'))
    d.add(elm.Ground().label('0 V', loc='right'))
    d.add(elm.Label().at((9.6, -0.9)).label('control = 0 V → LED on\ncontrol = +5 V → LED off', fontsize=11))
