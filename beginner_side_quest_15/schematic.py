"""Quest 15 schematic: SA602AN mixer lab, 3.58 MHz 'RF' into pin 1 and 10 MHz LO into pin 6."""
import sys
sys.path.insert(0, '../tools')
import schemdraw
import schemdraw.elements as elm
from sa602 import sa602

schemdraw.use('svg')
schemdraw.config(bgcolor='white')  # readable in GitHub dark mode too
with schemdraw.Drawing(file='schematic.svg', show=False) as d:
    d.config(fontsize=12)
    u = d.add(sa602(bottom=('6', '7', '3')).at((9, 0)))
    # RF input: 4.7k / 100 ohm attenuator, 0.001 uF coupling
    d.add(elm.Capacitor().left().at(u.pin1).length(2.2).label('0.001 µF'))
    n1 = d.add(elm.Dot())
    d.add(elm.Resistor().left().label('4.7 kΩ'))
    d.add(elm.Dot(open=True).label('3.58 MHz in\n(Quest 13, pin 4)', loc='left'))
    d.add(elm.Resistor().down().at(n1.center).length(2.2).label('100 Ω', loc='bottom'))
    d.add(elm.Ground())
    # pin 2 bypass
    d.add(elm.Line().left(1.3).at(u.pin2))
    d.add(elm.Capacitor().down().length(1.6).label('0.1 µF', loc='bottom'))
    d.add(elm.Ground())
    # LO input to pin 6: 1k / 68 ohm attenuator, 0.001 uF coupling
    d.add(elm.Line().down(1.6).at(u.pin6))
    d.add(elm.Capacitor().left().length(2.2).label('0.001 µF'))
    n2 = d.add(elm.Dot())
    d.add(elm.Resistor().left().label('1 kΩ'))
    d.add(elm.Dot(open=True).label('10 MHz LO in\n(Quest 14, pin 8)', loc='left'))
    d.add(elm.Resistor().down().at(n2.center).length(2).label('68 Ω', loc='bottom'))
    d.add(elm.Ground())
    d.add(elm.Line().down(0.6).at(u.pin7))
    d.add(elm.Label().at((u.pin7[0], u.pin7[1] - 0.95)).label('open', fontsize=10))
    d.add(elm.Line().down(0.8).at(u.pin3))
    d.add(elm.Ground())
    # supply
    d.add(elm.Line().up(1.8).at(u.pin8))
    s = d.add(elm.Dot())
    d.add(elm.Vdd().label('+5 V'))
    d.add(elm.Line().right(2).at(s.center))
    d.add(elm.Capacitor().down().length(1.0).label('0.1 µF', loc='bottom'))
    d.add(elm.Ground())
    # output
    d.add(elm.Capacitor().right().at(u.pin4).length(2.2).label('0.001 µF'))
    d.add(elm.Antenna().label('30 cm wire\n(to the SDR)', loc='right'))
    d.add(elm.Line().right(0.6).at(u.pin5))
    d.add(elm.Label().at((u.pin5[0] + 1.1, u.pin5[1])).label('open', fontsize=10))
