#!/usr/bin/env python3
"""Dell EMC Data Domain DD2200 (2U): Front (bezel on) and Rear. Units = mm. python3 draw.py OUTDIR"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dellcommon import *  # noqa

def front():
    W, H = 482.6, 88.9
    o = []
    ear = 17.5
    o.append(rack_ears(W, H, ear=ear, fill="#202020"))
    # chassis + bezel (bezel nearly full width, hex perforated sides, glossy centre panel)
    o.append(f'<rect x="{ear}" y="0.5" width="{W-2*ear}" height="{H-1}" fill="{DARK}" stroke="{LINE}" stroke-width="0.5"/>')
    bx, bw = 12, W - 24
    o.append(f'<rect x="{bx}" y="2" width="{bw}" height="{H-4}" rx="2.5" fill="#1a1a1a" stroke="#555" stroke-width="0.6"/>')
    o.append(f'<defs>{hexmesh_pattern("hx", 3.0)}</defs>')
    o.append(f'<rect x="{bx+34}" y="6" width="{bw-68}" height="{H-12}" fill="url(#hx)"/>')
    # side latch recesses
    for lx in (bx + 17, bx + bw - 25):
        o.append(f'<rect x="{lx}" y="{H/2-12}" width="8" height="24" rx="2.5" fill="#0c0c0c" stroke="#666" stroke-width="0.5"/>')
    # centre glossy panel
    cx0, cw = bx + 48 + 20, 250
    o.append(f'<rect x="{cx0}" y="17" width="{cw}" height="{H-34}" rx="2" fill="#070707" stroke="#444" stroke-width="0.5"/>')
    o.append(label(cx0 + cw/2, 39.5, "EMC²", 9, "#f0f0f0", "middle", "bold"))
    o.append(label(cx0 + cw/2, 52.5, "DATA DOMAIN", 8, "#e0e0e0", "middle"))
    o.append(f'<rect x="{cx0+12}" y="{H-28}" width="{cw-24}" height="1.4" fill="#1b9bd7"/>')
    # model label + power button window at right of the panel
    o.append(label(cx0 + cw + 12, 22, "DD2200", 2.2, "#aaa"))
    o.append(f'<circle cx="{cx0+cw+22}" cy="26" r="2.2" fill="none" stroke="#777" stroke-width="0.5"/>')
    o.append(led(cx0 + cw + 30, 26, "#3a8dde", 1.0))
    return svgdoc(W, H, "Dell EMC Data Domain DD2200 - Front (bezel on, 2U)", "".join(o))

def rear():
    W, H = 444.5, 88.9
    k = lambda px: (px - 95) * 0.7287          # reference-photo px -> mm
    o = []
    o.append(f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" fill="#bfc1c3" stroke="{LINE}" stroke-width="0.8"/>')
    # top row: five I/O slots (0..4 left to right); slots 0,1 populated with dual RJ45 modules in the reference photo
    tops = [(112, 203), (228, 322), (343, 433), (455, 548), (571, 665)]
    for i, (a, b) in enumerate(tops):
        x0, x1 = k(a), k(b)
        o.append(vent_plate(x0, 2, x1 - x0, 36, fill="#d9dbdd"))
        o.append(f'<rect x="{x1-9}" y="4" width="5.5" height="30" fill="#f08a24" stroke="#8a4a0e" stroke-width="0.3"/>' if i < 2 else
                 f'<rect x="{x1-9}" y="14" width="5" height="12" fill="#222"/>')
        if i < 2:
            o.append(f'<rect x="{x0+1.5}" y="4" width="{x1-x0-13}" height="32" fill="#111" stroke="#444" stroke-width="0.3"/>')
            for j in range(2):
                o.append(rj45(x0 + 6 + j * 25, 14, 14, 11, leds=True))
        o.append(label((x0 + x1) / 2 - 3, 36.3, f"SLOT {i}", 2, "#333", "middle"))
    # bottom row: onboard SP module
    o.append(f'<rect x="{k(100)}" y="42" width="{k(378)-k(100)}" height="44" fill="#d9dbdd" stroke="#777" stroke-width="0.4"/>')
    o.append(vent_plate(k(100) + 2, 44, k(205) - k(100) - 2, 40, fill="#cfd1d3", slots=False))
    o.append(label(k(118), 82, "SP", 2, "#333"))
    for yy, c in ((50, "#3c3"), (57, "#3c3"), (64, "#fc3")):
        o.append(led(k(123), yy, c, 1.0))
    # quad GbE in orange block
    ox = k(218)
    o.append(f'<rect x="{ox}" y="46" width="{k(283)-ox}" height="36" fill="#f08a24" stroke="#8a4a0e" stroke-width="0.4"/>')
    for r_ in range(2):
        for c in range(2):
            o.append(rj45(ox + 2.5 + c * 20, 49 + r_ * 16, 18, 13.5, leds=True))
    o.append(label(ox + 22, 85, "4x 1GbE", 2, "#333", "middle"))
    # mgmt RJ45 over USB, serial DB9
    mx = k(288)
    o.append(rj45(mx, 50, 14, 11, leds=True)); o.append(usb_a(mx, 65, 14, 7))
    o.append(label(mx + 7, 77, "MGMT / USB", 1.8, "#333", "middle"))
    o.append(f'<rect x="{k(316)-1}" y="52" width="{k(362)-k(316)+2}" height="16" fill="#e8c21f" stroke="#7a6600" stroke-width="0.3"/>')
    o.append(db9(k(316) + 2.5, 56, 24, 9, fill="#333"))
    o.append(label((k(316)+k(362))/2, 77, "SERIAL", 1.8, "#333", "middle"))
    # PSUs (fan + handle + inlet)
    for n, (a, b) in enumerate(((383, 490), (495, 603))):
        x0, x1 = k(a), k(b)
        o.append(f'<rect x="{x0}" y="42" width="{x1-x0}" height="44" fill="#d9dbdd" stroke="#777" stroke-width="0.4"/>')
        o.append(fan_round(x0 + 20, 64, 17))
        o.append(f'<rect x="{x0+44}" y="46" width="{x1-x0-48}" height="36" fill="#2a2a2a" stroke="#555" stroke-width="0.3"/>')
        o.append(f'<rect x="{x0+50}" y="52" width="14" height="8" fill="#111" stroke="#666" stroke-width="0.3"/>')
        for i, c in enumerate(("#3c3", "#3c3", "#fc3")):
            o.append(led(x0 + 70 + i * 5, 50, c, 1.0))
        o.append(f'<rect x="{x0+50}" y="64" width="22" height="3" fill="#f08a24"/>')
        o.append(label(x0 + 44 + (x1-x0-44)/2, 84.5, f"PSU {n}", 1.9, "#ddd", "middle"))
    # right-most lower module (blank / vented, black pull handle + orange tab)
    x0, x1 = k(610), k(700)
    o.append(vent_plate(x0, 42, x1 - x0, 44, fill="#d9dbdd"))
    o.append(f'<rect x="{x0+30}" y="46" width="20" height="36" rx="2" fill="#111"/><rect x="{x0+52}" y="55" width="4" height="18" fill="#f08a24"/>')
    # rack handles (blue/black)
    o.append(f'<rect x="0" y="0" width="5" height="{H}" fill="#111"/><rect x="{W-5}" y="0" width="5" height="{H}" fill="#111"/>')
    return svgdoc(W, H, "Dell EMC Data Domain DD2200 - Rear (2U)", "".join(o))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    open(f"{out}/DD2200_front.svg", "w").write(front())
    open(f"{out}/DD2200_rear.svg", "w").write(rear())
    print("ok")
