"""Shared drawing code for Cisco Business 350 (CBS350) non-PoE switches. Units = mm."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools"))
from drawlib import *  # noqa: F401,F403

BODY = "#dcdedf"; BODYD = "#c4c7c9"; EDGE = "#7d8183"

def _left_cluster(x, H, wide=True):
    s = label(x + 1, 7, "cisco", 4.2, "#444", weight="bold")
    s += label(x + 1, 10.4, "CBS350", 1.7, "#666")
    s += led(x + 3, 17, "#3c3", 1.0) + label(x + 6, 17.7, "SYS", 1.5, "#444")
    s += f'<circle cx="{x+16}" cy="17" r="0.9" fill="#222"/>' + label(x + 18.5, 17.7, "RESET", 1.5, "#444")
    # mini USB console
    s += f'<path d="M{x+1.5},{23.5} h7 l-0.8,3.4 h-5.4 z" fill="#b5b5b5" stroke="#555" stroke-width="0.3"/><rect x="{x+3}" y="{24.3}" width="4" height="1.5" fill="#111"/>'
    s += label(x + 10.5, 26.2, "CONSOLE", 1.4, "#444")
    # USB-A
    s += f'<rect x="{x+1.5}" y="31" width="13" height="6.2" fill="#b5b5b5" stroke="#555" stroke-width="0.3"/><rect x="{x+2.5}" y="32.3" width="11" height="1.8" fill="#222"/>'
    s += label(x + 16.5, 35.6, "USB", 1.4, "#444")
    return s

def _jack_block(x0, ncols, pitch, first, y_top=7.5, h=13.2, w=11.8):
    s = ""
    for c in range(ncols):
        x = x0 + c * pitch
        for r in range(2):
            n = first + c * 2 + r
            y = y_top + r * (h + 3.2)
            s += rj45(x, y, w, h, leds=True)
            s += label(x + w / 2, (y - 1.2) if r == 0 else (y + h + 2.2), n, 1.6, "#444", "middle")
    return s

def front_rack(model, nports, sfp_rows):
    W, H, ch = 482.6, 44.45, 445.0
    ear = (W - ch) / 2
    o = [svg_open(W, H, f"Cisco {model} - Front (1RU)")]
    o.append(rack_ears(W, H, ear=ear, fill=BODYD))
    o.append(f'<rect x="{ear}" y="0.3" width="{ch}" height="{H-0.6}" fill="{BODY}" stroke="{EDGE}" stroke-width="0.5"/>')
    o.append(_left_cluster(ear + 2, H))
    pitch, gap = 12.7, 5.0
    blocks = nports // 12
    x = ear + 46; n = 1
    for b in range(blocks):
        o.append(_jack_block(x, 6, pitch, n)); n += 12
        x += 6 * pitch + gap
    # SFP uplinks 25/49..: 1x4 row (24-port) or 2x2 block (48-port)
    sfp_first = nports + 1
    x += 3
    if sfp_rows == 1:
        for i in range(4):
            sx = x + i * 16
            o.append(sfp(sx, 21.5, 13.6, 8.6)); o.append(label(sx + 6.8, 34, sfp_first + i, 1.6, "#444", "middle"))
            o.append(led(sx + 3, 18.5, "#3c3", 0.6)); o.append(led(sx + 10, 18.5, "#3c3", 0.6))
    else:
        for i in range(4):
            col, row = i // 2, i % 2
            sx = x + col * 16; sy = 8.5 + row * 17
            o.append(sfp(sx, sy, 13.6, 8.6)); o.append(label(sx + 6.8, sy + 12.2, sfp_first + i, 1.6, "#444", "middle"))
    o.append(svg_close())
    return "\n".join(o)

def rear_rack(model, nports):
    W, H = 445.0, 44.0
    o = [svg_open(W, H, f"Cisco {model} - Rear (1RU)")]
    o.append(f'<rect x="0.3" y="0.3" width="{W-0.6}" height="{H-0.6}" fill="{BODYD}" stroke="{EDGE}" stroke-width="0.5"/>')
    # RJ45 console (left)
    o.append(rj45(30, 15, 11.8, 10.5)); o.append(label(35.9, 30, "CONSOLE", 1.7, "#333", "middle"))
    # Kensington slot
    o.append(f'<rect x="75" y="19" width="7" height="3.2" rx="1.6" fill="#222"/>'); o.append(label(78.5, 26, "LOCK", 1.5, "#333", "middle"))
    # vents
    if nports == 48:   # single fan
        o.append(f'<circle cx="300" cy="22" r="14" fill="#2a2a2a" stroke="#666" stroke-width="0.4"/><circle cx="300" cy="22" r="12" fill="url(#hex)"/><circle cx="300" cy="22" r="3.4" fill="#555"/>')
    else:               # fanless: slotted vents
        for i in range(14):
            o.append(f'<rect x="{200+i*6}" y="8" width="2.6" height="28" rx="1.3" fill="#3c3c3c"/>')
    # ground screw + AC inlet (C14)
    o.append(screw(350, 36, 2.0)); o.append(label(350, 31.5, "GND", 1.4, "#333", "middle"))
    ix, iy = 372, 10
    o.append(f'<rect x="{ix}" y="{iy}" width="26" height="22" fill="#1a1a1a" stroke="#555" stroke-width="0.4"/>')
    o.append(f'<path d="M{ix+3},{iy+4} h20 v9 l-4,5 h-12 l-4,-5 z" fill="#050505" stroke="#666" stroke-width="0.3"/>')
    o.append(f'<rect x="{ix+4}" y="{iy+6}" width="3" height="4" fill="#aaa"/><rect x="{ix+19}" y="{iy+6}" width="3" height="4" fill="#aaa"/><rect x="{ix+11.5}" y="{iy+13}" width="3" height="3" fill="#aaa"/>')
    o.append(label(ix + 13, iy + 26.5, "100-240V~ 50/60Hz", 1.5, "#333", "middle"))
    for sx in (6, 439):
        o.append(screw(sx, 22, 1.6))
    o.append(svg_close())
    return "\n".join(o).replace("<defs></defs>", "").replace(f"<title>Cisco {model} - Rear (1RU)</title>", f"<title>Cisco {model} - Rear (1RU)</title><defs>{hexmesh_pattern('hex', 2.2)}</defs>", 1)

def desktop_front():
    W, H = 268.0, 44.0
    o = [svg_open(W, H, "Cisco CBS350-8T-E-2G - Front (desktop)")]
    o.append(f'<rect x="0.3" y="0.3" width="{W-0.6}" height="{H-0.6}" rx="2" fill="{BODY}" stroke="{EDGE}" stroke-width="0.5"/>')
    o.append(_left_cluster(4, H))
    x0, pitch = 40, 12.7
    for i in range(8):
        x = x0 + i * pitch
        o.append(rj45(x, 15, 11.8, 13.2, leds=True)); o.append(label(x + 5.9, 13.4, i + 1, 1.6, "#444", "middle"))
    # combo 9,10: RJ45 above SFP
    cx = x0 + 8 * pitch + 5
    for i in range(2):
        x = cx + i * 16
        o.append(rj45(x, 8.5, 11.8, 12.2, leds=True)); o.append(sfp(x - 0.9, 23.2, 13.6, 8.6))
        o.append(label(x + 5.9, 6.6, 9 + i, 1.6, "#444", "middle")); o.append(label(x + 5.9, 35.2, "COMBO", 1.3, "#444", "middle"))
    o.append(svg_close())
    return "\n".join(o)

def desktop_rear():
    W, H = 268.0, 44.0
    o = [svg_open(W, H, "Cisco CBS350-8T-E-2G - Rear (desktop)", hexmesh_pattern("hex", 2.2))]
    o.append(f'<rect x="0.3" y="0.3" width="{W-0.6}" height="{H-0.6}" rx="2" fill="{BODYD}" stroke="{EDGE}" stroke-width="0.5"/>')
    o.append(rj45(22, 16, 11.8, 10.5)); o.append(label(27.9, 31, "CONSOLE", 1.7, "#333", "middle"))
    o.append(f'<rect x="60" y="19" width="7" height="3.2" rx="1.6" fill="#222"/>'); o.append(label(63.5, 26, "LOCK", 1.5, "#333", "middle"))
    for i in range(10):
        o.append(f'<rect x="{110+i*6}" y="10" width="2.6" height="24" rx="1.3" fill="#3c3c3c"/>')
    o.append(screw(200, 36, 2.0)); o.append(label(200, 31.5, "GND", 1.4, "#333", "middle"))
    # external adapter DC jack
    o.append(f'<circle cx="235" cy="22" r="5.2" fill="#1a1a1a" stroke="#555" stroke-width="0.4"/><circle cx="235" cy="22" r="1.6" fill="#888"/>')
    o.append(label(235, 32, "DC IN", 1.7, "#333", "middle"))
    o.append(svg_close())
    return "\n".join(o)
