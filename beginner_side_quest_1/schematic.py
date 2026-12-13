"""Quest 1 schematic: 12 V battery, resistor R, red LED. Run tools/make_side_quest_figures.py to render."""
import schemdraw
import schemdraw.elements as elm

schemdraw.use('svg')
schemdraw.config(bgcolor='white')  # readable in GitHub dark mode too
with schemdraw.Drawing(file='schematic.svg', show=False) as d:
    d.config(fontsize=13)
    bat = d.add(elm.Battery().up().reverse().label('12 V\n8 × AA', loc='bottom'))
    d.add(elm.Line().right(1).at(bat.end).label('red wire', loc='top'))
    d.add(elm.Resistor().right().label('R = 1 kΩ (try 680 Ω–10 kΩ)'))
    d.add(elm.LED().down().label('red LED\nlong lead on top', loc='bottom'))
    d.add(elm.Line().left().tox(bat.start).label('black wire (0 V)', loc='bottom'))
    d.add(elm.Line().up().to(bat.start))
