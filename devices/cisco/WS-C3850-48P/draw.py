#!/usr/bin/env python3
"""To-scale Front/Rear SVGs for Cisco Catalyst WS-C3850-48P (1U, units = mm).
Front: 482.6 x 44.45 incl. rack ears. Rear: chassis 444.5 x 43.9."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools"))
from drawlib import *  # noqa: F401,F403

SLV = "#8e9296"; BEZ = "#23262a"

def front():
    W, H = 482.6, 44.45
    ear = (W - 444.5) / 2
    o = [svg_open(W, H, "Cisco WS-C3850-48P - Front (1U)")]
    o.append(rack_ears(W, H, ear=ear, holes_y=[7, 37.4], fill=SLV))
    o.append(f'<rect x="{ear}" y="0.3" width="444.5" height="{H-0.6}" fill="{BEZ}" stroke="{LINE}" stroke-width="0.5"/>')
    # left control block: Mode button, LEDs, USB-A, mini-USB console
    x0 = ear + 4
    o.append(f'<circle cx="{x0+5}" cy="12" r="3.2" fill="#555" stroke="#999" stroke-width="0.4"/>')
    o.append(label(x0 + 5, 20.5, "MODE", 2, "#ccc", "middle"))
    names = ["SYST", "ACTV", "STAT", "DUPLX", "SPEED", "STACK", "PoE", "XPS"]
    for i, n in enumerate(names):
        cx = x0 + 15 + (i % 4) * 8; cy = 10 + (i // 4) * 9
        o.append(led(cx, cy, "#3c3" if i < 2 else "#444", 1.1)); o.append(label(cx, cy + 4, n, 1.6, "#ccc", "middle"))
    o.append(label(x0 + 10, 37.5, "Catalyst 3850", 2.6, "#e6e6e6", weight="bold"))
    # USB A + mini-B
    o.append(f'<rect x="{x0+47}" y="6" width="12" height="6" fill="#b5b5b5" stroke="#555" stroke-width="0.3"/><rect x="{x0+48}" y="7.4" width="10" height="2" fill="#111"/>')
    o.append(f'<rect x="{x0+48.5}" y="16" width="9" height="4.5" fill="#b5b5b5" stroke="#555" stroke-width="0.3"/><rect x="{x0+49.5}" y="17.3" width="7" height="1.6" fill="#111"/>')
    o.append(label(x0 + 53, 24, "USB", 1.6, "#ccc", "middle")); o.append(label(x0 + 53, 26.2, "CONSOLE", 1.4, "#ccc", "middle"))
    # 48 x RJ45: top row odd, bottom row even, groups of 4 columns
    px0, pitch, gap = ear + 66, 13.2, 2.0
    for c in range(24):
        x = px0 + c * pitch + (c // 4) * gap
        for r in range(2):
            y = 9 if r == 0 else 25
            o.append(rj45(x, y, 11.6, 10, leds=False))
            n = c * 2 + 1 + r
            o.append(led(x + 2, y - 2.2 if r == 0 else y + 12.2, "#3c3" if n < 5 else "#555", 0.7))
        if c % 4 == 0:
            o.append(label(x, 6, str(c*2+1), 1.8, "#ccc"))
    # network module: 4 x SFP (2x2) in C3850-NM-4-1G style
    mx = px0 + 24 * pitch + 5 * gap + 4
    mw = ear + 444.5 - 3 - mx
    o.append(f'<rect x="{mx}" y="4" width="{mw}" height="{H-8}" fill="#15171a" stroke="#666" stroke-width="0.5"/>')
    for k in range(4):
        sx = mx + 3 + (k % 2) * ((mw - 6) / 2); sy = 7 + (k // 2) * 17
        o.append(sfp(sx, sy, (mw - 8) / 2, 9.5)); o.append(led(sx + 1.5, sy + 12.2, "#555", 0.7))
        o.append(label(sx + (mw - 8) / 4, sy + 14.6, f"G{k+1}", 1.5, "#ccc", "middle"))
    o.append(svg_close())
    return "\n".join(o)

def rear():
    W, H = 444.5, 43.9
    o = [svg_open(W, H, "Cisco WS-C3850-48P - Rear (1U)")]
    o.append(f'<rect x="0.3" y="0.3" width="{W-0.6}" height="{H-0.6}" fill="#26292d" stroke="{LINE}" stroke-width="0.6"/>')
    # far-left connector area: ground lug, RJ45 console, MGMT, reset, StackPower x2, StackWise x2
    o.append(f'<circle cx="8" cy="12" r="2.2" fill="#b08d57" stroke="#555" stroke-width="0.3"/>')
    o.append(label(8, 20, "GND", 1.6, "#ccc", "middle"))
    o.append(rj45(16, 6, 11.6, 10)); o.append(label(21.8, 20, "CONSOLE", 1.6, "#ccc", "middle"))
    o.append(rj45(31, 6, 11.6, 10, leds=True)); o.append(label(36.8, 20, "MGMT", 1.6, "#ccc", "middle"))
    o.append(f'<circle cx="49" cy="10" r="1.2" fill="#111" stroke="#888" stroke-width="0.3"/>'); o.append(label(49, 15, "RESET", 1.5, "#ccc", "middle"))
    # StackPower (2) and StackWise (2): wide keyed connectors
    for i, (nm, w, col) in enumerate((("STACKPOWER", 15, "#111"), ("STACKWISE", 15, "#111"))):
        pass
    sx = 58
    for j in range(2):
        o.append(f'<rect x="{sx+j*18}" y="5" width="15" height="11" fill="#b5b5b5" stroke="#555" stroke-width="0.4"/><rect x="{sx+1.5+j*18}" y="6.5" width="12" height="8" fill="#0e0e0e"/>')
    o.append(label(sx + 16.5, 20, "STACKPOWER", 1.6, "#ccc", "middle"))
    sx2 = 100
    for j in range(2):
        o.append(f'<rect x="{sx2+j*21}" y="5" width="18" height="11" fill="#b5b5b5" stroke="#555" stroke-width="0.4"/><rect x="{sx2+1.5+j*21}" y="6.5" width="15" height="8" fill="#0e0e0e"/>')
    o.append(label(sx2 + 19.5, 20, "STACKWISE", 1.6, "#ccc", "middle"))
    # 3 fan modules
    for k in range(3):
        fx = 152 + k * 38
        o.append(f'<rect x="{fx}" y="3" width="35" height="{H-6}" fill="#1a1c1f" stroke="#555" stroke-width="0.4"/>')
        o.append(f'<circle cx="{fx+17.5}" cy="{H/2}" r="14" fill="#0a0a0a" stroke="#444" stroke-width="0.4"/>')
        for a in range(0, 360, 45):
            import math
            o.append(f'<line x1="{fx+17.5}" y1="{H/2}" x2="{fx+17.5+13*math.cos(math.radians(a)):.2f}" y2="{H/2+13*math.sin(math.radians(a)):.2f}" stroke="#333" stroke-width="0.6"/>')
        o.append(f'<circle cx="{fx+17.5}" cy="{H/2}" r="3" fill="#333"/>')
    # 2 PSU bays: PSU A populated (715 W), PSU B empty blank cover
    for k in range(2):
        px = 272 + k * 86
        o.append(f'<rect x="{px}" y="2" width="82" height="{H-4}" fill="#9a9ea2" stroke="#555" stroke-width="0.5"/>')
        if k == 0:
            o.append(f'<rect x="{px+4}" y="6" width="50" height="{H-12}" fill="url(#vent)"/>')
            o.append(f'<rect x="{px+58}" y="9" width="20" height="16" fill="#222" stroke="#666" stroke-width="0.4"/>')
            o.append(f'<rect x="{px+61}" y="12" width="14" height="10" fill="#0c0c0c"/>')
            o.append(led(px + 62, 29, "#3c3", 1)); o.append(led(px + 68, 29, "#3c3", 1))
            o.append(label(px + 63, 34, "AC OK", 1.5, "#222")); o.append(label(px + 70, 34, "PS OK", 1.5, "#222"))
            o.append(label(px + 29, H - 4, "PWR-C1-715WAC", 2, "#222", "middle"))
        else:
            o.append(label(px + 41, H/2 + 1, "PSU 2 (EMPTY)", 2.6, "#444", "middle"))
            o.append(screw(px + 6, H/2, 1.8)); o.append(screw(px + 76, H/2, 1.8))
    # defs for vent pattern
    o[0] = o[0].replace("<defs>", '<defs><pattern id="vent" width="4" height="3.5" patternUnits="userSpaceOnUse"><rect width="4" height="3.5" fill="#6a6e72"/><circle cx="1" cy="0.9" r="1.1" fill="#222"/><circle cx="3" cy="2.6" r="1.1" fill="#222"/></pattern>')
    o.append(svg_close())
    return "\n".join(o)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    open(f"{out}/WS-C3850-48P_front.svg", "w").write(front())
    open(f"{out}/WS-C3850-48P_rear.svg", "w").write(rear())
    print("ok")
