#!/usr/bin/env python3
"""Dell EMC Data Domain DD3300 (2U, PowerEdge R740xd-based): Front, Front no bezel, Rear. Units = mm."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from dellcommon import *  # noqa

W, H = 482.6, 88.9
CH = 434.1           # chassis width (17.09 in)
EAR = (W - CH) / 2   # 24.25

def ears(o):
    for x0 in (0, W - EAR):
        o.append(f'<rect x="{x0}" y="0.4" width="{EAR}" height="{H-0.8}" fill="#262626" stroke="{LINE}" stroke-width="0.4"/>')
    for hx in (EAR/2, W - EAR/2):
        for hy in (7, 44.4, 81.8):
            o.append(f'<rect x="{hx-3.5}" y="{hy-3}" width="7" height="6" rx="3" fill="#000"/>')

def front_bezel():
    o = []; ears(o)
    o.append(f'<rect x="{EAR}" y="0.4" width="{CH}" height="{H-0.8}" fill="#161616" stroke="{LINE}" stroke-width="0.5"/>')
    o.append(f'<defs>{hexmesh_pattern("m", 2.6)}</defs>')
    o.append(f'<rect x="{EAR+6}" y="5" width="{CH-12}" height="{H-10}" rx="1.5" fill="url(#m)" stroke="#444" stroke-width="0.4"/>')
    o.append(f'<rect x="{EAR+6}" y="5" width="{CH-12}" height="{H-10}" rx="1.5" fill="none" stroke="#555" stroke-width="0.6"/>')
    # wordmarks (plain text): DELL EMC left of centre, DATA DOMAIN lower right
    o.append(f'<rect x="{W/2-55}" y="30" width="110" height="28" rx="2" fill="#0a0a0a" opacity="0.92"/>')
    o.append(label(W/2, 45, "DELL EMC", 9, "#f2f2f2", "middle", "bold"))
    o.append(label(W/2 + 80, 70, "DATA DOMAIN", 3.4, "#9fb6c9", "start"))
    return svgdoc(W, H, "Dell EMC Data Domain DD3300 - Front (bezel on, 2U)", "".join(o))

def front_open():
    o = []; ears(o)
    o.append(f'<rect x="{EAR}" y="0.4" width="{CH}" height="{H-0.8}" fill="{DARK}" stroke="{LINE}" stroke-width="0.5"/>')
    # left control panel (in ear): 5 status LEDs (drive, temp, electrical, memory, PCIe) + health/ID
    lx = 6.5
    o.append(f'<rect x="{lx-4}" y="8" width="8" height="{H-16}" rx="1.5" fill="#1a1a1a" stroke="#555" stroke-width="0.3"/>')
    for i in range(5):
        o.append(f'<rect x="{lx-2}" y="{12+i*8}" width="4" height="4" rx="0.8" fill="#4a3a14"/>')
    o.append(f'<circle cx="{lx}" cy="{H-14}" r="2.2" fill="#2d6fd0"/>')
    # right control panel: power button, USB x2 (unsupported), iDRAC Direct micro-USB, VGA
    rx = W - 7
    o.append(f'<rect x="{rx-4.5}" y="8" width="9" height="{H-16}" rx="1.5" fill="#1a1a1a" stroke="#555" stroke-width="0.3"/>')
    o.append(f'<circle cx="{rx}" cy="16" r="3.2" fill="#222" stroke="#aaa" stroke-width="0.6"/><line x1="{rx}" y1="13.6" x2="{rx}" y2="16" stroke="#ccc" stroke-width="0.6"/>')
    o.append(f'<rect x="{rx-3}" y="24" width="6" height="3" fill="#b5b5b5"/><rect x="{rx-3}" y="30" width="6" height="3" fill="#b5b5b5"/>')
    o.append(f'<rect x="{rx-2.4}" y="37" width="4.8" height="1.8" fill="#888"/>' + led(rx + 0.0, 42, "#3c3", 0.8))
    o.append(f'<rect x="{rx-3.4}" y="48" width="6.8" height="3.6" fill="#2a4fb0"/>')
    # service tag (lower right)
    o.append(f'<rect x="{W-EAR-12}" y="{H-6.5}" width="10" height="3.5" fill="#d8d8d8"/>')
    # 4 columns x 3 rows of 3.5in carriers (bays 0-3 top row, 4-7, 8-11)
    x0 = EAR + 9; cw = (CH - 22) / 4; rh = (H - 11) / 3
    for r_ in range(3):
        for c in range(4):
            o.append(lff_drive(x0 + c * cw + 0.8, 4 + r_ * rh + 0.5, cw - 1.6, rh - 1.2))
    return svgdoc(W, H, "Dell EMC Data Domain DD3300 - Front, no bezel (2U)", "".join(o))

def rear():
    Wc, Hc = CH, 86.9
    X = lambda px: (px - 135) * 0.8175
    Y = lambda py: (py - 240) * 0.83
    o = []
    o.append(f'<rect x="0.4" y="0.4" width="{Wc-0.8}" height="{Hc-0.8}" fill="#9fa1a3" stroke="{LINE}" stroke-width="0.7"/>')
    # three full-height PCIe slots (blank covers) stacked on the left; top = optional 2x10GbE, middle = optional 4x16G FC
    for i, (a, b) in enumerate(((248, 268), (274, 293), (298, 316))):
        o.append(vent_plate(X(145), Y(a), X(262) - X(145), Y(b) - Y(a), fill="#c9cbcd"))
    o.append(label(X(203), Y(318.5), "PCIe full-height slots 1-3", 1.7, "#222", "middle"))
    # left-bottom I/O: system ID, iDRAC9, serial, VGA, USB 3.0
    o.append(f'<circle cx="{X(155)}" cy="{Y(331)}" r="2.2" fill="#2d6fd0" stroke="#111" stroke-width="0.3"/>')
    o.append(rj45(X(172), Y(322), 12, 10, leds=True)); 
    o.append(db9(X(203), Y(325), 22, 9))
    o.append(vga(X(243), Y(325), 22, 9))
    o.append(usb_a(X(285), Y(323), 10, 6))
    # network daughter card: ethMa-ethMd (4x 10GbE RJ45)
    o.append(f'<rect x="{X(306)}" y="{Y(319)}" width="{X(418)-X(306)}" height="{Y(345)-Y(319)}" fill="#c9cbcd" stroke="#555" stroke-width="0.4"/>')
    for i in range(4):
        o.append(rj45(X(309) + i * 22.2, Y(323), 17, 13, leds=True))
    # half-height slot (unsupported) above NDC
    o.append(vent_plate(X(300), Y(296), X(420) - X(300), Y(316) - Y(296), fill="#c9cbcd"))
    # rear drive bays (SSD in 8/16/32 TB configs)
    for (a, b) in ((328, 455), (515, 650)):
        x0, x1 = X(a), X(b)
        o.append(f'<rect x="{x0}" y="{Y(250)}" width="{x1-x0}" height="{Y(291)-Y(250)}" fill="#1a1a1a" stroke="#555" stroke-width="0.4"/>')
        o.append(f'<rect x="{x0+3}" y="{Y(256)}" width="{x1-x0-6}" height="{Y(285)-Y(256)}" fill="#0b0b0b" stroke="#333" stroke-width="0.3"/>')
        o.append(f'<circle cx="{x0+8}" cy="{(Y(256)+Y(285))/2}" r="2.6" fill="#8a5a2b"/>')
    # two PSUs (1100 W) with fan + C14 inlet
    for n, (a, b) in enumerate(((440, 540), (548, 650))):
        x0, x1 = X(a), X(b)
        o.append(f'<rect x="{x0}" y="{Y(297)}" width="{x1-x0}" height="{Y(345)-Y(297)}" fill="#d0d2d4" stroke="#666" stroke-width="0.4"/>')
        o.append(iec_c14(x0 + 5, Y(305), 17, 14))
        o.append(fan_round(x0 + 56, Y(320), 11))
        o.append(f'<rect x="{x0+6}" y="{Y(337)}" width="9" height="2.5" fill="#f08a24"/>')
        o.append(led(x0 + 27, Y(309), "#3c3", 0.9))
        o.append(label(x0 + 14, Hc - 2, f"PSU {n}", 1.7, "#222", "middle"))
    return svgdoc(Wc, Hc, "Dell EMC Data Domain DD3300 - Rear (2U)", "".join(o))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    open(f"{out}/DD3300_front.svg", "w").write(front_bezel())
    open(f"{out}/DD3300_front_nobezel.svg", "w").write(front_open())
    open(f"{out}/DD3300_rear.svg", "w").write(rear())
    print("ok")
