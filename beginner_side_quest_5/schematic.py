"""Quest 5 schematic: RC charging, 100 kΩ and 100 µF (time constant 10 s)."""
import schemdraw
import schemdraw.elements as elm

schemdraw.use('svg')
schemdraw.config(bgcolor='white')  # readable in GitHub dark mode too
with schemdraw.Drawing(file='schematic.svg', show=False) as d:
    d.config(fontsize=12)
    d.add(elm.Vdd().label('+5 V'))
    d.add(elm.Line().down(0.5))
    sw = d.add(elm.Switch().right().label('jumper\n"switch"'))
    d.add(elm.Resistor().right().label('R\n100 kΩ'))
    n = d.add(elm.Dot())
    d.add(elm.Line().right(2))
    d.add(elm.Dot(open=True).label('meter +', loc='right'))
    d.add(elm.Capacitor(polar=True).down().at(n.center).label('C\n100 µF', loc='bottom'))
    g = d.add(elm.Dot())
    d.add(elm.Line().right(2))
    d.add(elm.Dot(open=True).label('meter −', loc='right'))
    d.add(elm.Ground().at(g.center).label('0 V', loc='left'))
    d.add(elm.Label().at((n.center[0] - 2.5, n.center[1] - 4.2)).label('τ = R × C = 100 kΩ × 100 µF = 10 s', fontsize=11))
