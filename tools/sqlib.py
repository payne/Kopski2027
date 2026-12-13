"""Helpers for the beginner side quests.

Two tools:

* Breadboard: describe where every part goes on a solderless breadboard. It then
  - checks the layout against the intended circuit (a netlist you write by hand), so a
    misplaced lead is caught before anyone builds it;
  - draws a Fritzing-style picture (breadboard.svg);
  - writes a placement table (part, value, holes) for building it by hand or in Fritzing.
* Falstad: write a circuit for the free Falstad CircuitJS simulator
  (https://www.falstad.com/circuit/circuitjs.html) and make a link that opens it.

Hole names: columns are numbered from 1. Terminal-strip rows are a-e (top half) and f-j
(bottom half); each column of five holes (a-e or f-j) is connected inside the board.
Power rails: "T+", "T-" (top) and "B+", "B-" (bottom), written with a column number,
e.g. "T+3". Each rail is one long connection along its whole length.
"""

from __future__ import annotations

import html
import textwrap
import math
import re
import urllib.parse

# --------------------------------------------------------------------------------------
# Breadboard
# --------------------------------------------------------------------------------------

P = 18  # pixels between holes
TOP_ROWS = "abcde"
BOT_ROWS = "fghij"

RES_COLORS = ["#000000", "#8B4513", "#E00000", "#FF8C00", "#FFD700",
              "#00A000", "#0050FF", "#8A2BE2", "#808080", "#FFFFFF"]
GOLD = "#C8A23C"

WIRE_COLORS = {
    "red": "#d62728", "black": "#222222", "blue": "#1f5fbf", "green": "#2ca02c",
    "yellow": "#e6c200", "orange": "#ff7f0e", "white": "#f4f4f4", "purple": "#8e44ad",
    "brown": "#8c564b", "grey": "#888888",
}


def _parse_hole(h: str):
    m = re.fullmatch(r"(T\+|T-|B\+|B-|[a-j])(\d+)", h)
    if not m:
        raise ValueError(f"bad hole name {h!r}")
    return m.group(1), int(m.group(2))


def _value_digits(ohms: float):
    """Return (d1, d2, multiplier_exponent) for a 4-band resistor colour code."""
    exp = int(math.floor(math.log10(ohms))) - 1
    sig = round(ohms / 10 ** exp)
    if sig >= 100:
        sig //= 10
        exp += 1
    return sig // 10, sig % 10, exp


def fmt_ohms(ohms: float) -> str:
    for div, suf in ((1e6, " MΩ"), (1e3, " kΩ")):
        if ohms >= div:
            v = ohms / div
            return (f"{v:g}" + suf)
    return f"{ohms:g} Ω"


PIN_NAMES = {"A": "anode (+; on an LED, the long lead)", "K": "cathode (−, band/flat side)", "W": "wiper", "+": "+ lead",
             "-": "− lead", "1": "lead 1", "2": "lead 2", "3": "lead 3"}


class Part:
    def __init__(self, kind, name, pins, label="", **kw):
        self.kind = kind
        self.name = name
        self.pins = pins  # dict pin-name -> hole
        self.label = label
        self.kw = kw


