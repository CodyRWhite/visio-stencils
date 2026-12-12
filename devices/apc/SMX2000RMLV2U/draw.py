#!/usr/bin/env python3
"""Generate to-scale front/rear SVGs for APC Smart-UPS X SMX2000RMLV2U (units = mm).
Front: 19in rack face 482.6 x 88.9 (2U incl. ears). Rear: chassis 432 x 85."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools"))
from drawlib import *  # noqa: F401,F403

NAME = "SMX2000RMLV2U"

def black_outlet(x, y, w, h, t=False):
    """Black NEMA 5-15R (t=False) / 5-20R (t=True) face, x,y top-left."""
    cx = x + w / 2
    s = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1.5" fill="#0c0c0c" stroke="#555" stroke-width="0.4"/>')
    sl = "#9a9a9a"
    s += f'<rect x="{cx-5.4}" y="{y+h*0.28}" width="1.5" height="5.6" fill="{sl}"/>'           # hot
    s += f'<rect x="{cx+3.9}" y="{y+h*0.28}" width="1.5" height="5.6" fill="{sl}"/>'           # neutral
    if t:
        s += f'<rect x="{cx+1.6}" y="{y+h*0.28+2}" width="2.4" height="1.5" fill="{sl}"/>'      # T slot
    s += f'<path d="M{cx-1.8},{y+h-4} v-2.4 a1.8,1.8 0 0 1 3.6,0 v2.4 z" fill="{sl}"/>'        # ground
    return s

def vtext(x, y, t, size=2.2, fill="#222", weight="normal"):
    return (f'<text transform="translate({x},{y}) rotate(-90)" font-family="Arial,Helvetica,sans-serif" '
            f'font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="middle">{t}</text>')

# ---------------- FRONT ----------------
def front():
    W, H = 482.6, 88.9
    ear = (W - 432) / 2
    mesh = ('<pattern id="mesh" width="2.2" height="2.2" patternUnits="userSpaceOnUse">'
            f'<rect width="2.2" height="2.2" fill="{DARK}"/><rect x="0.35" y="0.35" width="1.5" height="1.5" rx="0.3" fill="#080808"/></pattern>'
            '<linearGradient id="lcd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#17202b"/><stop offset="1" stop-color="#0c1219"/></linearGradient>')
    o = [svg_open(W, H, "APC SMX2000RMLV2U - Front (2U)", mesh)]
    for x0 in (0, W - ear):
        o.append(f'<rect x="{x0}" y="0.5" width="{ear}" height="{H-1}" fill="{BLK}" stroke="{LINE}" stroke-width="0.5"/>')
        hx = x0 + (8 if x0 == 0 else ear - 8)
        for hy in (7.5, 22, 66.9, 81.4):
            o.append(f'<rect x="{hx-3.5}" y="{hy-3}" width="7" height="6" rx="3" fill="#000"/>')
    o.append(f'<rect x="{ear}" y="0.5" width="432" height="{H-1}" fill="{DARK}" stroke="{LINE}" stroke-width="0.6"/>')
    # perforated bezel
    bx, by, bw, bh = ear + 5, 6, 306, H - 12
    o.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="3" fill="{BLK}" stroke="#555" stroke-width="0.6"/>')
    o.append(f'<rect x="{bx+4}" y="{by+4}" width="{bw-8}" height="{bh-8}" rx="2" fill="url(#mesh)"/>')
    o.append(label(bx + 14, H / 2 + 4, "APC", size=11, fill="#e6e6e6", weight="bold"))
    # display module
    dx = bx + bw + 6; dy = 5; dw = ear + 432 - 5 - dx; dh = H - 10
    o.append(f'<rect x="{dx}" y="{dy}" width="{dw}" height="{dh}" rx="3" fill="#111" stroke="#555" stroke-width="0.6"/>')
    cx = dx + dw / 2
    o.append(f'<rect x="{cx-7}" y="{dy+3}" width="14" height="5" rx="1.5" fill="{MID}"/>')
    o.append(f'<circle cx="{cx}" cy="{dy+5.5}" r="1.4" fill="none" stroke="#eee" stroke-width="0.5"/>')
    # status icon strip (online, on battery, replace battery, overload)
    for i, c in enumerate(("#3c3", "#555", "#555", "#555")):
        o.append(led(dx + 12 + i * ((dw - 24) / 3), dy + 13, c, 1.0))
    lx, ly, lw, lh = dx + 7, dy + 17, dw - 14, 28
    o.append(f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="1" fill="url(#lcd)" stroke="#666" stroke-width="0.4"/>')
    o.append(label(lx + lw / 2, ly + 17, "Smart-UPS X 2000", 4.2, "#9fd0f0", "middle"))
    for i, t in enumerate(("Esc", "▲", "↵", "▼")):
        bxx = lx + (i % 2) * (lw / 2 + 1)
        byy = ly + lh + 4 + (i // 2) * 8
        o.append(f'<rect x="{bxx}" y="{byy}" width="{lw/2-1}" height="6.4" rx="1.5" fill="{MID}" stroke="#555" stroke-width="0.3"/>')
        o.append(label(bxx + (lw / 2 - 1) / 2, byy + 4.6, t, 3, "#eee", "middle"))
    o.append(svg_close())
    return "\n".join(o)

# ---------------- REAR ----------------
def rear():
    W, H = 432, 85
    vent = ('<pattern id="slot" width="8" height="6" patternUnits="userSpaceOnUse">'
            f'<rect width="8" height="6" fill="{BLK}"/><rect x="0.5" y="2" width="6" height="2" rx="1" fill="#000"/></pattern>')
    o = [svg_open(W, H, "APC SMX2000RMLV2U - Rear (2U)", vent)]
    o.append(f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" fill="{BLK}" stroke="{LINE}" stroke-width="0.8"/>')
    # vent field
    o.append(f'<rect x="4" y="4" width="248" height="77" fill="url(#slot)"/>')
    # SmartSlot (top left)
    o.append(f'<rect x="8" y="4.5" width="117" height="35" fill="{DARK}" stroke="#777" stroke-width="0.6"/>')
    o.append(label(66, 24, "SmartSlot", 3.4, "#aaa", "middle"))
    o.append(screw(13, 22)); o.append(screw(120, 22))
    # comms row: USB-B, serial RJ45, EPO terminal, 120VDC connector
    o.append(f'<rect x="14" y="58" width="20" height="14" fill="{DARK}"/>')
    o.append(f'<rect x="17" y="60" width="14" height="9" fill="#b5b5b5" stroke="#555" stroke-width="0.3"/><rect x="19" y="62" width="10" height="5" fill="#111"/>')
    o.append(label(24, 76.5, "USB", 2.2, anchor="middle"))
    o.append(rj45(36, 59.5, 13, 10.5)); o.append(label(42.5, 76.5, "SERIAL", 2.2, anchor="middle"))
    o.append(f'<rect x="53" y="59.5" width="16" height="10" fill="#2e8b3e" stroke="#124" stroke-width="0.3"/>')
    for i in range(4):
        o.append(f'<rect x="{54.8+i*3.7}" y="61.5" width="2.4" height="4" fill="#0e3b17"/>')
    o.append(label(61, 76.5, "EPO", 2.2, anchor="middle"))
    o.append(f'<rect x="73" y="58" width="42" height="18" rx="1" fill="#101010" stroke="#777" stroke-width="0.5"/>')
    o.append(f'<rect x="78" y="62" width="32" height="10" rx="1" fill="#1c1c1c" stroke="#666" stroke-width="0.4"/>')
    for k in range(3):
        o.append(f'<rect x="{81+k*10}" y="64" width="7" height="6" fill="#303030"/>')
    o.append(label(94, 56, "120VDC  SEE MANUAL", 2.4, "#ddd", "middle"))
    o.append(label(135, 66, "FOR BATTERY REPLACEMENT", 1.7, "#aaa"))
    o.append(label(135, 68.5, "REMOVE FRONT BEZEL", 1.7, "#aaa"))
    o.append(label(135, 79, "CAUTION  SEE TOP LABEL FOR SAFETY AND POWER RATING INFORMATION", 1.8, "#bbb"))
    # AC input cord with bracket plate
    o.append(f'<path d="M158,4 h66 v46 h-66 z" fill="{SIL}" stroke="#777" stroke-width="0.5"/>')
    o.append(f'<path d="M158,4 h12 v8 h-12 z M212,4 h12 v8 h-12 z" fill="{BLK}"/>')
    o.append(screw(166, 8, 1.6)); o.append(screw(216, 8, 1.6)); o.append(screw(166, 46, 1.6)); o.append(screw(216, 46, 1.6))
    o.append(f'<path d="M191,24 C191,55 200,70 225,85" stroke="#111" stroke-width="10" fill="none"/>')
    o.append(f'<circle cx="191" cy="24" r="8.5" fill="#111" stroke="#333" stroke-width="0.6"/>')
    o.append(label(191, 48.5, "AC IN  NEMA 5-20P", 1.8, "#333", "middle"))
    # output panel (silver)
    px, py, pw, ph = 259, 3, 168, 79
    o.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="1.5" fill="{SIL}" stroke="#777" stroke-width="0.6"/>')
    o.append(screw(px + 4, py + 4, 1.8)); o.append(screw(px + 4, py + ph - 4, 1.8))
    o.append(screw(px + 61, py + 4, 1.8)); o.append(screw(px + 61, py + ph - 4, 1.8))
    o.append(screw(px + pw - 4, py + 4, 1.8)); o.append(screw(px + pw - 4, py + ph - 4, 1.8))
    # Group 3: L5-20R twist-lock
    gx, gy = px + 27, py + 38
    o.append(f'<circle cx="{gx}" cy="{gy}" r="17.5" fill="#1a1a1a" stroke="#666" stroke-width="0.5"/>')
    o.append(f'<circle cx="{gx}" cy="{gy}" r="14" fill="#0c0c0c" stroke="#555" stroke-width="0.4"/>')
    o.append(f'<circle cx="{gx}" cy="{gy}" r="9" fill="none" stroke="#777" stroke-width="0.4"/>')
    import math
    for a in (100, 220, 340):
        a0, a1 = math.radians(a - 14), math.radians(a + 14)
        o.append(f'<path d="M{gx+9*math.cos(a0):.2f},{gy+9*math.sin(a0):.2f} A9,9 0 0 1 {gx+9*math.cos(a1):.2f},{gy+9*math.sin(a1):.2f}" stroke="#aaa" stroke-width="1.6" fill="none"/>')
    o.append(vtext(px + 7.5, gy + 4, "GROUP 3", 2.2, "#222", "bold"))
    # overload protector button
    o.append(f'<circle cx="{px+59}" cy="{py+22}" r="3.6" fill="#222" stroke="#666" stroke-width="0.4"/><circle cx="{px+59}" cy="{py+22}" r="2" fill="#444"/>')
    o.append(label(px + 59, py + 29.5, "OVERLOAD", 1.5, "#333", "middle")); o.append(label(px + 59, py + 31.5, "PROTECTOR", 1.5, "#333", "middle"))
    # outlet block: Group 1 (3x 5-15R) top, Group 2 (3x 5-20R) bottom
    bx0 = px + 69; bw = pw - 69 - 8
    o.append(f'<rect x="{bx0}" y="{py+7}" width="{bw}" height="{(ph-14)/2-1.5}" fill="#101010" stroke="#555" stroke-width="0.4"/>')
    o.append(f'<rect x="{bx0}" y="{py+7+(ph-14)/2+1.5}" width="{bw}" height="{(ph-14)/2-1.5}" fill="#101010" stroke="#555" stroke-width="0.4"/>')
    o.append(vtext(bx0 + 3.4, py + 7 + 12, "GROUP 1", 2.0, "#eee", "bold"))
    o.append(vtext(bx0 + 3.4, py + 7 + (ph - 14) / 2 + 1.5 + 12, "GROUP 2", 2.0, "#eee", "bold"))
    for k in range(3):
        ox = bx0 + 9 + k * 29
        o.append(black_outlet(ox, py + 11, 24, 28, t=False))
        o.append(black_outlet(ox, py + 7 + (ph - 14) / 2 + 5.5, 24, 28, t=True))
    o.append(label(px + pw - 3, py + 45, "OUTPUT", 1.6, "#333", "middle"))
    # chassis ground
    o.append(f'<circle cx="{W-4}" cy="42" r="2.2" fill="#9a9a9a" stroke="#555" stroke-width="0.4"/>')
    o.append(svg_close())
    return "\n".join(o)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    open(f"{out}/{NAME}_front.svg", "w").write(front())
    open(f"{out}/{NAME}_rear.svg", "w").write(rear())
    print("ok")
