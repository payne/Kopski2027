"""Regenerate the side-quest figures.

Run from the repo root:

    uv run --no-project --with schemdraw python tools/make_side_quest_figures.py

For every beginner_side_quest_N folder it runs whichever of these files exist:

* schematic.py  -> schematic.svg (drawn with schemdraw)
* breadboard.py -> breadboard.svg, after checking the layout against the netlist in the file;
                   also fills the "breadboard" block in README.md with the picture and a placement table
* falstad.py    -> falstad.txt, and fills the "falstad" block in README.md with a link that opens the
                   circuit in the Falstad simulator

README blocks are the text between <!-- BEGIN generated:NAME --> and <!-- END generated:NAME -->.
"""

from __future__ import annotations

import os
import re
import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))



def add_white_background(svg_path):
    """Put a solid white rectangle behind a schemdraw SVG, so its black lines stay visible on dark backgrounds
    (e.g. GitHub in dark mode). A CSS background-color alone isn't honored by every viewer."""
    s = svg_path.read_text()
    if 'id="bg"' in s:
        return
    m = re.search(r'viewBox="([-\d.e]+) ([-\d.e]+) ([-\d.e]+) ([-\d.e]+)"', s)
    x, y, w, h = m.groups()
    i = s.index(">", s.index("<svg")) + 1
    rect = f'<rect id="bg" x="{x}" y="{y}" width="{w}" height="{h}" fill="white"/>'
    svg_path.write_text(s[:i] + rect + s[i:])

def replace_block(readme: Path, name: str, body: str) -> None:
    text = readme.read_text()
    pat = re.compile(rf"(<!-- BEGIN generated:{name} -->\n).*?(<!-- END generated:{name} -->)", re.S)
    if not pat.search(text):
        raise SystemExit(f"{readme}: no generated:{name} block")
    text = pat.sub(lambda m: m.group(1) + body.rstrip() + "\n" + m.group(2), text)
    readme.write_text(text)


def main() -> None:
    quests = sorted(ROOT.glob("beginner_side_quest_*"), key=lambda p: int(p.name.rsplit("_", 1)[1]))
    for q in quests:
        readme = q / "README.md"
        old = os.getcwd()
        os.chdir(q)
        try:
            if (q / "schematic.py").exists():
                runpy.run_path("schematic.py", run_name="__main__")
                add_white_background(q / "schematic.svg")
                print(f"{q.name}: schematic.svg")
            if (q / "breadboard.py").exists():
                ns = runpy.run_path("breadboard.py")
                bb, nets = ns["bb"], ns["NETS"]
                bb.check(nets)
                (q / "breadboard.svg").write_text(bb.svg())
                intro = ns.get("INTRO", "").strip()
                body = []
                if intro:
                    body += [intro, ""]
                body += [f"![Breadboard layout for {bb.title}](breadboard.svg)", "",
                         "*Fritzing-style layout drawn from [breadboard.py](breadboard.py). A script checked it "
                         "against the circuit: every lead lands on the right net. To make it in Fritzing, see "
                         "[How to use these drawings](../beginner_side_quests.md#how-to-use-the-schematics-simulations-and-breadboard-drawings).*",
                         "", "<details><summary>Placement table (part by part)</summary>", "",
                         bb.placement_table(), "", "</details>"]
                replace_block(readme, "breadboard", "\n".join(body))
                print(f"{q.name}: breadboard.svg (net check passed)")
            if (q / "falstad.py").exists():
                ns = runpy.run_path("falstad.py")
                f = ns["f"]
                (q / "falstad.txt").write_text(f.text())
                body = [f"**[▶ Open this circuit in the Falstad simulator]({f.url()})** (runs in your web browser, "
                        "nothing to install).", ""]
                note = ns.get("NOTE", "").strip()
                if note:
                    body += [note, ""]
                body += ["If the link doesn't open, go to https://www.falstad.com/circuit/circuitjs.html, choose "
                         "**File → Import From Text**, and paste the contents of [falstad.txt](falstad.txt)."]
                replace_block(readme, "falstad", "\n".join(body))
                print(f"{q.name}: falstad.txt")
        finally:
            os.chdir(old)


if __name__ == "__main__":
    main()
