"""Quest 16 schematic: WWV direct-conversion receiver, SA602AN mixer + 10 MHz LO + LM386 module."""
import sys
sys.path.insert(0, '../tools')
import schemdraw
import schemdraw.elements as elm
from sa602 import sa602

schemdraw.use('svg')
schemdraw.config(bgcolor='white')  # readable in GitHub dark mode too
with schemdraw.Drawing(file='schematic.svg', show=False) as d:
    d.config(fontsize=12)
    u = d.add(sa602(bottom=('6', '7', '3')).at((10, 0)))
    top = 10.5          # +9 V rail
    r5 = 8.0            # +5 V rail
    # 9 V battery
    bat = d.add(elm.Battery().up().reverse().at((-1, top - 2.5)).label('9 V', loc='bottom'))
    d.add(elm.Line().down(0.6).at(bat.start))
    d.add(elm.Ground())
    d.add(elm.Line().right().at(bat.end).tox(21.5).label('+9 V', loc='top'))
    # 78L05
    d.add(elm.Line().down().at((1, top)).toy(r5))
    d.add(elm.Dot().at((1, top)))
    reg = d.add(elm.VoltageRegulator().right().at((1, r5)).anchor('in').label('78L05', loc='top'))
    d.add(elm.Ground().at(reg.gnd))
    d.add(elm.Line().right(1).at(reg.out))
    p5 = d.add(elm.Dot())
    d.add(elm.Capacitor(polar=True).down().length(1.4).label('1 µF', loc='bottom'))
    d.add(elm.Ground())
    d.add(elm.Line().right().at(p5.center).tox(u.pin8).label('+5 V', loc='top'))
    p8 = d.add(elm.Dot())
    d.add(elm.Line().down().toy(u.pin8))
    d.add(elm.Line().right(1.4).at(p8.center))
    d.add(elm.Capacitor().down().length(1.4).label('0.1 µF\n(at pin 8)', loc='bottom'))
    d.add(elm.Ground())
    # 10 MHz oscillator can, powered from +5 V
    can = d.add(elm.Ic(pins=[elm.IcPin(name='VCC', pin='14', side='top'),
                             elm.IcPin(name='GND', pin='7', side='bottom'),
                             elm.IcPin(name='OUT', pin='8', side='right')],
                       size=(3.2, 2.4), label='10 MHz\ncan').right().at((3.0, -4.6)))
    d.add(elm.Vdd().at(can.pin14).label('+5 V'))
    d.add(elm.Ground().at(can.pin7))
    d.add(elm.Resistor().right().at(can.pin8).length(2).label('1 kΩ'))
    lo = d.add(elm.Dot())
    d.add(elm.Resistor().down().length(1.6).label('68 Ω', loc='bottom'))
    d.add(elm.Ground())
    d.add(elm.Capacitor().right().at(lo.center).length(1.6).label('0.001 µF'))
    d.add(elm.Wire('-|').to(u.pin6))
    d.add(elm.Line().down(0.6).at(u.pin7))
    d.add(elm.Label().at((u.pin7[0], u.pin7[1] - 0.95)).label('open', fontsize=10))
    d.add(elm.Line().down(0.8).at(u.pin3))
    d.add(elm.Ground())
    # antenna, RF gain trimmer, pin 1; pin 2 bypass
    d.add(elm.Capacitor().left().at(u.pin1).length(2).label('0.001 µF'))
    d.add(elm.Line().left(3.5))
    w = d.here
    pot = d.add(elm.Potentiometer().down().at((w[0] - 0.9, w[1] + 1.6)).label('1 kΩ trimmer\n(RF gain)', loc='top'))
    d.add(elm.Line().at(pot.tap).to(w))
    d.add(elm.Ground().at(pot.end))
    d.add(elm.Line().up(0.4).at(pot.start))
    d.add(elm.Antenna().label('antenna:\n5–15 m wire', loc='left'))
    d.add(elm.Line().left(1.4).at(u.pin2))
    d.add(elm.Capacitor().down().length(1.6).label('0.1 µF', loc='bottom'))
    d.add(elm.Ground())
    # audio out: 0.022 uF across pins 4-5, 10 uF to the LM386 module
    d.add(elm.Line().right(1).at(u.pin4))
    o4 = d.add(elm.Dot())
    d.add(elm.Line().right(1).at(u.pin5))
    d.add(elm.Capacitor().up().toy(o4.center).label('0.022 µF', loc='bottom'))
    d.add(elm.Capacitor(polar=True).right().at(o4.center).length(2.2).label('10 µF'))
    mod = d.add(elm.Ic(pins=[elm.IcPin(name='IN', side='left'),
                             elm.IcPin(name='+9 V', side='top'),
                             elm.IcPin(name='0 V', side='bottom'),
                             elm.IcPin(name='SPK', side='right')],
                       size=(3.6, 2.6), label='LM386\nmodule').right().anchor('inL1'))
    d.add(elm.Line().up().at(mod.inT1).toy(top))
    d.add(elm.Dot())
    d.add(elm.Ground().at(mod.inB1))
    d.add(elm.Line().right(0.5).at(mod.inR1))
    d.add(elm.Speaker().right().anchor('in1').label('speaker', loc='right'))
