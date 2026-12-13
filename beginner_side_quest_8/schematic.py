"""Quest 8 schematic: CD40106 flasher (pins 1-2), tone (pins 3-4) and the beeper diode (Part C)."""
import schemdraw
import schemdraw.elements as elm
import schemdraw.logic as logic

schemdraw.use('svg')
schemdraw.config(bgcolor='white')  # readable in GitHub dark mode too
with schemdraw.Drawing(file='schematic.svg', show=False) as d:
    d.config(fontsize=12)
    # flasher
    g1 = d.add(logic.SchmittNot().at((2, 6)).anchor('in1').right().label('pin 1 → pin 2', loc='bottom', fontsize=10))
    d.add(elm.Line().up(1.5).at(g1.out))
    d.add(elm.Resistor().left().tox(g1.in1).label('100 kΩ'))
    d.add(elm.Line().down().toy(g1.in1))
    d.add(elm.Line().left(1).at(g1.in1))
    fl = d.add(elm.Dot())
    d.add(elm.Capacitor(polar=True).down().label('4.7 µF', loc='bottom'))
    d.add(elm.Ground())
    d.add(elm.Line().right(1).at(g1.out))
    o1 = d.add(elm.Dot())
    d.add(elm.Line().right(0.5))
    d.add(elm.Resistor().right().label('2.2 kΩ'))
    d.add(elm.LED().down().label('LED', loc='bottom'))
    d.add(elm.Ground())
    d.add(elm.Label().at((0.5, 9.3)).label('Flasher (Part A)', fontsize=13))
    # tone
    g2 = d.add(logic.SchmittNot().at((2, 0)).anchor('in1').right().label('pin 3 → pin 4', loc='bottom', fontsize=10))
    d.add(elm.Line().up(1.5).at(g2.out))
    d.add(elm.Resistor().left().tox(g2.in1).label('47 kΩ'))
    d.add(elm.Line().down().toy(g2.in1))
    d.add(elm.Line().left(1).at(g2.in1))
    tn = d.add(elm.Dot())
    d.add(elm.Capacitor().down().label('0.022 µF', loc='bottom'))
    d.add(elm.Ground())
    d.add(elm.Line().right(1.5).at(g2.out))
    d.add(elm.Dot())
    d.add(elm.Speaker().right().anchor('in1').label('piezo'))
    d.add(elm.Label().at((5.2, -2.6)).label('Tone (Part B)', fontsize=13))
    # beeper diode, Part C: anode on pin 2 (flasher output), band on pin 3 (tone input)
    d.add(elm.Line().down(1.2).at(o1.center))
    d.add(elm.Diode().down().label('1N4148\n(Part C)', loc='bottom').linestyle('--'))
    d.add(elm.Line().left().tox(tn.center[0] - 1.2).linestyle('--'))
    d.add(elm.Line().down().toy(tn.center).linestyle('--'))
    d.add(elm.Line().right().tox(tn.center).linestyle('--'))
    d.add(elm.Label().at((10.5, -3.6)).label(
        'CD40106: pin 14 → +12 V, pin 7 → 0 V, 0.1 µF from pin 14 to pin 7.\n'
        'Unused inputs 5, 9, 11, 13 → 0 V. Leave outputs 6, 8, 10, 12 open.', fontsize=10))
