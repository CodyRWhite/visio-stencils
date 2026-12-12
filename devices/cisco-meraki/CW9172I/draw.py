#!/usr/bin/env python3
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../../tools")); sys.path.insert(0, os.path.join(HERE, ".."))
from drawlib import *  # noqa
from ap_lib import *   # noqa

M, W, H = "CW9172I", 200, 53
# edge view: px positions read from the guide 'Product View Port' diagram (3.5 px/mm, x0=50 px, apex y=255 px)
X = lambda px: (px - 50) / 3.5
Y = lambda py: (py - 255) / 3.5
def parts(o):
    o.append(f'<rect x="{X(205)}" y="{Y(347)}" width="{X(640)-X(205)}" height="{Y(425)-Y(347)}" fill="#d5d8db" stroke="{EDGE}" stroke-width="0.5"/>')
    o.append(dc_jack(X(290), Y(372), 4.4)); o.append(label(X(290), Y(347)-1.2, "54V DC", 2.2, TEXTG, "middle"))
    o.append(rj45_port(X(330), Y(350), 17, 13.5)); o.append(label(X(358), Y(347)-1.2, "2.5G PoE", 2.2, TEXTG, "middle"))
    o.append(f'<rect x="{X(413)}" y="{Y(350)}" width="16" height="11" rx="1" fill="#e6e8ea" stroke="{EDGE}" stroke-width="0.4"/>')  # console port cover
    o.append(label(X(441), Y(347)-1.2, "CONSOLE", 2.2, TEXTG, "middle"))
    o.append(reset_hole(X(498), Y(366), 0.8)); o.append(label(X(498), Y(347)-1.2, "RESET", 2.2, TEXTG, "middle"))
    o.append(hasp(X(592), Y(380), 5, 16))
    o.append(kensington(X(662), Y(350), 5.0, 2.6))
if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    open(f"{out}/{M}_top.svg", "w").write(squircle_top(M, W, "CISCO", led_y=0.73, rr=0.16, ring=True))
    open(f"{out}/{M}_ports.svg", "w").write(cw_edge_view(M, W, H, parts, "Ports (edge view)"))
