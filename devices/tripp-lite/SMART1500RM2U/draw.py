#!/usr/bin/env python3
"""Generate to-scale front/rear SVGs for Tripp Lite SMART1500RM2U (units = mm).
Front: 19in rack face 482.6 x 88.9 (2U incl. ears). Rear: chassis 439 x 88 (Eaton spec 88 x 439 x 342)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools"))
from drawlib import *  # noqa: F401,F403

NAME = "SMART1500RM2U"
CH = "#262626"

def outlet_515(x, y, w=29, h=28):
    cx = x + w / 2; sl = "#9a9a9a"
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1.5" fill="#0c0c0c" stroke="#555" stroke-width="0.4"/>'
            f'<rect x="{cx-5.6}" y="{y+7}" width="1.6" height="6" fill="{sl}"/><rect x="{cx+4}" y="{y+7}" width="1.6" height="6" fill="{sl}"/>'
            f'<path d="M{cx-1.9},{y+h-5} v-2.6 a1.9,1.9 0 0 1 3.8,0 v2.6 z" fill="{sl}"/>')

def db9(x, y, w=17, h=9):
    return (f'<path d="M{x},{y} h{w} l-1.6,{h} h{-(w-3.2)} z" fill="#b5b5b5" stroke="#555" stroke-width="0.4"/>'
            f'<path d="M{x+1.6},{y+1.5} h{w-3.2} l-1,{h-3} h{-(w-5.2)} z" fill="#111"/>')

def usb_b(x, y, w=10, h=9):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#b5b5b5" stroke="#555" stroke-width="0.4"/>'
            f'<rect x="{x+1.6}" y="{y+1.6}" width="{w-3.2}" height="{h-3.2}" fill="#111"/>')

def front():
    W, H = 482.6, 88.9
    ear = (W - 439) / 2
    d = ('<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b2a14"/><stop offset="1" stop-color="#14391f"/></linearGradient>')
    o = [svg_open(W, H, "Tripp Lite SMART1500RM2U - Front (2U)", d)]
    for x0 in (0, W - ear):
        o.append(f'<rect x="{x0}" y="3" width="{ear}" height="{H-6}" fill="{BLK}" stroke="{LINE}" stroke-width="0.5"/>')
        hx = x0 + ear / 2
        for hy in (12, 77):
            o.append(f'<rect x="{hx-3.5}" y="{hy-3}" width="7" height="6" rx="3" fill="#000"/>')
    o.append(f'<rect x="{ear}" y="2" width="439" height="{H-4}" fill="{CH}" stroke="{LINE}" stroke-width="0.6"/>')
    # slatted grille with vertical dividers
    gx0, gx1 = ear + 6, ear + 340
    o.append(f'<rect x="{gx0}" y="6" width="{gx1-gx0}" height="{H-12}" fill="#111"/>')
    n = 9; sh = (H - 16) / n
    for i in range(n):
        y = 8 + i * sh
        o.append(f'<rect x="{gx0+1}" y="{y:.2f}" width="{gx1-gx0-2}" height="{sh-2.4:.2f}" fill="#050505"/>')
    for i in range(1, 5):
        xx = gx0 + i * (gx1 - gx0) / 5
        o.append(f'<rect x="{xx-1.2:.2f}" y="6" width="2.4" height="{H-12}" fill="#2e2e2e"/>')
    # logo plate lower left
    o.append(f'<rect x="{gx0+4}" y="{H-33}" width="26" height="14" fill="#1c1c1c" stroke="#555" stroke-width="0.3"/>')
    o.append(label(gx0 + 17, H - 26, "EATON", 4, "#eee", "middle", "bold"))
    o.append(label(gx0 + 17, H - 22, "TRIPP LITE", 2.4, "#ccc", "middle"))
    # display module
    dx = gx1 + 8; dw = ear + 439 - 6 - dx
    o.append(f'<rect x="{dx}" y="6" width="{dw}" height="{H-12}" rx="2" fill="#151515" stroke="#444" stroke-width="0.5"/>')
    lx, ly, lw, lh = dx + 6, 12, dw - 12, 46
    o.append(f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="1.5" fill="url(#g)" stroke="#555" stroke-width="0.4"/>')
    o.append(label(lx + lw / 2, ly + 22, "120", 17, "#6ee07a", "middle", "bold"))
    for i in range(5):
        o.append(f'<rect x="{lx+5+i*((lw-10)/5)}" y="{ly+28}" width="{(lw-10)/5-1.6}" height="3.4" fill="#6ee07a"/>')
    o.append(label(lx + 3, ly + 8, "INPUT", 2, "#6ee07a")); o.append(label(lx + lw - 3, ly + 8, "OUTPUT", 2, "#6ee07a", "end"))
    o.append(label(lx + lw / 2, ly + 40, "▮ LOAD  ▮ BATT", 2.2, "#6ee07a", "middle"))
    # buttons: on/off symbol, MODE, ENTER
    for i, (cx, t) in enumerate(((lx + 6, "⏻"), (lx + lw / 2, "MODE"), (lx + lw - 6, "↵"))):
        o.append(f'<circle cx="{cx}" cy="{ly+lh+9}" r="3.4" fill="{MID}" stroke="#666" stroke-width="0.3"/>')
        o.append(label(cx, ly + lh + 10.3, t if i != 1 else "", 3, "#eee", "middle"))
    o.append(label(lx + lw / 2, ly + lh + 17.5, "MODE", 2, "#aaa", "middle"))
    o.append(svg_close())
    return "\n".join(o)

def rear():
    W, H = 439, 88
    o = [svg_open(W, H, "Tripp Lite SMART1500RM2U - Rear (2U)",
                  '<pattern id="v" width="5" height="5" patternUnits="userSpaceOnUse"><rect width="5" height="5" fill="#1c1c1c"/><circle cx="2.5" cy="2.5" r="1.5" fill="#000"/></pattern>')]
    o.append(f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" fill="{CH}" stroke="{LINE}" stroke-width="0.8"/>')
    # input breaker + cord + ground lug
    o.append(f'<circle cx="13" cy="14" r="5" fill="#0a0a0a" stroke="#666" stroke-width="0.5"/><circle cx="13" cy="14" r="2.8" fill="#222"/>')
    o.append(label(13, 6, "INPUT", 1.7, "#ddd", "middle")); o.append(label(13, 8, "BREAKER", 1.7, "#ddd", "middle"))
    o.append(f'<path d="M0,43 H20" stroke="#0a0a0a" stroke-width="9"/><circle cx="22" cy="43" r="5" fill="#0a0a0a" stroke="#444" stroke-width="0.4"/>')
    o.append(f'<circle cx="15" cy="66" r="4.2" fill="#2e8b3e" stroke="#9a9a9a" stroke-width="0.8"/>')
    o.append(label(15, 67.2, "⏚", 4.5, "#fff", "middle"))
    # outlets: 2 rows x 4. cols 1-2 unswitched, cols 3-4 switched (2 load banks)
    xs = (56, 98, 143, 185); ys = (10, 45)
    for x in xs:
        for y in ys:
            o.append(outlet_515(x, y))
    o.append(f'<path d="M{xs[0]+14},{ys[0]+29} v3 h{xs[1]-xs[0]} v-3" fill="none" stroke="#ddd" stroke-width="0.3"/>')
    o.append(label(xs[0] + 14 + (xs[1] - xs[0]) / 2, 44.6, "LOAD 3", 1.8, "#ddd", "middle"))
    o.append(label(xs[2] + 14.5, 42.4, "LOAD 2", 1.8, "#ddd", "middle"))
    o.append(label(xs[3] + 14.5, 42.4, "LOAD 1", 1.8, "#ddd", "middle"))
    o.append(label((xs[0] + xs[1] + 29) / 2, 79, "UNSWITCHED OUTLETS", 2, "#ddd", "middle"))
    o.append(label((xs[2] + xs[3] + 29) / 2, 79, "SWITCHED OUTLETS", 2, "#ddd", "middle"))
    # accessory slot + vents
    o.append(f'<rect x="260" y="10" width="80" height="28" fill="#080808" stroke="#555" stroke-width="0.4"/>')
    o.append(label(300, 44, "ACC. SLOT", 2, "#ddd", "middle"))
    o.append(f'<rect x="346" y="16" width="88" height="45" fill="url(#v)"/>')
    # EPO / USB / RS232
    o.append(f'<rect x="279" y="68" width="8" height="10" fill="#b5b5b5" stroke="#555" stroke-width="0.3"/><rect x="280.6" y="69.6" width="4.8" height="6" fill="#111"/>')
    o.append(label(283, 83, "EPO", 1.8, "#ddd", "middle"))
    o.append(usb_b(306, 68)); o.append(label(311, 83, "USB", 1.8, "#ddd", "middle"))
    o.append(db9(343, 68)); o.append(label(351.5, 83, "RS232", 1.8, "#ddd", "middle"))
    o.append(label(395, 72, "EATON", 4.5, "#eee", "middle", "bold"))
    o.append(label(395, 76, "TRIPP LITE", 2.2, "#ccc", "middle"))
    o.append(label(395, 80.5, "MODEL: SMART1500RM2U", 1.7, "#aaa", "middle"))
    o.append(svg_close())
    return "\n".join(o)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    open(f"{out}/{NAME}_front.svg", "w").write(front())
    open(f"{out}/{NAME}_rear.svg", "w").write(rear())
    print("ok")
