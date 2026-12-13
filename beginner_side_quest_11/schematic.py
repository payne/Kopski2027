"""Quest 11 schematic: LM386 audio amplifier (gain 20, or 200 with the 10 µF on pins 1 and 8)."""
import schemdraw
import schemdraw.elements as elm

schemdraw.use('svg')
schemdraw.config(bgcolor='white')  # readable in GitHub dark mode too
with schemdraw.Drawing(file='schematic.svg', show=False) as d:
    d.config(fontsize=12)
    ic = d.add(elm.Ic(pins=[
        elm.IcPin(name='+IN', pin='3', side='left', slot='2/2'),
        elm.IcPin(name='−IN', pin='2', side='left', slot='1/2'),
        elm.IcPin(name='VS', pin='6', side='top', slot='1/2'),
        elm.IcPin(name='BYP', pin='7', side='top', slot='2/2'),
        elm.IcPin(name='OUT', pin='5', side='right'),
        elm.IcPin(name='GAIN', pin='1', side='bottom', slot='2/3'),
        elm.IcPin(name='GND', pin='4', side='bottom', slot='1/3'),
        elm.IcPin(name='GAIN', pin='8', side='bottom', slot='3/3'),
    ], size=(3.5, 3), pinspacing=1.0, edgepadW=0.6, label='LM386').at((6, 0)))
    gy = ic.pin4[1] - 2.2
    # input trimmer: ends IN and 0 V, wiper to pin 3
    pot = d.add(elm.Potentiometer().down().at((2, ic.pin3[1] + 1.5)).label('10 kΩ\nvolume', loc='top'))
    d.add(elm.Line().up(0.5).at(pot.start))
    d.add(elm.Line().left(1.5))
    d.add(elm.Dot(open=True).label('IN', loc='left'))
    d.add(elm.Line().down().at(pot.end).toy(gy))
    d.add(elm.Wire('-|').at(pot.tap).to(ic.pin3))
    # pin 2 to ground
    d.add(elm.Line().left(0.8).at(ic.pin2))
    d.add(elm.Line().down().toy(gy))
    # pin 4 to ground
    d.add(elm.Line().down().at(ic.pin4).toy(gy))
    # gain capacitor between pins 1 (+) and 8
    p1 = (ic.pin1[0], ic.pin1[1] - 1.0)
    p8 = (ic.pin8[0], ic.pin8[1] - 1.0)
    d.add(elm.Line().at(ic.pin1).to(p1))
    d.add(elm.Line().at(ic.pin8).to(p8))
    d.add(elm.Capacitor(polar=True).at(p1).to(p8).label('10 µF\n(gain 200)', loc='bottom', ofst=0.1).linestyle('--'))
    # supply
    d.add(elm.Line().up(1).at(ic.pin6))
    vs = d.add(elm.Dot())
    d.add(elm.Vdd().label('+9 V'))
    d.add(elm.Line().left(2.0).at(vs.center))
    d.add(elm.Capacitor(polar=True).down().label('100 µF', loc='bottom').length(1.6))
    d.add(elm.Ground())
    d.add(elm.Line().left(2.4).at((vs.center[0] - 2.0, vs.center[1])))
    d.add(elm.Capacitor().down().label('0.1 µF', loc='bottom').length(1.6))
    d.add(elm.Ground())
    d.add(elm.Label().at((ic.pin7[0] + 0.6, ic.pin7[1] + 0.4)).label('open', fontsize=10))
    # output: Zobel network and 220 µF to the speaker
    d.add(elm.Line().right(1).at(ic.pin5))
    o = d.add(elm.Dot())
    d.add(elm.Resistor().down().label('10 Ω', loc='bottom').length(1.8))
    d.add(elm.Capacitor().down().toy(gy).label('0.047 µF', loc='bottom'))
    d.add(elm.Capacitor(polar=True).right().at(o.center).label('220 µF'))
    d.add(elm.Line().right(0.6))
    sp = d.add(elm.Speaker().right().anchor('in1').label('8 Ω\nspeaker', loc='right'))
    d.add(elm.Line().down().at(sp.in2).toy(gy))
    # ground bus
    d.add(elm.Line().at((pot.end[0], gy)).tox(sp.in2))
    d.add(elm.Ground().at((ic.pin4[0], gy)))
