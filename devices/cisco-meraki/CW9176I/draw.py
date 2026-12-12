#!/usr/bin/env python3
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../../tools")); sys.path.insert(0, os.path.join(HERE, ".."))
from drawlib import *  # noqa
from ap_lib import *   # noqa

M, W, H = "CW9176I", 240, 51
# edge view: px positions read from the guide top-view diagram (3 px/mm, x0=40 px); items numbered 1-6 in the guide
X = lambda px: (px - 40) / 3.0
def parts(o):
    y0 = 20
    o.append(f'<rect x="{X(150)}" y="{y0}" width="{X(580)-X(150)}" height="{H-3.2-y0-1}" fill="#d5d8db" stroke="{EDGE}" stroke-width="0.5"/>')
    o.append(f'<rect x="{X(170)-3}" y="{y0+8}" width="6" height="6" rx="1" fill="{HOLE}" stroke="{EDGE}" stroke-width="0.4"/>'); o.append(label(X(170), y0+3.2, "GPS", 2.2, TEXTG, "middle"))
    o.append(hasp(X(215), y0+10, 5, 15))
    o.append(reset_hole(X(333), y0+8, 0.8)); o.append(label(X(333), y0+3.2, "MODE", 2.2, TEXTG, "middle"))
    o.append(rj45_port(X(358), y0+4, 17, 13.5)); o.append(label(X(383), y0+21, "CONSOLE", 2.2, TEXTG, "middle"))
    o.append(rj45_port(X(440), y0+4, 17, 13.5)); o.append(label(X(463), y0+21, "ETH1 10G PoE", 2.2, TEXTG, "middle"))
    o.append(kensington(X(644), y0+10, 5.0, 2.6))
if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    open(f"{out}/{M}_top.svg", "w").write(squircle_top(M, W, "CISCO", led_y=0.73, rr=0.16, ring=True))
    open(f"{out}/{M}_ports.svg", "w").write(cw_edge_view(M, W, H, parts, "Ports (edge view)"))
