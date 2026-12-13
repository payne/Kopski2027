"""Quest 4 schematic: 5 V bench supply with a 78L05 regulator."""
import schemdraw
import schemdraw.elements as elm

schemdraw.use('svg')
schemdraw.config(bgcolor='white')  # readable in GitHub dark mode too
with schemdraw.Drawing(file='schematic.svg', show=False) as d:
    d.config(fontsize=12)
    bat = d.add(elm.Battery().up().reverse().label('12 V\n8 × AA', loc='bottom'))
    d.add(elm.Switch().right().at(bat.end).label('power\nswitch'))
    d.add(elm.Diode().right().label('1N4148').label('reverse-battery\nprotection', loc='bottom', fontsize=10))
    raw = d.add(elm.Dot())
    d.add(elm.Line().right(1.5))
    reg = d.add(elm.VoltageRegulator().right().anchor('in').label('78L05', loc='top'))
    d.add(elm.Line().right(1).at(reg.out))
    o1 = d.add(elm.Dot())
    d.add(elm.Line().right(2))
    o2 = d.add(elm.Dot())
    d.add(elm.Line().right(2))
    o3 = d.add(elm.Dot())
    d.add(elm.Line().right(2.5))
    d.add(elm.Dot(open=True).label('header pin 3: +5 V', loc='right'))
    gy = bat.start[1]
    # input capacitor on the raw rail
    d.add(elm.Capacitor(polar=True).down().at(raw.center).toy(gy).label('1 µF\ntantalum', loc='bottom'))
    d.add(elm.Line().up(1.5).at(raw.center))
    d.add(elm.Dot(open=True).label('header pin 1:\n+12 V raw', loc='top'))
    # regulator ground leg
    d.add(elm.Line().down().at(reg.gnd).toy(gy))
    # output parts
    d.add(elm.Capacitor().down().at(o1.center).toy(gy).label('0.1 µF', loc='bottom'))
    d.add(elm.Capacitor(polar=True).down().at(o2.center).toy(gy).label('4.7 µF', loc='bottom'))
    d.add(elm.Resistor().down().at(o3.center).length(2).label('1 kΩ', loc='bottom'))
    d.add(elm.LED().down().toy(gy).label('power\nLED', loc='bottom'))
    # ground return
    d.add(elm.Line().left().at((o3.center[0], gy)).tox(bat.start))
    d.add(elm.Line().right(2.5).at((o3.center[0], gy)))
    d.add(elm.Dot(open=True).label('header pin 2: 0 V', loc='right'))
    d.add(elm.Ground().at((reg.gnd[0], gy)))
