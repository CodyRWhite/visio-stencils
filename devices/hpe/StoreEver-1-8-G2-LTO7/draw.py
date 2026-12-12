#!/usr/bin/env python3
"""Generate to-scale front/rear SVGs for HPE StoreEver 1/8 G2 Tape Autoloader (LTO-7) (units = mm).
Front: 19in rack face 482.6 x 44.45 (1U incl. ears). Rear: chassis ~440 x 43.2 (width assumed, see NOTES)."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools"))
from drawlib import *  # noqa: F401,F403

NAME = "StoreEver-1-8-G2-LTO7"

def front():
    W, H = 482.6, 44.45
    d = ('<linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3e4144"/><stop offset="1" stop-color="#26282a"/></linearGradient>'
         '<linearGradient id="lcd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#13261a"/><stop offset="1" stop-color="#0b1a10"/></linearGradient>')
    o = [svg_open(W, H, "HPE StoreEver 1/8 G2 Tape Autoloader - Front (1U)", d)]
    o.append(f'<rect x="0" y="0.5" width="{W}" height="{H-1}" fill="url(#b)" stroke="{LINE}" stroke-width="0.6"/>')
    # ears
    for x0, right in ((0, False), (W - 21, True)):
        o.append(f'<rect x="{x0}" y="0.5" width="21" height="{H-1}" fill="{BLK}" stroke="{LINE}" stroke-width="0.5"/>')
        o.append(f'<rect x="{x0+7}" y="{H/2-3}" width="7" height="6" rx="3" fill="#000"/>')
    o.append(f'<rect x="{W-17}" y="7" width="13" height="5" fill="#01a982"/>')   # HPE green bar (no logo artwork)
    o.append(label(10.5, 11, "HPE", 3, "#ddd", "middle", "bold"))
    o.append(label(10.5, 16, "StoreEver", 2, "#bbb", "middle"))
    # magazines (left with mailslot, right)
    for mx in (28, 346):
        o.append(f'<rect x="{mx}" y="4" width="113" height="{H-8}" rx="1.5" fill="#1d1f21" stroke="#555" stroke-width="0.5"/>')
        o.append(f'<rect x="{mx+14}" y="{H/2-5.5}" width="85" height="11" rx="2" fill="#050505" stroke="#444" stroke-width="0.4"/>')
    # vents flanking the control panel
    for vx in (143, 306):
        for i in range(5):
            o.append(f'<rect x="{vx}" y="{7+i*6}" width="34" height="3" rx="0.8" fill="#080808"/>')
    # operator panel
    o.append(f'<rect x="178" y="4" width="127" height="{H-8}" rx="1.5" fill="#222" stroke="#555" stroke-width="0.5"/>')
    o.append(f'<circle cx="193" cy="{H/2+1}" r="5" fill="#111" stroke="#777" stroke-width="0.5"/>')
    o.append(f'<path d="M193,{H/2-1.6} v2.6 M190.8,{H/2-0.2} a2.6,2.6 0 1 0 4.4,0" stroke="#ddd" stroke-width="0.6" fill="none"/>')
    lx, ly, lw, lh = 204, 17, 56, 15
    o.append(f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="1" fill="url(#lcd)" stroke="#666" stroke-width="0.4"/>')
    o.append(label(lx + 2, ly + 6, "HPE StoreEver 1/8", 2.6, "#7fe39a")); o.append(label(lx + 2, ly + 11, "Ready", 2.6, "#7fe39a"))
    for i, (t, c) in enumerate((("Ready", "#3c3"), ("Clean", "#fb3"), ("Attention", "#fb3"), ("Error", "#fb3"))):
        cx = lx + 6 + i * 14
        o.append(led(cx, 10, c if i == 0 else "#5a4a1a", 1.0)); o.append(label(cx, 14, t, 1.9, "#ccc", "middle"))
    for i, t in enumerate(("Cancel", "Enter", "Previous", "Next")):
        bx = 266 + (i % 2) * 17; by = 12 + (i // 2) * 14
        o.append(f'<rect x="{bx}" y="{by}" width="14" height="9" rx="1.5" fill="{MID}" stroke="#666" stroke-width="0.3"/>')
        o.append(label(bx + 7, by + 5.6, "↵" if i == 1 else "▶" if i == 3 else "◀" if i == 2 else "✕", 3, "#eee", "middle"))
    o.append(svg_close())
    return "\n".join(o)

def rear():
    W, H = 440, 43.2
    o = [svg_open(W, H, "HPE StoreEver 1/8 G2 Tape Autoloader - Rear (1U)")]
    o.append(f'<rect x="0.3" y="0.3" width="{W-0.6}" height="{H-0.6}" fill="#2b2d2f" stroke="{LINE}" stroke-width="0.6"/>')
    # power inlet area (best reading, see NOTES)
    o.append(f'<rect x="6" y="8" width="26" height="19" rx="1" fill="#111" stroke="#555" stroke-width="0.4"/>')
    o.append(f'<path d="M9,10 h20 v9 l-3,6 h-14 l-3,-6 z" fill="#000" stroke="#444" stroke-width="0.3"/>')
    o.append(label(19, 33, "100-240V~ 50/60Hz", 1.8, "#ccc", "middle"))
    for i in range(6):
        o.append(f'<rect x="44" y="{6+i*5.6}" width="70" height="2.6" rx="1.2" fill="#080808"/>')
    # tape drive assembly (SAS): Ethernet, SAS A, SAS B, fan
    o.append(f'<rect x="150" y="1.5" width="152" height="{H-3}" fill="#c4c6c8" stroke="#666" stroke-width="0.5"/>')
    o.append(rj45(156, 8, 13, 11)); o.append(label(162.5, 24, "ETH", 1.9, "#222", "middle")); o.append(led(162.5, 29, "#3c3", 0.9))
    for k, t in enumerate(("SAS A", "SAS B")):
        x = 176 + k * 26
        o.append(f'<rect x="{x}" y="9" width="22" height="9" fill="#1a1a1a" stroke="#666" stroke-width="0.4"/><rect x="{x+2}" y="11" width="18" height="5" fill="#000"/>')
        o.append(label(x + 11, 24, t, 1.9, "#222", "middle"))
    o.append(led(230, 30, "#3c3", 0.9)); o.append(label(230, 34, "PWR", 1.7, "#222", "middle"))
    fx, fy = 276, H / 2
    o.append(f'<circle cx="{fx}" cy="{fy}" r="18" fill="#111" stroke="#555" stroke-width="0.5"/><circle cx="{fx}" cy="{fy}" r="15" fill="#000"/>')
    for a in range(0, 360, 45):
        r = math.radians(a)
        o.append(f'<line x1="{fx}" y1="{fy}" x2="{fx+14*math.cos(r):.2f}" y2="{fy+14*math.sin(r):.2f}" stroke="#333" stroke-width="1.2"/>')
    o.append(f'<circle cx="{fx}" cy="{fy}" r="4" fill="#222" stroke="#444" stroke-width="0.4"/>')
    # controller panel: Ethernet, serial (factory), health LED, USB
    o.append(f'<rect x="306" y="1.5" width="132" height="{H-3}" fill="#c4c6c8" stroke="#666" stroke-width="0.5"/>')
    o.append(rj45(318, 10, 14, 12, leds=True)); o.append(label(325, 27, "ETHERNET", 1.8, "#222", "middle"))
    o.append(rj45(340, 10, 14, 12)); o.append(label(347, 27, "SERIAL", 1.8, "#222", "middle"))
    o.append(led(367, 32, "#3c3", 1.1)); o.append(label(367, 37, "HEALTH", 1.6, "#222", "middle"))
    o.append(f'<rect x="383" y="12" width="16" height="7" fill="#c0c0c0" stroke="#555" stroke-width="0.3"/><rect x="385" y="14.2" width="12" height="2.6" fill="#111"/>')
    o.append(label(391, 25, "USB", 1.8, "#222", "middle"))
    o.append(svg_close())
    return "\n".join(o)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    open(f"{out}/{NAME}_front.svg", "w").write(front())
    open(f"{out}/{NAME}_rear.svg", "w").write(rear())
    print("ok")
