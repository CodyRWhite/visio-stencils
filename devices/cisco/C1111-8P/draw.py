#!/usr/bin/env python3
"""To-scale Top/Front/Rear SVGs for Cisco ISR C1111-8P (desktop, 323 x 230 x 42 mm incl. feet)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../tools"))
from drawlib import *  # noqa: F401,F403

BODY = "#2b2e33"; W, D, H = 323.0, 230.0, 42.0

def top():
    o = [svg_open(W, D, "Cisco C1111-8P - Top")]
    o.append(f'<rect x="0.3" y="0.3" width="{W-0.6}" height="{D-0.6}" rx="4" fill="{BODY}" stroke="{LINE}" stroke-width="0.6"/>')
    o.append(f'<rect x="12" y="12" width="{W-24}" height="{D-24}" rx="3" fill="#25282c" stroke="#3a3d42" stroke-width="0.4"/>')
    for i in range(14):  # vent slots, rear half
        o.append(f'<rect x="{30+i*18}" y="150" width="10" height="55" rx="2" fill="#15171a"/>')
    o.append(label(W/2, 100, "Cisco 1100", 10, "#d8d8d8", "middle", "bold"))
    o.append(label(W/2, 116, "C1111-8P", 6, "#aaa", "middle"))
    o.append(svg_close()); return "\n".join(o)

def front():
    o = [svg_open(W, H, "Cisco C1111-8P - Front")]
    o.append(f'<rect x="0.3" y="0.3" width="{W-0.6}" height="{H-0.6}" rx="3" fill="{BODY}" stroke="{LINE}" stroke-width="0.6"/>')
    o.append(f'<rect x="8" y="6" width="{W-16}" height="{H-16}" rx="2" fill="#202327"/>')
    o.append(label(W/2, 21, "cisco", 8, "#8a8d91", "middle", "bold"))  # non-illuminated plain text wordmark
    o.append(f'<rect x="6" y="{H-3.5}" width="14" height="3.5" fill="#111"/><rect x="{W-20}" y="{H-3.5}" width="14" height="3.5" fill="#111"/>')
    o.append(svg_close()); return "\n".join(o)

def rear():
    o = [svg_open(W, H, "Cisco C1111-8P - Rear (I/O)")]
    o.append(f'<rect x="0.3" y="0.3" width="{W-0.6}" height="{H-0.6}" rx="3" fill="{BODY}" stroke="{LINE}" stroke-width="0.6"/>')
    # left: Kensington, ground, power switch, DC input, reset
    o.append(f'<rect x="8" y="12" width="4" height="9" rx="2" fill="#0c0c0c"/>'); o.append(label(10, 28, "LOCK", 1.6, "#bbb", "middle"))
    o.append(f'<circle cx="21" cy="16" r="2" fill="#b08d57" stroke="#555" stroke-width="0.3"/>'); o.append(label(21, 24, "GND", 1.6, "#bbb", "middle"))
    o.append(f'<rect x="29" y="11" width="10" height="9" fill="#555" stroke="#999" stroke-width="0.3"/><rect x="31" y="13" width="6" height="5" fill="#222"/>'); o.append(label(34, 25, "I/O", 1.6, "#bbb", "middle"))
    o.append(f'<rect x="45" y="10" width="14" height="11" rx="1" fill="#0c0c0c" stroke="#777" stroke-width="0.4"/><circle cx="52" cy="15.5" r="2" fill="#333"/>'); o.append(label(52, 26, "12V DC", 1.6, "#bbb", "middle"))
    o.append(f'<circle cx="68" cy="15" r="1.1" fill="#111" stroke="#888" stroke-width="0.3"/>'); o.append(label(68, 21, "RESET", 1.6, "#bbb", "middle"))
    # USB3.0 + micro-USB console
    o.append(f'<rect x="78" y="8" width="13" height="7" fill="#2a63c8" stroke="#124" stroke-width="0.3"/><rect x="79" y="9.4" width="11" height="2" fill="#111"/>'); o.append(label(84.5, 20, "USB", 1.6, "#bbb", "middle"))
    o.append(f'<rect x="96" y="10" width="8" height="4" fill="#b5b5b5" stroke="#555" stroke-width="0.3"/><rect x="97" y="11" width="6" height="1.6" fill="#111"/>'); o.append(label(100, 20, "CON", 1.6, "#bbb", "middle"))
    # WAN: GE0/0/0 RJ45, GE0/0/1 combo RJ45 + SFP
    o.append(rj45(116, 8, 12, 11, leds=True)); o.append(label(122, 24, "WAN 0", 1.8, "#bbb", "middle"))
    o.append(rj45(133, 8, 12, 11, leds=True)); o.append(sfp(133, 21, 12, 8)); o.append(label(139, 34, "WAN 1 (RJ45/SFP)", 1.6, "#bbb", "middle"))
    # LAN 0-7 (4 PoE + 2 PoE+ per datasheet marking on ports 2-7 approximate)
    for i in range(8):
        x = 165 + i * 18
        o.append(rj45(x, 8, 12, 11, leds=True)); o.append(label(x + 6, 24, f"LAN {i}", 1.8, "#bbb", "middle"))
    o.append(label(165 + 72, 34, "LAN (GE 0/1/0-7)  PoE / PoE+ on 6 ports", 1.6, "#999", "middle"))
    o.append(svg_close()); return "\n".join(o)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    for n, f in (("top", top), ("front", front), ("rear", rear)):
        open(f"{out}/C1111-8P_{n}.svg", "w").write(f())
    print("ok")