class Breadboard:
    def __init__(self, title: str, columns: int = 30):
        self.title = title
        self.columns = columns
        self.parts: list[Part] = []
        self.wires: list[tuple[str, str, str]] = []
        self.leads: list[tuple[str, str, str, str, str]] = []  # name, hole, text, colour, side
        self.notes: list[str] = []

    # ---- adding things ------------------------------------------------------------
    def wire(self, h1, h2, color="green"):
        self.wires.append((h1, h2, color))

    def lead(self, name, hole, text, color="red", side="top"):
        """A wire that leaves the board (battery lead, probe, antenna, off-board part)."""
        self.leads.append((name, hole, text, color, side))

    def resistor(self, name, h1, h2, ohms):
        self.parts.append(Part("R", name, {"1": h1, "2": h2}, fmt_ohms(ohms), ohms=ohms))

    def led(self, name, anode, cathode, color="red"):
        self.parts.append(Part("LED", name, {"A": anode, "K": cathode}, f"{color} LED", color=color))

    def diode(self, name, anode, cathode, label="1N4148"):
        self.parts.append(Part("D", name, {"A": anode, "K": cathode}, label))

    def cap(self, name, h1, h2, label, polar=False):
        """For polar=True, h1 is the + lead."""
        pins = {"+": h1, "-": h2} if polar else {"1": h1, "2": h2}
        self.parts.append(Part("C", name, pins, label, polar=polar))

    def twolead(self, name, h1, h2, label, pin_names=("1", "2"), style="generic"):
        self.parts.append(Part("2L", name, {pin_names[0]: h1, pin_names[1]: h2}, label, style=style))

    def transistor(self, name, e, b, c, label="2N3904"):
        """TO-92, flat face toward you: legs E, B, C left to right in one row."""
        self.parts.append(Part("Q", name, {"E": e, "B": b, "C": c}, label))

    def regulator(self, name, out, gnd, inp, label="78L05"):
        """TO-92 78L05, flat face toward you: legs OUT, GND, IN left to right."""
        self.parts.append(Part("Q", name, {"OUT": out, "GND": gnd, "IN": inp}, label))

    def trimmer(self, name, end1, wiper, end2, label):
        self.parts.append(Part("POT", name, {"1": end1, "W": wiper, "3": end2}, label))

    def ic(self, name, col, npins, label, pin_labels=None):
        """DIP chip across the centre gap, notch to the left; pin 1 at row f, column col."""
        half = npins // 2
        pins = {}
        for i in range(half):
            pins[str(i + 1)] = f"f{col + i}"
            pins[str(npins - i)] = f"e{col + i}"
        self.parts.append(Part("IC", name, pins, label, col=col, npins=npins,
                               pin_labels=pin_labels or {}))

    def note(self, text):
        self.notes.append(text)

    # ---- connectivity -------------------------------------------------------------
    @staticmethod
    def _strip(h):
        row, col = _parse_hole(h)
        if row in ("T+", "T-", "B+", "B-"):
            return row
        return f"{'top' if row in TOP_ROWS else 'bot'}{col}"

    def actual_nets(self):
        parent = {}

        def find(x):
            parent.setdefault(x, x)
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a, b):
            parent[find(a)] = find(b)

        for h1, h2, _ in self.wires:
            union(self._strip(h1), self._strip(h2))
        pins = []
        for p in self.parts:
            for pin, h in p.pins.items():
                pins.append((f"{p.name}.{pin}", self._strip(h)))
        for name, h, *_ in self.leads:
            pins.append((name, self._strip(h)))
        groups = {}
        for pn, s in pins:
            groups.setdefault(find(s), set()).add(pn)
        return {frozenset(g) for g in groups.values() if len(g) > 1}

    def check(self, expected_nets):
        """expected_nets: iterable of iterables of 'Part.pin' (or lead names)."""
        # one lead per hole
        used = {}
        holes = [(f"{p.name}.{pin}", h) for p in self.parts for pin, h in p.pins.items()]
        holes += [(f"wire {a}-{b}", a) for a, b, _ in self.wires]
        holes += [(f"wire {a}-{b}", b) for a, b, _ in self.wires]
        holes += [(n, h) for n, h, *_ in self.leads]
        errors = []
        for who, h in holes:
            row, col = _parse_hole(h)
            if not 1 <= col <= self.columns:
                errors.append(f"{who}: hole {h} is off the board")
            if h in used:
                errors.append(f"hole {h} used twice: {used[h]} and {who}")
            used[h] = who
        exp = {frozenset(n) for n in expected_nets if len(n) > 1}
        act = self.actual_nets()
        for n in exp - act:
            errors.append("expected net not found: " + ", ".join(sorted(n)))
        for n in act - exp:
            errors.append("unexpected net on breadboard: " + ", ".join(sorted(n)))
        if errors:
            raise SystemExit(f"[{self.title}] breadboard check FAILED:\n  " + "\n  ".join(errors))
        return True

    # ---- drawing ------------------------------------------------------------------
    def _xy(self, h):
        row, col = _parse_hole(h)
        x = self.x0 + (col - 1) * P
        y = self.rowy[row]
        return x, y

    def svg(self) -> str:
        left_text = max([len(t) for _, _, t, _, sd in self.leads if sd == "left"] or [0])
        right_text = max([len(t) for _, _, t, _, sd in self.leads if sd == "right"] or [0])
        self.x0 = 70 + int(left_text * 6.2) + (45 if left_text else 0)
        top_lines = max([t.count("\n") + 1 for _, _, t, _, sd in self.leads if sd == "top"] or [0])
        top = 70 + top_lines * 12 + (20 if top_lines else 0)
        self.rowy = {"T+": top, "T-": top + P}
        y = top + 2.6 * P
        for r in TOP_ROWS:
            self.rowy[r] = y
            y += P
        y += 0.9 * P
        for r in BOT_ROWS:
            self.rowy[r] = y
            y += P
        self.rowy["B+"] = y + 0.6 * P
        self.rowy["B-"] = y + 1.6 * P
        W = self.x0 + (self.columns - 1) * P + 70 + (int(right_text * 6.2) + 45 if right_text else 0)
        board_top = top - 0.8 * P
        board_bot = self.rowy["B-"] + 0.8 * P
        bot_lines = max([t.count("\n") + 1 for _, _, t, _, sd in self.leads if sd == "bottom"] or [0])
        H = board_bot + 90 + bot_lines * 12
        o = []
        o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.0f}" height="{H:.0f}" '
                 f'viewBox="0 0 {W:.0f} {H:.0f}" font-family="Helvetica, Arial, sans-serif">')
        o.append(f'<rect width="100%" height="100%" fill="white"/>')
        o.append(f'<text x="{W/2:.0f}" y="24" text-anchor="middle" font-size="15" font-weight="bold">'
                 f'{html.escape(self.title)}</text>')
        # board
        o.append(f'<rect x="{self.x0 - 30}" y="{board_top:.1f}" width="{(self.columns - 1) * P + 60}" '
                 f'height="{board_bot - board_top:.1f}" rx="8" fill="#f2f0e6" stroke="#bbb"/>')
        # centre gap
        gy = (self.rowy["e"] + self.rowy["f"]) / 2
        o.append(f'<rect x="{self.x0 - 30}" y="{gy - 4:.1f}" width="{(self.columns - 1) * P + 60}" '
                 f'height="8" fill="#e2dfd2"/>')
        # rail stripes
        for r, col in (("T+", "#d62728"), ("T-", "#1f5fbf"), ("B+", "#d62728"), ("B-", "#1f5fbf")):
            yy = self.rowy[r] + (-0.5 * P if r in ("T+", "B+") else 0.5 * P)
            o.append(f'<line x1="{self.x0 - 20}" y1="{yy:.1f}" x2="{self.x0 + (self.columns - 1) * P + 20}" '
                     f'y2="{yy:.1f}" stroke="{col}" stroke-width="1.5"/>')
            o.append(f'<text x="{self.x0 - 24}" y="{self.rowy[r] + 4:.1f}" font-size="12" text-anchor="end" '
                     f'fill="{col}" font-weight="bold">{r[1]}</text>')
        # holes
        for r in list(self.rowy):
            for c in range(1, self.columns + 1):
                x, yy = self._xy(f"{r}{c}")
                o.append(f'<rect x="{x - 2.5:.1f}" y="{yy - 2.5:.1f}" width="5" height="5" fill="#555"/>')
        # labels
        for r in TOP_ROWS + BOT_ROWS:
            o.append(f'<text x="{self.x0 - 14}" y="{self.rowy[r] + 4:.1f}" font-size="10" fill="#777" '
                     f'text-anchor="end">{r}</text>')
        for c in range(1, self.columns + 1):
            if c == 1 or c % 5 == 0:
                x = self.x0 + (c - 1) * P
                o.append(f'<text x="{x}" y="{self.rowy["a"] - 8:.1f}" font-size="9" fill="#777" '
                         f'text-anchor="middle">{c}</text>')
                o.append(f'<text x="{x}" y="{self.rowy["j"] + 15:.1f}" font-size="9" fill="#777" '
                         f'text-anchor="middle">{c}</text>')
        # wires (under parts)
        for h1, h2, color in self.wires:
            (x1, y1), (x2, y2) = self._xy(h1), self._xy(h2)
            c = WIRE_COLORS.get(color, color)
            o.append(f'<line x1="{x1}" y1="{y1:.1f}" x2="{x2}" y2="{y2:.1f}" stroke="#333" '
                     f'stroke-width="5" stroke-linecap="round"/>')
            o.append(f'<line x1="{x1}" y1="{y1:.1f}" x2="{x2}" y2="{y2:.1f}" stroke="{c}" '
                     f'stroke-width="3.4" stroke-linecap="round"/>')
        # off-board leads
        for name, h, text, color, side in self.leads:
            x, yy = self._xy(h)
            c = WIRE_COLORS.get(color, color)
            if side == "top":
                ex, ey, anchor, ty = x, board_top - 18, "middle", board_top - 24
            elif side == "bottom":
                ex, ey, anchor, ty = x, board_bot + 18, "middle", board_bot + 32
            elif side == "left":
                ex, ey, anchor, ty = self.x0 - 45, yy, "end", yy + 4
            else:
                ex, ey, anchor, ty = self.x0 + (self.columns - 1) * P + 45, yy, "start", yy + 4
            o.append(f'<line x1="{x}" y1="{yy:.1f}" x2="{ex}" y2="{ey:.1f}" stroke="#333" stroke-width="5" '
                     f'stroke-linecap="round"/>')
            o.append(f'<line x1="{x}" y1="{yy:.1f}" x2="{ex}" y2="{ey:.1f}" stroke="{c}" stroke-width="3.4" '
                     f'stroke-linecap="round"/>')
            tx = ex + (-4 if anchor == "end" else 4 if anchor == "start" else 0)
            lines = text.split("\n") if side in ("top", "bottom") else [text.replace("\n", " ")]
            for i, ln in enumerate(lines):
                dy = ty + i * 12 - (len(lines) - 1) * 12 if side == "top" else ty + i * 12
                o.append(f'<text x="{tx}" y="{dy:.1f}" font-size="11" text-anchor="{anchor}">'
                         f'{html.escape(ln)}</text>')
        # parts
        for p in self.parts:
            o.append(getattr(self, f"_draw_{p.kind}")(p))
        # legend / notes
        ny = board_bot + 30 + bot_lines * 12
        maxch = int((W - 40) / 6.0)
        legend = "Parts: " + " · ".join(f"{p.name} = {p.label}" for p in self.parts)
        for ln in textwrap.wrap(legend, maxch):
            o.append(f'<text x="20" y="{ny:.1f}" font-size="11" fill="#000" font-weight="bold">{html.escape(ln)}</text>')
            ny += 14
        ny += 4
        for n in self.notes:
            for ln in textwrap.wrap(n, maxch):
                o.append(f'<text x="20" y="{ny:.1f}" font-size="11" fill="#333">{html.escape(ln)}</text>')
                ny += 14
        o.append("</svg>")
        svg = "\n".join(o)
        # grow canvas if notes overflow
        if ny > H:
            svg = svg.replace(f'height="{H:.0f}" viewBox="0 0 {W:.0f} {H:.0f}"',
                              f'height="{ny + 10:.0f}" viewBox="0 0 {W:.0f} {ny + 10:.0f}"', 1)
        return svg

    # two-lead body helper
    def _body2(self, p, h1, h2, fill, length=26, width=9, rx=4, extra=""):
        (x1, y1), (x2, y2) = self._xy(h1), self._xy(h2)
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
        dist = math.hypot(x2 - x1, y2 - y1)
        length = min(length, max(dist - 6, 10))
        s = [f'<line x1="{x1}" y1="{y1:.1f}" x2="{x2}" y2="{y2:.1f}" stroke="#999" stroke-width="1.6"/>',
             f'<g transform="translate({mx:.1f},{my:.1f}) rotate({ang:.1f})">',
             f'<rect x="{-length / 2:.1f}" y="{-width / 2}" width="{length:.1f}" height="{width}" rx="{rx}" '
             f'fill="{fill}" stroke="#333" stroke-width="0.8"/>', extra.format(L=length, W=width), "</g>"]
        s.append(self._label(p, mx, my, ang))
        return "\n".join(s)

    def _label(self, p, mx, my, ang):
        horiz = abs(math.sin(math.radians(ang))) < 0.5
        dx, dy = (0, -10) if horiz else (8, 4)
        anchor = "middle" if horiz else "start"
        txt = p.name
        return (f'<text x="{mx + dx:.1f}" y="{my + dy:.1f}" font-size="10" text-anchor="{anchor}" '
                f'fill="#000" stroke="white" stroke-width="3" paint-order="stroke">{html.escape(txt)}</text>')

    def _draw_R(self, p):
        d1, d2, e = _value_digits(p.kw["ohms"])
        bands = [RES_COLORS[d1], RES_COLORS[d2], RES_COLORS[e] if e >= 0 else GOLD, GOLD]
        xs = [-0.32, -0.16, 0.0, 0.3]
        b = "".join(f'<rect x="{x * 26 - 1.5:.1f}" y="-4.5" width="3" height="9" fill="{c}"/>'
                    for x, c in zip(xs, bands))
        return self._body2(p, p.pins["1"], p.pins["2"], "#e8d3a2", extra=b.replace("{", "{{").replace("}", "}}"))

    def _draw_D(self, p):
        # band at the cathode end (positive x in local frame)
        extra = '<rect x="5" y="-4" width="3" height="8" fill="#ccc"/>'
        return self._body2(p, p.pins["A"], p.pins["K"], "#c0392b", length=18, width=8, rx=2, extra=extra)

    def _draw_C(self, p):
        h1, h2 = list(p.pins.values())
        if p.kw.get("polar"):
            # body runs + (h1) -> - (h2); stripe (minus marking) near h2 end
            extra = '<rect x="6" y="-6" width="5" height="12" fill="#dfe6f3"/><text x="8.5" y="3" font-size="8" text-anchor="middle" fill="#1f3c88">-</text>'
            return self._body2(p, h1, h2, "#1f3c88", length=22, width=12, rx=3, extra=extra)
        return self._body2(p, h1, h2, "#e9a23b", length=14, width=10, rx=5)

    def _draw_2L(self, p):
        h1, h2 = list(p.pins.values())
        fills = {"crystal": "#c9ccd1", "piezo": "#333333", "generic": "#9fb4c7", "jumper": "#ffffff",
                 "speaker": "#555555"}
        if p.kw.get("style") == "jumper":
            (x1, y1), (x2, y2) = self._xy(h1), self._xy(h2)
            s = (f'<line x1="{x1}" y1="{y1:.1f}" x2="{x2}" y2="{y2:.1f}" stroke="#ff7f0e" stroke-width="3" '
                 f'stroke-dasharray="4 3"/>')
            return s + self._label(p, (x1 + x2) / 2, (y1 + y2) / 2, math.degrees(math.atan2(y2 - y1, x2 - x1)))
        return self._body2(p, h1, h2, fills.get(p.kw.get("style"), "#9fb4c7"), length=20, width=12, rx=3)

    def _draw_LED(self, p):
        (x1, y1), (x2, y2) = self._xy(p.pins["A"]), self._xy(p.pins["K"])
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        col = {"red": "#ff3b3b", "green": "#3bd14a", "yellow": "#ffd23b"}.get(p.kw["color"], "#ff3b3b")
        ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
        s = [f'<line x1="{x1}" y1="{y1:.1f}" x2="{x2}" y2="{y2:.1f}" stroke="#999" stroke-width="1.6"/>',
             f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="7" fill="{col}" stroke="#900" stroke-width="1"/>',
             f'<text x="{x1:.1f}" y="{y1 - 5:.1f}" font-size="9" text-anchor="middle" fill="#900">+</text>']
        s.append(self._label(p, mx, my - 4, ang))
        return "\n".join(s)

    def _draw_Q(self, p):
        hs = list(p.pins.values())
        xs = [self._xy(h)[0] for h in hs]
        y = self._xy(hs[0])[1]
        x0, x1 = min(xs) - 7, max(xs) + 7
        s = [f'<path d="M{x0},{y + 4} L{x1},{y + 4} L{x1},{y - 4} Q{(x0 + x1) / 2},{y - 16} {x0},{y - 4} Z" '
             f'fill="#222" stroke="#000"/>']
        for (pin, h) in p.pins.items():
            x, yy = self._xy(h)
            s.append(f'<circle cx="{x}" cy="{yy:.1f}" r="2" fill="#bbb"/>')
            s.append(f'<text x="{x}" y="{yy + 14:.1f}" font-size="8" text-anchor="middle" fill="#000" '
                     f'stroke="white" stroke-width="2.5" paint-order="stroke">{html.escape(pin)}</text>')
        s.append(f'<text x="{x1 + 4}" y="{y - 2:.1f}" font-size="10" text-anchor="start" font-weight="bold" '
                 f'stroke="white" stroke-width="3" paint-order="stroke">{html.escape(p.name)}</text>')
        return "\n".join(s)

    def _draw_POT(self, p):
        hs = list(p.pins.values())
        pts = [self._xy(h) for h in hs]
        xs = [q[0] for q in pts]
        ys = [q[1] for q in pts]
        x0, x1, y0, y1 = min(xs) - 8, max(xs) + 8, min(ys) - 8, max(ys) + 8
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        s = [f'<rect x="{x0}" y="{y0:.1f}" width="{x1 - x0}" height="{y1 - y0:.1f}" rx="2" fill="#2a5db0" '
             f'stroke="#123"/>',
             f'<circle cx="{cx}" cy="{cy:.1f}" r="4.5" fill="#e8e8e8" stroke="#555"/>',
             f'<line x1="{cx - 3}" y1="{cy:.1f}" x2="{cx + 3}" y2="{cy:.1f}" stroke="#555" stroke-width="1.2"/>']
        for (pin, h) in p.pins.items():
            x, yy = self._xy(h)
            s.append(f'<circle cx="{x}" cy="{yy:.1f}" r="2" fill="#ddd"/>')
            s.append(f'<text x="{x}" y="{y1 + 10:.1f}" font-size="8" text-anchor="middle" '
                     f'stroke="white" stroke-width="2.5" paint-order="stroke">{"W" if pin == "W" else pin}</text>')
        s.append(f'<text x="{cx}" y="{y0 - 4:.1f}" font-size="10" text-anchor="middle" stroke="white" '
                 f'stroke-width="3" paint-order="stroke">{html.escape(p.name)}</text>')
        return "\n".join(s)

    def _draw_IC(self, p):
        col, n = p.kw["col"], p.kw["npins"]
        half = n // 2
        xa = self.x0 + (col - 1) * P - 9
        xb = self.x0 + (col + half - 2) * P + 9
        ya, yb = self.rowy["e"] - 6, self.rowy["f"] + 6
        cy = (ya + yb) / 2
        s = [f'<rect x="{xa}" y="{ya:.1f}" width="{xb - xa}" height="{yb - ya:.1f}" rx="2" fill="#2b2b2b"/>',
             f'<path d="M{xa},{cy - 5:.1f} A5,5 0 0 1 {xa},{cy + 5:.1f}" fill="#f2f0e6"/>',
             f'<circle cx="{xa + 6}" cy="{yb - 6:.1f}" r="1.8" fill="#bbb"/>',
             f'<text x="{(xa + xb) / 2}" y="{cy + 4:.1f}" font-size="10" fill="white" text-anchor="middle">'
             f'{html.escape(p.name + "  " + p.label)}</text>']
        for pin, h in p.pins.items():
            x, yy = self._xy(h)
            below = h[0] == "f"
            lab = p.kw["pin_labels"].get(pin, "")
            s.append(f'<text x="{x}" y="{yy + (13 if below else -7):.1f}" font-size="8" text-anchor="middle" '
                     f'fill="#000" stroke="white" stroke-width="2.5" paint-order="stroke">{pin}</text>')
        return "\n".join(s)

    def placement_table(self) -> str:
        rows = ["| Part | Value / type | Holes |", "|---|---|---|"]
        for p in self.parts:
            holes = ", ".join(f"{PIN_NAMES.get(k, k)} → {v}" for k, v in p.pins.items())
            if p.kind == "IC":
                holes = f"pin 1 at f{p.kw['col']}, notch to the left (pins {p.kw['npins'] // 2 + 1}–{p.kw['npins']} along row e)"
            rows.append(f"| {p.name} | {p.label} | {holes} |")
        for h1, h2, c in self.wires:
            rows.append(f"| wire | {c} jumper | {h1} ↔ {h2} |")
        for name, h, text, c, _ in self.leads:
            rows.append(f"| {name} | {text.replace(chr(10), ' ')} | {h} |")
        return "\n".join(rows)


