#!/usr/bin/env python3
"""Cisco Secure Firewall 1230 (CSF1230-TD-K9 / CSF1230-ASA-K9) - Front + Rear SVGs (mm).
Chassis 43.7 H x 438.1 W x 285 D (see NOTES.md for the width/depth ordering question).
I/O (ports, SSD) are on the FRONT; power switch, AC inlet and fans are on the REAR."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from _lib_fpr import *

CW, CH = 438.1, 43.7

def front():
    W, H = 482.6, 44.45
    ear = (W - CW) / 2
    y0 = (H - CH) / 2
    o = [svg_open(W, H, "Cisco Secure Firewall 1230 - Front (1RU, rack brackets attached)", hexdefs())]
    o.append(rack_ears(W, H, ear=ear, fill=SILD))
    o.append(f'<rect x="{ear}" y="{y0}" width="{CW}" height="{CH}" fill="{SILV}" stroke="{LINE}" stroke-width="0.5"/>')
    X = ear; Y = y0
    o.append(vent(X + 24, Y + 3, 22, 38)); o.append(vent(X + 68, Y + 2, 28, 5)); o.append(vent(X + 345, Y + 6, 80, 32)); o.append(vent(X + 214, Y + 5, 10, 34))
    o.append(label(X + 6, Y + 8, "cisco", 4, "#444", weight="bold"))
    o.append(label(X + 6, Y + 11.2, "Secure Firewall 1200", 1.4, "#555"))
    o.append(f'<circle cx="{X+5.7}" cy="{Y+29.6}" r="0.9" fill="#222"/>'); o.append(label(X + 5.7, Y + 33.5, "RESET", 1.3, "#333", "middle"))
    o.append(usb_a_vert(X + 15, Y + 17, 7, 14)); o.append(label(X + 18.5, Y + 34.5, "USB", 1.3, "#333", "middle"))
    o.append(f'<rect x="{X+32.5}" y="{Y+31}" width="10" height="3.4" rx="1.7" fill="#b5b5b5" stroke="#555" stroke-width="0.3"/><rect x="{X+34}" y="{Y+32}" width="7" height="1.4" rx="0.7" fill="{PORT}"/>')
    o.append(label(X + 37.5, Y + 37.2, "USB-C CONSOLE", 1.2, "#333", "middle"))
    o.append(rj45(X + 49, Y + 8, 17.5, 12.5, leds=True)); o.append(label(X + 57.7, Y + 6.6, "MGMT", 1.4, "#333", "middle"))
    o.append(rj45(X + 49, Y + 24, 17.5, 12.5)); o.append(label(X + 57.7, Y + 40.2, "CONSOLE", 1.3, "#333", "middle"))
    o.append(f'<rect x="{X+70}" y="{Y+30}" width="29" height="6" fill="none" stroke="#777" stroke-width="0.3"/>')
    o.append(leds_row(X + 73, Y + 33, 5, 5.2))
    for r in range(2):
        for c in range(4):
            x = X + 99.5 + c * 16.4; y = Y + 8.5 + r * 15
            o.append(rj45(x, y, 15.4, 13.5, leds=True))
    for c in range(4):
        o.append(label(X + 99.5 + c * 16.4 + 7.7, Y + 6.8, 1 + c, 1.4, "#333", "middle"))
        o.append(label(X + 99.5 + c * 16.4 + 7.7, Y + 40.4, 5 + c, 1.4, "#333", "middle"))
    for i in range(4):
        col, row = i % 2, i // 2
        x = X + 175 + col * 17.2; y = Y + 8.5 + row * 15
        o.append(sfp_cage(x, y, 16.4, 13.5)); o.append(label(x + 8.2, Y + 6.8 if row == 0 else Y + 40.4, 9 + i, 1.4, "#333", "middle"))
    o.append(f'<rect x="{X+227}" y="{Y+26}" width="8.5" height="8.5" rx="1" fill="#d8d8d8" stroke="#666" stroke-width="0.3"/><circle cx="{X+231.2}" cy="{Y+30.2}" r="1.2" fill="#3c3"/>')
    o.append(ssd_bay(X + 239, Y + 8.5, 97, 30, "CSF1200-SSD960 NVMe SSD 960GB"))
    o.append(svg_close())
    return "\n".join(o)

def rear():
    W, H = CW, CH
    o = [svg_open(W, H, "Cisco Secure Firewall 1230 - Rear (1RU)", hexdefs())]
    o.append(f'<rect x="0.3" y="0.3" width="{W-0.6}" height="{H-0.6}" fill="{SILV}" stroke="{LINE}" stroke-width="0.5"/>')
    o.append(rocker(13.6, 13, 9, 19.4)); o.append(c14(26.5, 11.5, 30.5, 23))
    o.append(label(41.7, 38.6, "AC INPUT 100-240V~ 50/60Hz", 1.3, "#444", "middle"))
    o.append(fan(265.7, 22.7, 17.5)); o.append(fan(376.5, 22.7, 17.5))
    o.append(f'<rect x="421" y="5" width="16.6" height="33" fill="#9a9a9a" stroke="#555" stroke-width="0.4"/>')
    for gy in (11.5, 21.5, 31.5):
        o.append(f'<circle cx="429.3" cy="{gy}" r="2.2" fill="#555" stroke="#333" stroke-width="0.4"/>')
    o.append(svg_close())
    return "\n".join(o)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    open(f"{out}/CSF1230_front.svg", "w").write(front())
    open(f"{out}/CSF1230_rear.svg", "w").write(rear())
