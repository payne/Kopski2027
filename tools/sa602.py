"""Shared SA602 (NE602) symbol for the side-quest schematics."""
import schemdraw.elements as elm


def sa602(bottom=("3", "6", "7")):
    """SA602 as a box. Pins 1, 2 on the left, 4, 5 on the right, 8 on top, the rest on the bottom (left to right)."""
    names = {"3": "GND", "6": "OSC B", "7": "OSC E"}
    pins = [
        # on the left and right sides, pins are listed bottom to top
        elm.IcPin(name="IN B", pin="2", side="left"),
        elm.IcPin(name="IN A", pin="1", side="left"),
        elm.IcPin(name="OUT B", pin="5", side="right"),
        elm.IcPin(name="OUT A", pin="4", side="right"),
        elm.IcPin(name="VCC", pin="8", side="top"),
    ] + [elm.IcPin(name=names[p], pin=p, side="bottom") for p in bottom]
    return elm.Ic(pins=pins, pinspacing=1.5, edgepadW=1.0, edgepadH=1.0, label="SA602AN").right()