# --------------------------------------------------------------------------------------
# Falstad CircuitJS
# --------------------------------------------------------------------------------------

FALSTAD_URL = "https://www.falstad.com/circuit/circuitjs.html"


class Falstad:
    """Build a CircuitJS text file. Coordinates are on a 16-pixel grid (pass grid units)."""

    G = 16

    def __init__(self, timestep=5e-6, sim_speed=10.2, current_speed=50, voltage_range=5):
        self.header = f"$ 1 {timestep:g} {sim_speed:g} {current_speed} {voltage_range:g} 50 5e-11"
        self.lines: list[str] = []

    def _p(self, *pts):
        return " ".join(str(int(round(v * self.G))) for v in pts)

    def wire(self, x1, y1, x2, y2):
        self.lines.append(f"w {self._p(x1, y1, x2, y2)} 0")

    def resistor(self, x1, y1, x2, y2, ohms):
        self.lines.append(f"r {self._p(x1, y1, x2, y2)} 0 {ohms:g}")

    def cap(self, x1, y1, x2, y2, farads, v0=0):
        """v0: starting voltage across the capacitor (used to kick an oscillator into starting)."""
        self.lines.append(f"c {self._p(x1, y1, x2, y2)} 0 {farads:g} {v0:g} 0.001")

    def pot(self, x1, y, x2, wiper_dy, ohms, position=0.5, label="Trimmer"):
        """Horizontal potentiometer from (x1, y) to (x2, y); the length must be a multiple of 2 units.
        The wiper terminal is at ((x1 + x2) / 2, y + wiper_dy)."""
        assert (x2 - x1) % 2 == 0 and abs(wiper_dy) < abs(x2 - x1)
        self.lines.append(f"174 {self._p(x1, y, x2, y + wiper_dy)} 0 {ohms:g} {position:g} {label}")

    def diode(self, x1, y1, x2, y2, model="1N4148"):
        """Anode at (x1, y1)."""
        self.lines.append(f"d {self._p(x1, y1, x2, y2)} 2 {model}")

    def led(self, x1, y1, x2, y2, rgb=(1, 0, 0)):
        """Anode at (x1, y1)."""
        self.lines.append(f"162 {self._p(x1, y1, x2, y2)} 2 default-led {rgb[0]} {rgb[1]} {rgb[2]} 0.01")

    def npn(self, bx, by, x2, y2, beta=200):
        """Base lead from (bx, by) to (x2, y2), drawn left to right: collector at (x2, y2-1), emitter at (x2, y2+1)."""
        self.lines.append(f"t {self._p(bx, by, x2, y2)} 0 1 0 0 {beta:g} default")

    def pnp(self, bx, by, x2, y2, beta=200):
        """Drawn left to right: emitter at (x2, y2-1), collector at (x2, y2+1)."""
        self.lines.append(f"t {self._p(bx, by, x2, y2)} 0 -1 0 0 {beta:g} default")

    def ground(self, x, y):
        self.lines.append(f"g {self._p(x, y, x, y + 1)} 0 0")

    def rail(self, x, y, volts, up=True):
        """A fixed supply voltage connected at (x, y); the label is drawn one unit away."""
        self.lines.append(f"R {self._p(x, y, x, y - 1 if up else y + 1)} 0 0 40 {volts:g} 0 0 0.5")

    def source(self, x1, y1, x2, y2, volts):
        """DC source, negative at (x1, y1), positive at (x2, y2)."""
        self.lines.append(f"v {self._p(x1, y1, x2, y2)} 0 0 40 {volts:g} 0 0 0.5")

    def ac_source(self, x1, y1, x2, y2, peak, freq):
        self.lines.append(f"v {self._p(x1, y1, x2, y2)} 0 1 {freq:g} {peak:g} 0 0 0.5")

    def switch(self, x1, y1, x2, y2, closed=False):
        self.lines.append(f"s {self._p(x1, y1, x2, y2)} 0 {0 if closed else 1} false")

    def schmitt_inverter(self, x1, y1, x2, y2, vdd, low, high):
        """Input at (x1, y1), output at (x2, y2). Ideal thresholds."""
        self.lines.append(f"183 {self._p(x1, y1, x2, y2)} 0 0.5 {low:g} {high:g} {vdd:g} 0")

    def raw(self, line):
        self.lines.append(line)

    def text(self) -> str:
        return "\n".join([self.header] + self.lines) + "\n"

    def url(self) -> str:
        return FALSTAD_URL + "?cct=" + urllib.parse.quote(self.text(), safe="")
