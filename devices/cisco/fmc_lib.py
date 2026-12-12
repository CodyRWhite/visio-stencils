"""Shared drawing code for Cisco Secure Firewall Management Center 1600/2600 (UCS C220-class 1RU, 10x SFF chassis)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools"))
from drawlib import *  # noqa: F401,F403

SILV = "#c3c6c8"; SILD = "#a5a9ab"; TRAY = "#262626"

def _hdr(W, H, title):
    return [svg_open(W, H, title, hexmesh_pattern("hex", 2.2) +
            '<pattern id="perf" width="3" height="3" patternUnits="userSpaceOnUse">'
            f'<rect width="3" height="3" fill="{SILV}"/><circle cx="1.5" cy="1.5" r="0.8" fill="#4a4a4a"/></pattern>')]

def front(model, populated):
    """populated: set of (col,row) bay positions that hold a drive. 5 cols x 2 rows; bezel removed."""
    W, H = 482.6, 44.45
    ear = (W - 430) / 2
    o = _hdr(W, H, f"Cisco FMC {model} - Front (1RU, bezel removed)")
    o.append(rack_ears(W, H, ear=ear, fill=SILV))
    cx0 = ear
    o.append(f'<rect x="{cx0}" y="0.3" width="430" height="{H-0.6}" fill="{SILV}" stroke="{LINE}" stroke-width="0.5"/>')
    # perforated top strip (fan intake)
    o.append(f'<rect x="{cx0+3.5}" y="1.4" width="402" height="2.2" fill="url(#perf)"/>')
    bx0, bw, by0 = cx0 + 3.8, 80.2, 4.6
    bh = 17.2
    for c in range(5):
        for r in range(2):
            x = bx0 + c * bw; y = by0 + r * (bh + 1.2)
            o.append(f'<rect x="{x+0.6}" y="{y}" width="{bw-1.2}" height="{bh}" fill="#0c0c0c" stroke="#555" stroke-width="0.3"/>')
            if (c, r) in populated:
                tx, tw = x + 1.6, bw - 3.2
                o.append(f'<rect x="{tx}" y="{y+1}" width="{tw}" height="{bh-2}" rx="0.8" fill="{TRAY}" stroke="#666" stroke-width="0.3"/>')
                o.append(f'<rect x="{tx+2}" y="{y+2.6}" width="{tw*0.46}" height="{bh-5.2}" rx="0.5" fill="#3b3b3b" stroke="#777" stroke-width="0.25"/>')
                o.append(f'<rect x="{tx+tw*0.52}" y="{y+2.6}" width="{tw*0.12}" height="{bh-5.2}" rx="0.5" fill="#6d6d6d"/>')
                o.append(f'<rect x="{tx+tw*0.68}" y="{y+2.6}" width="{tw*0.18}" height="{bh-5.2}" fill="url(#perf)" opacity="0.5"/>')
                o.append(led(tx + tw - 4.4, y + bh/2 - 2.2, "#f5a623", 0.7)); o.append(led(tx + tw - 4.4, y + bh/2 + 2.2, "#3c3", 0.7))
            else:
                o.append(f'<rect x="{x+1.6}" y="{y+1}" width="{bw-3.2}" height="{bh-2}" rx="0.8" fill="#1d1d1d" stroke="#444" stroke-width="0.3"/>')
                o.append(f'<rect x="{x+bw*0.3}" y="{y+bh/2-1.2}" width="{bw*0.4}" height="2.4" rx="1" fill="#2c2c2c"/>')
    # control panel (right end)
    px = cx0 + 407
    o.append(f'<rect x="{px}" y="3" width="21.5" height="{H-6}" rx="1.5" fill="#d2d4d6" stroke="#888" stroke-width="0.3"/>')
    # power + UID buttons
    for cy, kind in ((8.3, "pwr"), (17.3, "uid")):
        o.append(f'<circle cx="{px+5.4}" cy="{cy}" r="3.4" fill="#2b2b2b" stroke="#777" stroke-width="0.3"/>')
        o.append(f'<circle cx="{px+5.4}" cy="{cy}" r="2.3" fill="none" stroke="#ddd" stroke-width="0.4"/>')
        if kind == "pwr":
            o.append(f'<line x1="{px+5.4}" y1="{cy-2.2}" x2="{px+5.4}" y2="{cy-0.3}" stroke="#ddd" stroke-width="0.5"/>')
        else:
            o.append(f'<circle cx="{px+5.4}" cy="{cy}" r="0.8" fill="#6bf"/>')
    # status LEDs
    for i, col in enumerate(("#3c3", "#3c3", "#3c3", "#3c3", "#3c3")):
        o.append(f'<rect x="{px+2.8+ (i%3)*3.4}" y="{26.5 + (i//3)*4.5}" width="2" height="2" rx="0.4" fill="{col}" opacity="0.8"/>')
    # KVM connector (not supported - physical connector still present)
    o.append(f'<rect x="{px+13.3}" y="4.6" width="6.4" height="{H-9.2}" rx="3" fill="#1a1a1a" stroke="#666" stroke-width="0.4"/>')
    o.append(f'<rect x="{px+14.6}" y="7" width="3.8" height="{H-14}" rx="1.9" fill="#050505"/>')
    o.append(label(px + 16.5, 3.2, "KVM", 1.5, "#333", "middle"))
    o.append(svg_close())
    return "\n".join(o)

def _psu(x, y, w, h, n):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#d5d7d9" stroke="#666" stroke-width="0.4"/>'
    # C14 inlet
    ix, iy = x + 5, y + 8
    s += f'<rect x="{ix}" y="{iy}" width="22" height="14" fill="#151515" stroke="#444" stroke-width="0.4"/>'
    s += f'<path d="M{ix+3},{iy+3} h16 v6 l-3,3 h-10 l-3,-3 z" fill="#050505" stroke="#555" stroke-width="0.3"/>'
    s += f'<rect x="{ix+3}" y="{iy+4}" width="2.4" height="3.2" fill="#aaa"/><rect x="{ix+16.6}" y="{iy+4}" width="2.4" height="3.2" fill="#aaa"/>'
    # fan
    fx, fy = x + w - 21, y + h/2 + 2
    s += f'<circle cx="{fx}" cy="{fy}" r="14" fill="#1a1a1a" stroke="#555" stroke-width="0.4"/>'
    s += f'<circle cx="{fx}" cy="{fy}" r="11" fill="url(#hex)"/>'
    s += f'<circle cx="{fx}" cy="{fy}" r="3.6" fill="#555"/>'
    # handle + LED + label
    s += f'<rect x="{x+4}" y="{y+h-9}" width="{w-26}" height="3.2" rx="1.6" fill="#8a8d8f"/>'
    s += led(x + 6, y + 4.2, "#3c3", 0.8)
    s += label(x + 9, y + 5, f"PSU {n:02d}", 2.2, "#333")
    return s

def rear(model, has_sfp_plus):
    W, H = 430, 43.2
    o = _hdr(W, H, f"Cisco FMC {model} - Rear (1RU)")
    o.append(f'<rect x="0.3" y="0.3" width="{W-0.6}" height="{H-0.6}" fill="{SILV}" stroke="{LINE}" stroke-width="0.5"/>')
    # top-left: grounding lug holes on perforated area
    o.append(f'<rect x="3" y="2" width="100" height="21" fill="url(#perf)" stroke="#777" stroke-width="0.3"/>')
    for gx in (42, 60):
        o.append(f'<circle cx="{gx}" cy="11.5" r="2.2" fill="#8a8a8a" stroke="#444" stroke-width="0.4"/>')
    # lower-left blank PCIe slot cover
    o.append(f'<rect x="15" y="25.5" width="86" height="15" fill="{SILD}" stroke="#666" stroke-width="0.4"/>')
    for i in range(10):
        o.append(f'<circle cx="{21+i*8.2}" cy="33" r="1.9" fill="#3a3a3a"/>')
    # upper-middle PCIe slot: 2x SFP+ (FMC 2600) or blank cover (FMC 1600)
    o.append(f'<rect x="89" y="3" width="98" height="16" fill="{SILD}" stroke="#666" stroke-width="0.4"/>')
    if has_sfp_plus:
        for sx, nm in ((133, "eth2"), (152, "eth3")):
            o.append(sfp(sx, 6.5, 9.5, 8.5))
            o.append(label(sx + 4.75, 18.2, nm, 1.8, "#222", "middle"))
    else:
        o.append(f'<rect x="92" y="5" width="92" height="12" fill="url(#perf)"/>')
    # riser handle (not used)
    o.append(f'<rect x="187" y="3" width="5.5" height="19" rx="1" fill="#2b2b2b" stroke="#666" stroke-width="0.3"/>')
    o.append(f'<circle cx="189.7" cy="9" r="1.5" fill="#888"/><circle cx="189.7" cy="15" r="1.5" fill="#888"/>')
    # upper-right blank PCIe slot
    o.append(f'<rect x="206" y="9" width="54" height="11" fill="{SILD}" stroke="#666" stroke-width="0.4"/>')
    for i in range(8):
        o.append(f'<circle cx="{211+i*6.4}" cy="14.5" r="1.7" fill="#3a3a3a"/>')
    # bottom row of I/O
    # USB x2 stacked
    for uy in (27.4, 34.2):
        o.append(f'<rect x="112" y="{uy}" width="13" height="6" fill="#b5b5b5" stroke="#555" stroke-width="0.3"/><rect x="113" y="{uy+1.2}" width="11" height="2" fill="#2a64c8"/>')
    o.append(label(118.5, 26.4, "USB", 1.7, "#222", "middle"))
    # eth0 / eth1 (RJ45, 1/10G)
    for ex, nm in ((129, "1"), (152, "2")):
        o.append(rj45(ex, 26.5, 19, 11.5, leds=True))
        o.append(label(ex + 9.5, 41.9, nm, 2.0, "#222", "middle", "bold"))
    # VGA DB-15
    o.append(f'<path d="M177,29 h26 l-2.5,9.5 h-21 z" fill="#b5b5b5" stroke="#444" stroke-width="0.4"/>')
    o.append(f'<path d="M180,30.8 h20 l-1.8,6 h-16.4 z" fill="#111"/>')
    o.append(label(190, 41.8, "VGA", 1.7, "#222", "middle"))
    # CIMC (M) and serial console RJ45
    o.append(rj45(208, 26.5, 14, 11)); o.append(label(215, 41.9, "M", 2.0, "#222", "middle", "bold"))
    o.append(rj45(230, 26.5, 17, 11, leds=True)); o.append(label(238.5, 41.9, "SERIAL", 1.6, "#222", "middle"))
    # UID button
    o.append(f'<circle cx="257.5" cy="33" r="3" fill="#6a7fa5" stroke="#445" stroke-width="0.4"/><circle cx="257.5" cy="33" r="1.1" fill="#ddd"/>')
    # PSUs
    o.append(_psu(277, 1.6, 72, 40, 1)); o.append(_psu(354, 1.6, 72, 40, 2))
    o.append(svg_close())
    return "\n".join(o)

def main(model, populated, has_sfp_plus):
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    open(f"{out}/{model}_front.svg", "w").write(front(model, populated))
    open(f"{out}/{model}_rear.svg", "w").write(rear(model, has_sfp_plus))
    print("ok")
