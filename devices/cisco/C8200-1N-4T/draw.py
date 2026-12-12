#!/usr/bin/env python3
"""To-scale Front/Rear SVGs for Cisco Catalyst C8200-1N-4T (1RU, chassis 438.1 x 43.9 x 299.7 mm).
Front 482.6 x 44.45 incl. ears (mostly blank face). Rear 438.1 x 43.9 carries all ports and slots."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools"))
from drawlib import *  # noqa: F401,F403

BODY = "#2b2e33"; SLV = "#8e9296"; CW, CH = 438.1, 43.9

def front():
    W, H = 482.6, 44.45; ear = (W - CW) / 2
    o = [svg_open(W, H, "Cisco C8200-1N-4T - Front (1RU)")]
    o.append(rack_ears(W, H, ear=ear, holes_y=[7, 37.4], fill=SLV))
    o.append(f'<rect x="{ear}" y="0.3" width="{CW}" height="{H-0.6}" fill="{BODY}" stroke="{LINE}" stroke-width="0.5"/>')
    for i in range(26):
        o.append(f'<rect x="{ear+130+i*7}" y="8" width="3" height="28" rx="1.4" fill="#17191c"/>')
    o.append(label(ear + 10, 20, "Catalyst 8200", 4.2, "#d8d8d8", weight="bold"))
    o.append(label(ear + 10, 27, "C8200-1N-4T", 2.6, "#999"))
    o.append(svg_close()); return "\n".join(o)

def rear():
    o = [svg_open(CW, CH, "Cisco C8200-1N-4T - Rear (1RU)")]
    o.append(f'<rect x="0.3" y="0.3" width="{CW-0.6}" height="{CH-0.6}" fill="{BODY}" stroke="{LINE}" stroke-width="0.6"/>')
    # left: fixed AC inlet + power switch
    o.append(f'<rect x="8" y="9" width="26" height="22" rx="1" fill="#0c0c0c" stroke="#777" stroke-width="0.4"/><rect x="12" y="13" width="18" height="14" fill="#1b1b1b" stroke="#555" stroke-width="0.3"/>')
    o.append(label(21, 37, "AC IN", 1.8, "#bbb", "middle"))
    o.append(f'<rect x="40" y="14" width="9" height="14" rx="1" fill="#111" stroke="#888" stroke-width="0.4"/><rect x="42" y="15.5" width="5" height="5.5" fill="#999"/>'); o.append(label(44.5, 33, "I/O", 1.8, "#bbb", "middle"))
    o.append(screw(56, 20, 1.6)); o.append(label(56, 26, "GND", 1.5, "#bbb", "middle"))
    # PIM slot (blank) and NIM slot (blank)
    o.append(f'<rect x="64" y="4" width="42" height="{CH-8}" fill="#9a9ea2" stroke="#555" stroke-width="0.5"/>'); o.append(label(85, CH/2+1, "PIM", 3, "#333", "middle", "bold")); o.append(screw(67, CH/2, 1.5)); o.append(screw(103, CH/2, 1.5))
    o.append(f'<rect x="112" y="4" width="120" height="{CH-8}" fill="#9a9ea2" stroke="#555" stroke-width="0.5"/>'); o.append(label(172, CH/2+1, "NIM (blank)", 3.6, "#333", "middle", "bold")); o.append(screw(116, CH/2, 1.8)); o.append(screw(228, CH/2, 1.8))
    # right: USB x2, console, mgmt, 4x 1GE (2 RJ45 + 2 SFP)
    x = 240
    for k in range(2):
        o.append(f'<rect x="{x+k*14}" y="8" width="12" height="6" fill="#2a63c8" stroke="#124" stroke-width="0.3"/><rect x="{x+1+k*14}" y="9.4" width="10" height="2" fill="#111"/>')
    o.append(label(x + 13, 19, "USB 0 / 1", 1.6, "#bbb", "middle"))
    o.append(rj45(x + 32, 8, 11.6, 10)); o.append(label(x + 37.8, 22, "CON", 1.6, "#bbb", "middle"))
    o.append(f'<rect x="{x+46}" y="9.5" width="8" height="4" fill="#b5b5b5" stroke="#555" stroke-width="0.3"/><rect x="{x+47}" y="10.5" width="6" height="1.6" fill="#111"/>'); o.append(label(x + 50, 18, "mUSB", 1.5, "#bbb", "middle"))
    o.append(rj45(x + 58, 8, 11.6, 10, leds=True)); o.append(label(x + 63.8, 22, "MGMT", 1.6, "#bbb", "middle"))
    px = 318
    for i in range(2):
        o.append(rj45(px + i * 14, 8, 11.6, 10, leds=True)); o.append(label(px + i * 14 + 5.8, 22, f"GE 0/0/{i}", 1.5, "#bbb", "middle"))
    for i in range(2):
        sx = px + 2 * 14 + 4 + i * 20
        o.append(sfp(sx, 8, 16, 9.5)); o.append(label(sx + 8, 22, f"GE 0/0/{2+i}", 1.5, "#bbb", "middle"))
    o.append(label(px + 40, 36, "4 x 1GE WAN (2 RJ45 + 2 SFP)", 1.8, "#999", "middle"))
    # fan vents bottom row
    o.append(svg_close()); return "\n".join(o)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    open(f"{out}/C8200-1N-4T_front.svg", "w").write(front())
    open(f"{out}/C8200-1N-4T_rear.svg", "w").write(rear())
    print("ok")
