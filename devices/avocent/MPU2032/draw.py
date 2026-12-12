#!/usr/bin/env python3
"""Generate to-scale front/rear SVGs for Avocent MergePoint Unity MPU2032 (units = mm).
Front: 19in rack face 482.6 x 44.45 (1U incl. ears). Rear: chassis 432 x 43.7 (17.00 x 1.72 in)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools"))
from drawlib import *  # noqa: F401,F403

NAME = "MPU2032"
PANEL = "#b9bcbf"

def c14(x, y, w=22, h=16):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1" fill="#111" stroke="#555" stroke-width="0.4"/>'
            f'<path d="M{x+2},{y+2} h{w-4} v{h*0.5} l-3,{h*0.35} h{-(w-10)} l-3,-{h*0.35} z" fill="#000" stroke="#444" stroke-width="0.3"/>'
            f'<rect x="{x+w/2-4}" y="{y+4}" width="1.4" height="4" fill="#999"/><rect x="{x+w/2+2.6}" y="{y+4}" width="1.4" height="4" fill="#999"/>')

def vga(x, y, w=17, h=8):
    return (f'<path d="M{x},{y} h{w} l-1.4,{h} h{-(w-2.8)} z" fill="#2b5fb4" stroke="#123" stroke-width="0.4"/>'
            f'<path d="M{x+1.5},{y+1.4} h{w-3} l-0.9,{h-2.8} h{-(w-4.2)} z" fill="#111"/>')

def usb_a(x, y, w=8.5, h=5.2):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#c0c0c0" stroke="#555" stroke-width="0.3"/>'
            f'<rect x="{x+1}" y="{y+1.6}" width="{w-2}" height="1.6" fill="#111"/>')

def front():
    W, H = 482.6, 44.45
    ear = (W - 432) / 2
    d = ('<linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#46494c"/><stop offset="1" stop-color="#2c2e30"/></linearGradient>'
         '<pattern id="vt" width="1.8" height="4" patternUnits="userSpaceOnUse"><rect width="1.8" height="4" fill="#1a1b1c"/><rect width="0.8" height="4" fill="#050505"/></pattern>')
    o = [svg_open(W, H, "Avocent MPU2032 - Front (1U)", d)]
    for x0 in (0, W - ear):
        o.append(f'<rect x="{x0}" y="0.5" width="{ear}" height="{H-1}" fill="{BLK}" stroke="{LINE}" stroke-width="0.5"/>')
        hx = x0 + (8 if x0 == 0 else ear - 8)
        for hy in (6.35, 38.1):
            o.append(f'<rect x="{hx-3.5}" y="{hy-3}" width="7" height="6" rx="3" fill="#000"/>')
    o.append(f'<rect x="{ear}" y="0.5" width="432" height="{H-1}" fill="url(#b)" stroke="{LINE}" stroke-width="0.6"/>')
    o.append(f'<rect x="{ear}" y="{H-3}" width="432" height="1.6" fill="#d9772b"/>')
    # logo + model
    o.append(label(ear + 12, 21, "VERTIV", 6, "#eee", weight="bold"))
    o.append(label(ear + 12, 28, "Avocent MPU2032", 3.4, "#ccc"))
    # vents
    o.append(f'<rect x="{ear+100}" y="9" width="80" height="{H-19}" rx="2" fill="url(#vt)" stroke="#111" stroke-width="0.4"/>')
    o.append(f'<rect x="{ear+252}" y="9" width="80" height="{H-19}" rx="2" fill="url(#vt)" stroke="#111" stroke-width="0.4"/>')
    # status LEDs + USB (centre)
    cx = ear + 216
    for dx, t, c in ((-24, "LINK 1", "#3c3"), (0, "PWR", "#3c3"), (24, "LINK 2", "#555")):
        o.append(led(cx + dx, 12, c, 1.1)); o.append(label(cx + dx, 17, t, 2.4, "#ddd", "middle"))
    o.append(usb_a(cx - 4.25, 22, 8.5, 5.2)); o.append(label(cx, 33, "USB", 2.4, "#ddd", "middle"))
    o.append(svg_close())
    return "\n".join(o)

def rear():
    W, H = 432, 43.7
    o = [svg_open(W, H, "Avocent MPU2032 - Rear (1U)")]
    o.append(f'<rect x="0.3" y="0.3" width="{W-0.6}" height="{H-0.6}" fill="{PANEL}" stroke="{LINE}" stroke-width="0.6"/>')
    o.append(f'<rect x="0.3" y="0.3" width="{W-0.6}" height="2" fill="#8d9093"/>')
    # PSU A / B inlets
    o.append(c14(4, 9)); o.append(label(15, 7, "100-240V~ 1.25A 50/60Hz", 1.7, "#222", "middle"))
    o.append(c14(W - 26, 9)); o.append(label(W - 15, 7, "100-240V~ 1.25A 50/60Hz", 1.7, "#222", "middle"))
    o.append(label(32.5, 12, "A", 2.2, "#222", "middle")); o.append(led(32.5, 15.5, "#3c3", 0.9))
    o.append(label(32.5, 21, "B", 2.2, "#222", "middle")); o.append(led(32.5, 24.5, "#3c3", 0.9))
    # LAN2 / LAN1
    o.append(rj45(40, 7, 13, 11.5, leds=True)); o.append(label(46.5, 6, "LAN 2", 1.9, "#222", "middle"))
    o.append(rj45(40, 21, 13, 11.5, leds=True)); o.append(label(46.5, 36, "LAN 1", 1.9, "#222", "middle"))
    # MODEM / PDU1 / SETUP / PDU2
    for (x, y, t) in ((60, 7, "MODEM"), (75, 7, "PDU 1"), (60, 21, "SETUP"), (75, 21, "PDU 2")):
        o.append(rj45(x, y, 13, 11.5))
        o.append(label(x + 6.5, 6 if y == 7 else 36, t, 1.9, "#222", "middle"))
    # ACI-type single RJ45 (to be confirmed)
    o.append(rj45(100, 14, 13, 11.5)); o.append(label(106.5, 29.5, "ACI", 1.9, "#222", "middle"))
    # local VGA + 4x USB
    o.append(vga(122, 7)); o.append(label(130.5, 6, "VGA", 1.9, "#222", "middle"))
    for r in range(2):
        for c in range(2):
            o.append(usb_a(121 + c * 10, 19 + r * 7))
    # 32 target ports (2 groups of 8 columns x 2 rows)
    starts = (154, 276)
    n = 0
    for g, x0 in enumerate(starts):
        for c in range(8):
            x = x0 + c * 14.3
            top = g * 16 + c * 2 + 1; bot = top + 1
            o.append(rj45(x, 10, 12.5, 11.5)); o.append(rj45(x, 23, 12.5, 11.5))
            o.append(label(x + 6.25, 8.4, top, 2.2, "#222", "middle")); o.append(label(x + 6.25, 38.5, bot, 2.2, "#222", "middle"))
    o.append(label(W / 2, 42, "To remove power completely, both AC line cords must be disconnected", 1.5, "#333", "middle"))
    o.append(svg_close())
    return "\n".join(o)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    open(f"{out}/{NAME}_front.svg", "w").write(front())
    open(f"{out}/{NAME}_rear.svg", "w").write(rear())
    print("ok")
