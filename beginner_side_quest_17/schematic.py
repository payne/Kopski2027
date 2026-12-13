"""Quest 17 schematic: 40 m direct-conversion CW receiver, SA602AN with a crystal VXO and a toroid input circuit."""
import sys
sys.path.insert(0, '../tools')
import schemdraw
import schemdraw.elements as elm
from sa602 import sa602

schemdraw.use('svg')
schemdraw.config(bgcolor='white')  # readable in GitHub dark mode too
with schemdraw.Drawing(file='schematic.svg', show=False) as d:
    d.config(fontsize=12)
    u = d.add(sa602(bottom=('3', '6', '7')).at((14, 0)))
    gy = -7.0
    # ---- oscillator: crystal VXO on pins 6 and 7 ----
    d.add(elm.Line().down().at(u.pin3).toy(u.pin3[1] - 0.8))
    d.add(elm.Ground())
    d.add(elm.Line().down(1.2).at(u.pin6))
    a6 = d.add(elm.Dot())
    d.add(elm.Line().down(1.2).at(u.pin7))
    a7 = d.add(elm.Dot())
    d.add(elm.Capacitor().at(a6.center).to(a7.center).label('220 pF', loc='top', ofst=0.1))
    d.add(elm.Capacitor().down().at(a7.center).length(1.6).label('220 pF', loc='bottom'))
    d.add(elm.Ground())
    d.add(elm.Line().right(1.6).at(a7.center))
    d.add(elm.Resistor().down().length(1.6).label('22 kΩ\n(optional)', loc='bottom'))
    d.add(elm.Ground())
    d.add(elm.Line().down().at(a6.center).toy(a6.center[1] - 2.6))
    d.add(elm.Crystal().left().length(2.4).label('7.030 MHz\ncrystal'))
    x = d.add(elm.Dot())
    d.add(elm.Capacitor().down().length(1.6).label('22 pF', loc='bottom'))
    d.add(elm.Ground())
    d.add(elm.Line().left(1.6).at(x.center))
    d.add(elm.CapacitorTrim().down().length(1.6).label('3.5–13 pF\ntrimmer (tune)', loc='top'))
    d.add(elm.Ground())
    # ---- input: three windings on one T37-2 toroid ----
    yt, yb = 3.6, 0.6
    xm, xi, xo = 2.6, 5.4, 8.2          # main winding, input link, output link
    d.add(elm.Inductor2(loops=4).down().at((xm, yt)).to((xm, yb))
          .label('main winding\n≈19–20 turns', loc='bottom', fontsize=10))
    d.add(elm.Inductor2(loops=2).down().at((xi, yt)).to((xi, yb)).label('link in\n3–4 turns', loc='bottom', fontsize=10))
    d.add(elm.Inductor2(loops=2).down().at((xo, yt)).to((xo, yb)).label('link out\n3–4 turns', loc='bottom', fontsize=10))
    bx0, bx1, by0, by1 = xm - 0.6, xo + 1.6, -0.1, 4.3
    for p, q in (((bx0, by1), (bx1, by1)), ((bx1, by1), (bx1, by0)), ((bx1, by0), (bx0, by0)), ((bx0, by0), (bx0, by1))):
        d.add(elm.Line().at(p).to(q).linestyle('--'))
    d.add(elm.Label().at(((bx0 + bx1) / 2, by0 - 0.45)).label('all three windings on one T37-2 toroid', fontsize=10))
    for xx in (xm, xi, xo):
        d.add(elm.Line().down().at((xx, yb)).toy(-1.4))
        d.add(elm.Ground())
    # tuning capacitors across the main winding (left of the toroid)
    d.add(elm.Line().up(0.8).at((xm, yt)))
    d.add(elm.Line().left(1.8))
    t = d.add(elm.Dot())
    d.add(elm.Capacitor().down().toy(-1.4).label('330 pF', loc='bottom'))
    d.add(elm.Ground())
    d.add(elm.Line().left(2.0).at(t.center))
    d.add(elm.CapacitorTrim().down().toy(-1.4).label('3.5–13 pF\ntrimmer (peak)', loc='top'))
    d.add(elm.Ground())
    # antenna -> RF gain -> link in
    d.add(elm.Line().up(1.8).at((xi, yt)))
    d.add(elm.ResistorVar().left().length(2.6).label('1 kΩ trimmer\n(RF gain)', loc='top'))
    d.add(elm.Line().left(2.2))
    d.add(elm.Antenna().label('antenna', loc='left'))
    # link out -> 0.001 uF -> pin 1; pin 2 bypass
    d.add(elm.Line().up(0.6).at((xo, yt)))
    d.add(elm.Line().right(1.5))
    d.add(elm.Capacitor().right().length(1.8).label('0.001 µF'))
    d.add(elm.Wire('|-').to(u.pin1))
    d.add(elm.Line().left(1.0).at(u.pin2))
    d.add(elm.Capacitor().down().length(1.4).label('0.1 µF', loc='bottom'))
    d.add(elm.Ground())
    # ---- output and power: as Quest 16 ----
    d.add(elm.Line().right(1).at(u.pin4))
    o4 = d.add(elm.Dot())
    d.add(elm.Line().right(1).at(u.pin5))
    d.add(elm.Capacitor().up().toy(o4.center).label('0.022 µF', loc='bottom'))
    d.add(elm.Capacitor(polar=True).right().at(o4.center).length(2.2).label('10 µF'))
    d.add(elm.Line().right(0.8))
    d.add(elm.Dot(open=True).label('to the LM386 module\n(as Quest 16)', loc='right'))
    d.add(elm.Line().up(1.2).at(u.pin8))
    s = d.add(elm.Dot())
    d.add(elm.Vdd().label('+5 V from the 78L05 (as Quest 16)'))
    d.add(elm.Line().right(1.6).at(s.center))
    d.add(elm.Capacitor().down().length(1.0).label('0.1 µF', loc='bottom'))
    d.add(elm.Ground())
