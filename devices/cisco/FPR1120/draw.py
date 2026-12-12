#!/usr/bin/env python3
"""Cisco Firepower 1120 (FPR1120-NGFW-K9) - Front + Rear SVGs (mm).
Chassis 43.7 H x 436.9 W x 268.7 D; front panel has no connectors, all I/O is on the rear."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from _lib_fpr import *

def front():
    W, H, CW, CH = 482.6, 44.45, 436.9, 43.7
    ear = (W - CW) / 2
    y0 = (H - CH) / 2
    o = [svg_open(W, H, "Cisco Firepower 1120 - Front (1RU, rack brackets attached)", hexdefs())]
    o.append(rack_ears(W, H, ear=ear, fill=SILD))
    o.append(f'<rect x="{ear}" y="{y0}" width="{CW}" height="{CH}" fill="{SILV}" stroke="{LINE}" stroke-width="0.5"/>')
    o.append(label(ear + 14, y0 + 28, "cisco", 6, "#444", weight="bold"))
    o.append(vent(ear + 152, y0 + 19, 78, 22))
    o.append(label(ear + CW - 7, y0 + 10, "Firepower 1000 Series", 2.6, "#555", "end"))
    o.append(svg_close())
    return "\n".join(o)

def rear():
    W, H = 436.9, 43.7
    o = [svg_open(W, H, "Cisco Firepower 1120 - Rear (1RU, I/O side)", hexdefs())]
    o.append(f'<rect x="0.3" y="0.3" width="{W-0.6}" height="{H-0.6}" fill="{SILV}" stroke="{LINE}" stroke-width="0.5"/>')
    # power: ground symbol, rocker, C14
    o.append(f'<circle cx="8.6" cy="17" r="2.2" fill="none" stroke="#555" stroke-width="0.4"/><line x1="6.8" y1="17" x2="10.4" y2="17" stroke="#555" stroke-width="0.4"/><line x1="8.6" y1="15.2" x2="8.6" y2="18.8" stroke="#555" stroke-width="0.4"/>')
    o.append(rocker(18, 7, 14, 22)); o.append(c14(38, 7, 27, 22))
    o.append(vent(2, 33, 30, 8)); o.append(vent(68, 6, 12, 24)); o.append(vent(100, 8, 14, 24))
    # USB-A (vertical), mini-USB console, mgmt + RJ45 console
    o.append(usb_a_vert(118.5, 21, 7.5, 14)); o.append(label(122.2, 19.6, "USB", 1.6, "#333", "middle"))
    o.append(f'<path d="M129,33 h8 l-0.8,3.4 h-6.4 z" fill="#b5b5b5" stroke="#555" stroke-width="0.3"/><rect x="130.6" y="33.9" width="4.8" height="1.5" fill="{PORT}"/>')
    o.append(label(133, 31.8, "CONSOLE", 1.4, "#333", "middle"))
    o.append(rj45(140, 9, 19, 11.5, leds=True)); o.append(label(149.5, 7.6, "MGMT", 1.7, "#333", "middle"))
    o.append(rj45(140, 24, 19, 11.5)); o.append(label(149.5, 39.6, "CONSOLE", 1.5, "#333", "middle"))
    # 8x RJ45 (2 rows x 4)
    n = 1
    for r in range(2):
        for c in range(4):
            x = 162 + c * 15.1; y = 9.5 + r * 13
            o.append(rj45(x, y, 14.2, 12, leds=True))
    for c in range(4):
        o.append(label(162 + c * 15.1 + 7.1, 6.8, 1 + c * 2, 1.5, "#333", "middle"))
        o.append(label(162 + c * 15.1 + 7.1, 39.8, 2 + c * 2, 1.5, "#333", "middle"))
    # 4x SFP (9-12), 2x2
    for i in range(4):
        col, row = i % 2, i // 2
        x = 270 + col * 16; y = 9.5 + row * 13
        o.append(sfp_cage(x, y, 15, 12)); o.append(label(x + 7.5, 6.8 if row == 0 else 39.8, 9 + i, 1.5, "#333", "middle"))
    # status LEDs, reset, SSD LED, SSD bay
    o.append(leds_row(237, 37, 3, 9.5)); o.append(label(246.5, 41.5, "STATUS", 1.3, "#333", "middle"))
    o.append(f'<circle cx="317" cy="32" r="1.1" fill="#222"/>'); o.append(label(317, 35.8, "RESET", 1.3, "#333", "middle"))
    o.append(led(332, 32, "#3c3", 0.8)); o.append(label(332, 35.8, "SSD", 1.3, "#333", "middle"))
    o.append(ssd_bay(340, 24, 87, 15, "SSD"))
    o.append(vent(334, 6, 94, 14))
    o.append(svg_close())
    return "\n".join(o)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    open(f"{out}/FPR1120_front.svg", "w").write(front())
    open(f"{out}/FPR1120_rear.svg", "w").write(rear())
