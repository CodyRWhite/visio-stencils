#!/usr/bin/env python3
"""Dell EMC PowerProtect DD6400 controller (2U, Data Domain DD6400 head only): Front, Front no bezel, Rear. Units = mm."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dellcommon import *  # noqa

W, H = 482.6, 88.9
CH = 434.3
EAR = (W - CH) / 2

def ears(o):
    for x0 in (0, W - EAR):
        o.append(f'<rect x="{x0}" y="0.4" width="{EAR}" height="{H-0.8}" fill="#262626" stroke="{LINE}" stroke-width="0.4"/>')
    for hx in (EAR/2, W - EAR/2):
        for hy in (7, 44.4, 81.8):
            o.append(f'<rect x="{hx-3.5}" y="{hy-3}" width="7" height="6" rx="3" fill="#000"/>')

def right_panel(o):
    rx = W - 7
    o.append(f'<rect x="{rx-4.5}" y="8" width="9" height="{H-16}" rx="1.5" fill="#1a1a1a" stroke="#555" stroke-width="0.3"/>')
    o.append(f'<circle cx="{rx}" cy="16" r="3.2" fill="#222" stroke="#aaa" stroke-width="0.6"/><line x1="{rx}" y1="13.6" x2="{rx}" y2="16" stroke="#ccc" stroke-width="0.6"/>')
    o.append(f'<rect x="{rx-3}" y="25" width="6" height="3" fill="#b5b5b5"/>')
    o.append(f'<rect x="{rx-2.4}" y="34" width="4.8" height="1.8" fill="#888"/>' + led(rx, 40, "#3c3", 0.8))

def front_bezel():
    o = []; ears(o)
    o.append(f'<rect x="{EAR}" y="0.4" width="{CH}" height="{H-0.8}" fill="#161616" stroke="{LINE}" stroke-width="0.5"/>')
    # honeycomb bezel with centre badge (hexagonal cells, silver rims)
    o.append(hex_bezel(EAR + 8, 4, CH - 16, H - 8, 7.0, skip=lambda cx, cy: abs(cx - W/2) < 42 and abs(cy - H/2) < 17 or (abs(cx - W/2 - 40) < 28 and cy > H - 24)))
    o.append(f'<rect x="{W/2-36}" y="{H/2-9}" width="72" height="18" fill="#101010"/>')
    o.append(label(W/2, H/2 + 4, "DELL EMC", 9, "#f2f2f2", "middle", "bold"))
    o.append(label(W/2 + 40, H - 16, "PowerProtect", 3.4, "#d8d8d8", "start"))
    right_panel(o)
    return svgdoc(W, H, "Dell EMC PowerProtect DD6400 - Front (bezel on, 2U)", "".join(o))

def front_open():
    o = []; ears(o)
    o.append(f'<rect x="{EAR}" y="0.4" width="{CH}" height="{H-0.8}" fill="{DARK}" stroke="{LINE}" stroke-width="0.5"/>')
    right_panel(o)
    # 12x 3.5in bays: 4 columns x 3 rows, numbered 0-3 / 4-7 / 8-11 reading by row
    x0 = EAR + 5; cw = (CH - 20) / 4; rh = (H - 11) / 3
    for r_ in range(3):
        for c in range(4):
            o.append(lff_drive(x0 + c * cw + 0.8, 4 + r_ * rh + 0.5, cw - 1.6, rh - 1.2))
    return svgdoc(W, H, "Dell EMC PowerProtect DD6400 - Front, no bezel (2U)", "".join(o))

def rear():
    Wc, Hc = CH, 86.8
    X = lambda px: (px - 43) * 0.6204
    Y = lambda py: (py - 210) * 0.7057
    o = []
    o.append(f'<rect x="0.4" y="0.4" width="{Wc-0.8}" height="{Hc-0.8}" fill="#9fa1a3" stroke="{LINE}" stroke-width="0.7"/>')
    def slot(a, b, c, d):
        return vent_plate(X(a), Y(c), X(b) - X(a), Y(d) - Y(c), fill="#c9cbcd")
    # left riser: three full-height slots
    o.append(slot(70, 235, 213, 238)); o.append(slot(70, 235, 242, 268)); o.append(slot(70, 235, 275, 302))
    # centre riser: two full-height slots + half-height position above the NDC
    o.append(slot(300, 485, 220, 240)); o.append(slot(300, 485, 248, 268)); o.append(slot(300, 420, 280, 302))
    # right riser: two slots
    o.append(slot(545, 743, 213, 243)); o.append(slot(545, 743, 245, 272))
    # left-bottom I/O: ID, iDRAC, serial, VGA, 2x USB
    o.append(f'<circle cx="{X(56)}" cy="{Y(318)}" r="2" fill="#2d6fd0" stroke="#111" stroke-width="0.3"/>')
    o.append(rj45(X(88), Y(308), 12, 10, leds=True))
    o.append(db9(X(128), Y(311), 22, 9))
    o.append(vga(X(178), Y(311), 22, 9))
    o.append(usb_a(X(237), Y(309), 10, 6)); o.append(usb_a(X(237), Y(320), 10, 6))
    # network daughter card ethMa-ethMd
    o.append(f'<rect x="{X(268)}" y="{Y(305)}" width="{X(414)-X(268)}" height="{Y(332)-Y(305)}" fill="#c9cbcd" stroke="#555" stroke-width="0.4"/>')
    for i in range(4):
        o.append(rj45(X(272) + i * 22.4, Y(309), 17, 13, leds=True))
    # PSUs (1100 W)
    for n, (a, b) in enumerate(((447, 585), (590, 740))):
        x0, x1 = X(a), X(b)
        o.append(f'<rect x="{x0}" y="{Y(277)}" width="{x1-x0}" height="{Y(333)-Y(277)}" fill="#d0d2d4" stroke="#666" stroke-width="0.4"/>')
        o.append(iec_c14(x0 + 5, Y(287), 17, 14))
        o.append(fan_round(x0 + 56, Y(305), 11))
        o.append(f'<rect x="{x0+6}" y="{Y(320)}" width="9" height="2.5" fill="#f08a24"/>')
        o.append(label(x0 + 14, Hc - 2, f"PSU {n}", 1.7, "#222", "middle"))
    return svgdoc(Wc, Hc, "Dell EMC PowerProtect DD6400 - Rear (2U)", "".join(o))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    open(f"{out}/DD6400_front.svg", "w").write(front_bezel())
    open(f"{out}/DD6400_front_nobezel.svg", "w").write(front_open())
    open(f"{out}/DD6400_rear.svg", "w").write(rear())
    print("ok")
