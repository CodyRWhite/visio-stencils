"""Shared drawing code for the Cisco Catalyst 2960-X family (units = mm).
Each model's draw.py calls: write_views(MODEL_KEY, outdir). Specs live in SPECS."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../tools"))
from drawlib import *  # noqa: F401,F403

H = 44.45
CH_W = 445.0          # chassis width (17.5 in)
FRONT_W = 482.6       # incl. rack ears
EAR = (FRONT_W - CH_W) / 2

# ports: down ports, poe, uplinks (kind, count), stack slot present, depth mm, PSU/model label
SPECS = {
    "WS-C2960X-24PS-L":  dict(ports=24, poe="PoE+ 370W", up=("SFP", 4),  stack=True,  depth=368, label="2960-X 24 GigE PoE+ 4x1G SFP LAN Base", rps=True),
    "WS-C2960X-48FPS-L": dict(ports=48, poe="PoE+ 740W", up=("SFP", 4),  stack=True,  depth=368, label="2960-X 48 GigE PoE+ 4x1G SFP LAN Base", rps=True),
    "WS-C2960X-24TD-L":  dict(ports=24, poe=None,        up=("SFP+", 2), stack=True,  depth=279, label="2960-X 24 GigE 2x10G SFP+ LAN Base", rps=True),
    "WS-C2960X-48TD-L":  dict(ports=48, poe=None,        up=("SFP+", 2), stack=True,  depth=279, label="2960-X 48 GigE 2x10G SFP+ LAN Base", rps=True),
    "WS-C2960X-24TS-LL": dict(ports=24, poe=None,        up=("SFP", 2),  stack=False, depth=279, label="2960-X 24 GigE 2x1G SFP LAN Lite", rps=True),
    "WS-C2960X-48TS-LL": dict(ports=48, poe=None,        up=("SFP", 2),  stack=False, depth=279, label="2960-X 48 GigE 2x1G SFP LAN Lite", rps=True),
}

PANEL_W = 76.0
PITCH = 13.4
BLOCK_GAP = 3.0
PORT_END = 408.6   # right edge of the last RJ45 column (chassis coords)

def _rj45(x, y, w=12.0, h=10.4, lit=None):
    s = (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w}" height="{h}" fill="#8d8d8d" stroke="#222" stroke-width="0.3"/>'
         f'<rect x="{x+0.9:.2f}" y="{y+0.9:.2f}" width="{w-1.8}" height="{h-2.4}" fill="#070707"/>'
         f'<rect x="{x+w/2-2.6:.2f}" y="{y+h-1.8:.2f}" width="5.2" height="1.1" fill="#070707"/>')
    return s

def _front_ports(sp):
    cols = sp["ports"] // 2
    nblk = cols // 6
    total_w = cols * PITCH + (nblk - 1) * BLOCK_GAP
    x0 = PORT_END - total_w
    o = []
    # plate / mesh area between panel and ports
    ax = PANEL_W
    if x0 - ax > 1:
        if sp["poe"]:
            o.append(f'<rect x="{ax+2}" y="3" width="{x0-ax-6}" height="{H-6}" fill="url(#mesh)" stroke="#111" stroke-width="0.3"/>')
        else:
            o.append(f'<rect x="{ax+2}" y="3" width="{x0-ax-6}" height="{H-6}" fill="#2c2c2c" stroke="#111" stroke-width="0.3"/>')
            o.append(label(ax+8, H/2+1.2, "Catalyst 2960-X Series", 3.2, "#9a9a9a"))
            o.append(label(ax+8, H/2+5, sp["label"].split(" LAN")[0], 2.2, "#777"))
    for c in range(cols):
        b = c // 6
        x = x0 + c * PITCH + b * BLOCK_GAP
        o.append(_rj45(x, 7.2))
        o.append(_rj45(x, 21.0))
        n_top, n_bot = 2 * c + 1, 2 * c + 2
        if c % 2 == 0 or True:
            o.append(label(x + 6, 5.6, n_top, 2.0, "#bbb", "middle"))
            o.append(label(x + 6, 35.6, n_bot, 2.0, "#bbb", "middle"))
        # port LEDs line (amber/green strip implied)
    if sp["poe"]:
        for b in range(nblk):
            bx = x0 + b * (6 * PITCH + BLOCK_GAP)
            o.append(f'<rect x="{bx:.2f}" y="38.6" width="{6*PITCH-1.4:.2f}" height="0.9" fill="#d6c21a"/>')
    return o, x0

def _uplinks(sp):
    kind, n = sp["up"]
    o = []
    x = 412.0
    cw, ch = 14.5, 9.2
    if n == 4:
        for r in range(2):
            for c in range(2):
                cx = x + c * (cw + 1.2); cy = 8 + r * 17.4
                o.append(sfp(cx, cy, cw, ch)); o.append(label(cx + cw/2, cy - 1.4, sp["ports"] + 1 + r*2 + c, 1.8, "#bbb", "middle"))
    else:
        cx = x + cw + 1.2
        for r in range(2):
            cy = 8 + r * 17.4
            o.append(sfp(cx, cy, cw, ch)); o.append(label(cx + cw/2, cy - 1.4, sp["ports"] + 1 + r, 1.8, "#bbb", "middle"))
        o.append(label(x + 6, 22.5, kind, 2.6, "#ccc", "middle", "bold"))
    return o

def front(model):
    sp = SPECS[model]
    o = [svg_open(FRONT_W, H, f"Cisco Catalyst {model} - Front (1U)",
        hexmesh_pattern("hexm", 1.6).replace(hexmesh_pattern("hexm", 1.6), "") +
        f'<pattern id="mesh" width="2.2" height="2.2" patternUnits="userSpaceOnUse"><rect width="2.2" height="2.2" fill="#2a2a2a"/><rect x="0.5" y="0.5" width="1.2" height="1.2" fill="#050505"/></pattern>')]
    o.append(f'<rect x="0" y="0" width="{FRONT_W}" height="{H}" fill="none"/>')
    # rack ears (slightly lighter grey) + holes
    for x0 in (0, FRONT_W - EAR):
        o.append(f'<rect x="{x0}" y="0" width="{EAR}" height="{H}" fill="#555" stroke="{LINE}" stroke-width="0.4"/>')
        hx = x0 + EAR/2
        for hy in (6.35, 38.1):
            o.append(f'<rect x="{hx-3.5}" y="{hy-3}" width="7" height="6" rx="3" fill="#000"/>')
    o.append(f'<g transform="translate({EAR},0)">')
    o.append(f'<rect x="0" y="0" width="{CH_W}" height="{H}" fill="#3d3f42" stroke="{LINE}" stroke-width="0.5"/>')
    # left panel
    o.append(f'<rect x="1.5" y="1.5" width="{PANEL_W-3}" height="{H-3}" fill="#2e3033"/>')
    o.append(label(4, 6.4, "cisco", 4.2, "#d8d8d8", weight="bold"))
    # mode button
    o.append(f'<rect x="20" y="2.6" width="4.4" height="4.4" rx="0.8" fill="#8a8a8a" stroke="#222" stroke-width="0.3"/>')
    # LEDs (SYST, STAT, SPED, STCK/PoE etc.)
    for i, t in enumerate(("SYST", "STAT", "SPED", "STCK" if sp["stack"] else "RPS")):
        lx = 29 + i * 8.6
        o.append(led(lx, 4.6, "#2fb34a", 0.9)); o.append(label(lx, 8.2, t, 1.6, "#bbb", "middle"))
    # mini-USB console + 2x USB-A
    o.append(f'<rect x="64.5" y="3.2" width="5" height="2.8" fill="#9a9a9a" stroke="#222" stroke-width="0.3"/><rect x="65.3" y="3.9" width="3.4" height="1.2" fill="#050505"/>')
    o.append(label(67, 8.2, "CON", 1.6, "#bbb", "middle"))
    o.append(f'<rect x="45.2" y="2.6" width="0" height="0"/>')
    # two stacked USB-A would not fit; place side by side in strip
    for ux in (51, 58):
        o.append(f'<rect x="{ux}" y="2.9" width="5.6" height="3.6" fill="#9a9a9a" stroke="#222" stroke-width="0.3"/><rect x="{ux+0.7}" y="3.6" width="4.2" height="1.4" fill="#050505"/>')
    # vent mesh under the strip
    o.append(f'<rect x="21" y="11" width="{PANEL_W-24}" height="{H-14}" fill="url(#mesh)"/>')
    # mgmt + console RJ45 stacked at far left
    o.append(_rj45(4.5, 11.5, 13, 11)); o.append(_rj45(4.5, 28.0, 13, 11))
    o.append(f'<rect x="3" y="24.2" width="15" height="2.4" fill="#e0b020"/>'); o.append(label(10.5, 26.1, "MGMT", 1.7, "#111", "middle", "bold"))
    o.append(f'<rect x="3" y="40.6" width="15" height="2.2" fill="#3aa0c8"/>'); o.append(label(10.5, 42.3, "CONSOLE", 1.6, "#111", "middle", "bold"))
    ports, x0 = _front_ports(sp)
    o += ports
    o += _uplinks(sp)
    o.append(label(CH_W - 3, H - 1.6, f"Catalyst {model}", 1.8, "#8a8a8a", "end"))
    o.append('</g></svg>')
    return "\n".join(o)

def rear(model):
    sp = SPECS[model]
    W = CH_W
    o = [svg_open(W, H, f"Cisco Catalyst {model} - Rear (1U)",
        '<pattern id="vent" width="2.4" height="2.4" patternUnits="userSpaceOnUse"><rect width="2.4" height="2.4" fill="#33353a"/>'
        '<rect x="0.5" y="0.5" width="1.4" height="1.4" fill="#050505"/></pattern>')]
    o.append(f'<rect x="0.3" y="0.3" width="{W-0.6}" height="{H-0.6}" fill="#3d3f42" stroke="{LINE}" stroke-width="0.6"/>')
    # FlexStack-Plus slot cover (left when viewed from rear) -- absent on LL models
    if sp["stack"]:
        o.append(f'<rect x="4" y="4" width="76" height="{H-8}" fill="#4a4c50" stroke="#222" stroke-width="0.4"/>')
        o.append(screw(9, 9, 1.7)); o.append(screw(9, H-9, 1.7)); o.append(screw(75, 9, 1.7)); o.append(screw(75, H-9, 1.7))
        o.append(label(42, H/2 - 1, "FlexStack-Plus", 3.4, "#bbb", "middle"))
        o.append(label(42, H/2 + 3.5, "slot (module optional)", 2.4, "#999", "middle"))
    else:
        o.append(f'<rect x="4" y="4" width="76" height="{H-8}" fill="#3d3f42"/>')
    # fan exhaust
    fx = 88 if sp["stack"] else 20
    o.append(f'<rect x="{fx}" y="5" width="48" height="{H-10}" fill="url(#vent)" stroke="#222" stroke-width="0.4"/>')
    # model label
    o.append(label(W/2 - 20, 12, "Catalyst 2960-X Series", 3.0, "#a8a8a8", "middle"))
    o.append(label(W/2 - 20, 17, sp["label"], 2.2, "#8f8f8f", "middle"))
    # RPS connector (DB-style trapezoid)
    rx = W - 130
    o.append(f'<path d="M{rx},14 h30 l-2.6,13 h-24.8 z" fill="#8d8d8d" stroke="#222" stroke-width="0.3"/>'
             f'<path d="M{rx+2.5},16 h25 l-2,9 h-21 z" fill="#050505"/>')
    o.append(label(rx + 15, 32, "RPS", 3, "#ccc", "middle", "bold"))
    # AC inlet (C14) at right
    ax = W - 40
    o.append(f'<rect x="{ax}" y="9" width="30" height="{H-18}" fill="#2a2a2a" stroke="#777" stroke-width="0.4"/>'
             f'<rect x="{ax+5}" y="13" width="20" height="{H-26}" rx="1.5" fill="#101010" stroke="#555" stroke-width="0.3"/>'
             f'<rect x="{ax+9}" y="{H/2-1.2}" width="2.2" height="2.4" fill="#aaa"/><rect x="{ax+18.8}" y="{H/2-1.2}" width="2.2" height="2.4" fill="#aaa"/>'
             f'<rect x="{ax+13.5}" y="{H/2+3}" width="3" height="2.2" fill="#aaa"/>')
    o.append(label(ax + 15, 8, "AC IN 100-240V", 1.8, "#bbb", "middle"))
    # grounding lug holes
    o.append(f'<circle cx="{W-48}" cy="{H-8}" r="1.6" fill="#999" stroke="#444" stroke-width="0.3"/>')
    o.append('</svg>')
    return "\n".join(o)

def write_views(model, outdir):
    open(f"{outdir}/{model}_front.svg", "w").write(front(model))
    open(f"{outdir}/{model}_rear.svg", "w").write(rear(model))
