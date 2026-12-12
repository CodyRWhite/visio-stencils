#!/usr/bin/env python3
"""To-scale Front/Rear SVGs for Cisco Catalyst C8300-1N1S-4T2X (1RU, chassis 444.5 x 43.9 x 412.8 mm).
Front 482.6 x 44.45 incl. ears (mostly blank). Rear 444.5 x 43.9: PSUs, fan tray, SM/NIM/PIM slots, ports."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools"))
from drawlib import *  # noqa: F401,F403

BODY = "#2b2e33"; SLV = "#8e9296"; CW, CH = 444.5, 43.9

def front():
    W, H = 482.6, 44.45; ear = (W - CW) / 2
    o = [svg_open(W, H, "Cisco C8300-1N1S-4T2X - Front (1RU)")]
    o.append(rack_ears(W, H, ear=ear, holes_y=[7, 37.4], fill=SLV))
    o.append(f'<rect x="{ear}" y="0.3" width="{CW}" height="{H-0.6}" fill="{BODY}" stroke="{LINE}" stroke-width="0.5"/>')
    for i in range(28):
        o.append(f'<rect x="{ear+130+i*7}" y="8" width="3" height="28" rx="1.4" fill="#17191c"/>')
    o.append(label(ear + 10, 20, "Catalyst 8300", 4.2, "#d8d8d8", weight="bold"))
    o.append(label(ear + 10, 27, "C8300-1N1S-4T2X", 2.6, "#999"))
    o.append(svg_close()); return "\n".join(o)

def rear():
    o = [svg_open(CW, CH, "Cisco C8300-1N1S-4T2X - Rear (1RU)")]
    o.append(f'<rect x="0.3" y="0.3" width="{CW-0.6}" height="{CH-0.6}" fill="{BODY}" stroke="{LINE}" stroke-width="0.6"/>')
    # two AC PSU bays (left)
    for k in range(2):
        x = 4 + k * 52
        o.append(f'<rect x="{x}" y="3" width="49" height="{CH-6}" fill="#9a9ea2" stroke="#555" stroke-width="0.5"/>')
        o.append(f'<rect x="{x+3}" y="9" width="18" height="16" fill="#0c0c0c" stroke="#666" stroke-width="0.4"/><rect x="{x+6}" y="12" width="12" height="10" fill="#1b1b1b"/>')
        o.append(led(x + 26, 12, "#3c3", 1)); o.append(led(x + 32, 12, "#3c3", 1)); o.append(label(x + 29, 18, "IN OUT", 1.5, "#222", "middle"))
        o.append(f'<rect x="{x+38}" y="10" width="8" height="18" rx="1" fill="#555"/>')  # handle
        o.append(label(x + 24, CH - 5, f"PSU {k}", 2, "#222", "middle"))
    # fan tray
    o.append(f'<rect x="110" y="3" width="64" height="{CH-6}" fill="#1a1c1f" stroke="#555" stroke-width="0.4"/>')
    for i in range(9):
        o.append(f'<rect x="{116+i*6.5}" y="8" width="3" height="{CH-16}" rx="1.4" fill="#0a0a0a"/>')
    o.append(label(142, CH - 4, "FAN TRAY", 1.8, "#aaa", "middle"))
    # SM slot (blank), NIM slot (blank), PIM slot (blank)
    o.append(f'<rect x="180" y="3" width="64" height="{CH-6}" fill="#9a9ea2" stroke="#555" stroke-width="0.5"/>'); o.append(label(212, CH/2+1, "SM (blank)", 3.2, "#333", "middle", "bold")); o.append(screw(184, CH/2, 1.6)); o.append(screw(240, CH/2, 1.6))
    o.append(f'<rect x="250" y="3" width="64" height="{CH-6}" fill="#9a9ea2" stroke="#555" stroke-width="0.5"/>'); o.append(label(282, CH/2+1, "NIM (blank)", 3.2, "#333", "middle", "bold")); o.append(screw(254, CH/2, 1.6)); o.append(screw(310, CH/2, 1.6))
    o.append(f'<rect x="320" y="3" width="28" height="{CH-6}" fill="#9a9ea2" stroke="#555" stroke-width="0.5"/>'); o.append(label(334, CH/2+1, "PIM", 2.8, "#333", "middle", "bold"))
    # ports: USB, console, mgmt, 4x1G (2 RJ45 + 2 SFP), 2x10G SFP+
    x = 354
    o.append(f'<rect x="{x}" y="6" width="11" height="5.5" fill="#2a63c8" stroke="#124" stroke-width="0.3"/><rect x="{x+1}" y="7.2" width="9" height="1.8" fill="#111"/>'); o.append(label(x + 5.5, 16, "USB", 1.4, "#bbb", "middle"))
    o.append(rj45(x, 19, 11, 9)); o.append(label(x + 5.5, 32, "CON", 1.4, "#bbb", "middle"))
    o.append(rj45(x + 13, 6, 11, 9, leds=True)); o.append(label(x + 18.5, 19, "MGMT", 1.4, "#bbb", "middle"))
    o.append(label(x + 28, 40, "", 1))
    for i in range(2):
        o.append(rj45(x + 28 + i*12.5, 6, 11, 9, leds=True)); o.append(label(x + 33.5 + i*12.5, 19, f"{i}", 1.4, "#bbb", "middle"))
    for i in range(2):
        o.append(sfp(x + 28 + i*12.5, 22, 11, 8)); o.append(label(x + 33.5 + i*12.5, 33, f"{2+i}", 1.4, "#bbb", "middle"))
    o.append(label(x + 40, 38.5, "GE 0/0/0-3", 1.5, "#999", "middle"))
    for i in range(2):
        o.append(sfp(x + 58 + i*13, 14, 11, 8)); o.append(label(x + 63.5 + i*13, 27, f"TE{i}", 1.4, "#bbb", "middle"))
    o.append(label(x + 70, 38.5, "10GE SFP+", 1.5, "#999", "middle"))
    o.append(svg_close()); return "\n".join(o)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    open(f"{out}/C8300-1N1S-4T2X_front.svg", "w").write(front())
    open(f"{out}/C8300-1N1S-4T2X_rear.svg", "w").write(rear())
    print("ok")
